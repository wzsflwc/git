"""生成层：检索充分性判断与最终回答都通过统一的 DeepSeek 适配器完成。"""

from __future__ import annotations

import json
import re
from collections.abc import Sequence

from .errors import GenerationError
from .models import RetrievalDecision, SearchResult
from .settings import Settings

ANSWER_SYSTEM_PROMPT = """你是严谨的水务与水文学知识库问答助手。
回答时必须区分“知识库证据”和“模型通用知识”，不能混为一谈。
要求：
1. 优先根据检索资料直接回答，每个由资料支持的关键结论后标注 [资料1] 或 [资料1][资料3]。
2. 引用编号只能来自本次检索资料，不得编造页码、公式、定义、数据或标准条文。
3. 资料冲突时，分别说明不同来源及位置。
4. 如果知识库不足，开头明确写“当前知识库未完整覆盖这个问题”。随后分成：
   - “知识库中能确认的内容”：仅写资料支持的内容并引用；
   - “模型补充（非知识库内容）”：可用通用知识补全，但必须提醒用户核验，不得添加虚假引用。
5. 如果知识库完全没有相关内容，也要明确说明，再给出简洁、有用、标注清楚的模型补充。
6. 保留原文中的专业术语、变量、单位和公式含义。
"""

JUDGE_SYSTEM_PROMPT = """你负责判断知识库检索结果是否足以回答用户问题。
只输出一个 JSON 对象，不要输出 Markdown。
字段为 sufficient（布尔值）、reason（给用户看的简短原因）、
next_query（不足时给出改写查询，充分时为空字符串）。
判断标准：核心对象、条件、结论均有资料依据才算充分；只有泛泛相关、缺少关键条件或问题有多个子问题而资料只覆盖一部分，都算不足。
"""


def build_context(results: Sequence[SearchResult]) -> str:
    """把排序后的检索结果组装为带稳定引用编号的提示词上下文。"""
    blocks = []
    for item in results:
        chunk = item.chunk
        blocks.append(
            f"[资料{item.rank}]\n"
            f"来源文件：{chunk.source}\n"
            f"文件位置：{chunk.locator}\n"
            f"原文：\n{chunk.text}"
        )
    return "\n\n---\n\n".join(blocks) if blocks else "（本次没有检索到资料）"


def _history_text(history: Sequence[dict[str, str]] | None) -> str:
    """截取最近六条对话并限制单条长度，控制提示词体积。"""
    if not history:
        return "（无）"
    recent = history[-6:]
    return "\n".join(
        f"{'用户' if item.get('role') == 'user' else '助手'}：{item.get('content', '')[:600]}"
        for item in recent
    )


def _json_object(text: str) -> dict[str, object]:
    """从可能夹带说明文字的模型响应中提取首个 JSON 对象。"""
    match = re.search(r"\{.*\}", text, flags=re.DOTALL)
    if not match:
        raise ValueError("模型没有返回 JSON 对象")
    payload = json.loads(match.group(0))
    if not isinstance(payload, dict):
        raise ValueError("模型返回的 JSON 不是对象")
    return payload


class DeepSeekGenerator:
    """通过 OpenAI 兼容接口调用 DeepSeek 的生成适配器。"""

    def __init__(self, settings: Settings) -> None:
        """保存模型与服务端点设置，实际客户端在调用时创建。"""
        self.settings = settings

    def _completion(
        self,
        *,
        system: str,
        user: str,
        max_tokens: int,
        temperature: float,
    ) -> str:
        """执行一次非流式聊天补全，并统一转换依赖与网络异常。"""
        try:
            from openai import OpenAI
        except ImportError as error:
            raise GenerationError("缺少 openai，请先运行 pip install -e .") from error
        client = OpenAI(
            api_key=self.settings.require_api_key(),
            base_url=self.settings.deepseek_base_url,
        )
        try:
            response = client.chat.completions.create(
                model=self.settings.deepseek_model,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
                temperature=temperature,
                max_tokens=max_tokens,
                stream=False,
                extra_body={"thinking": {"type": "disabled"}},
            )
        except Exception as error:
            raise GenerationError(f"DeepSeek 调用失败：{error}") from error
        return response.choices[0].message.content or ""

    def assess_retrieval(
        self,
        question: str,
        results: Sequence[SearchResult],
        history: Sequence[dict[str, str]] | None = None,
    ) -> RetrievalDecision:
        """让模型判断候选资料是否足够，并在不足时生成改写查询。"""
        response = self._completion(
            system=JUDGE_SYSTEM_PROMPT,
            user=(
                f"对话上下文：\n{_history_text(history)}\n\n"
                f"当前问题：\n{question}\n\n"
                f"候选资料：\n{build_context(results)}"
            ),
            max_tokens=350,
            temperature=0.0,
        )
        try:
            payload = _json_object(response)
            sufficient = bool(payload.get("sufficient", False))
            reason = str(payload.get("reason", "未给出判断原因")).strip()
            next_query = str(payload.get("next_query", "")).strip()
        # 判断响应不可解析时宁可继续检索，降低误判“资料充分”的风险。
        except (ValueError, TypeError, json.JSONDecodeError):
            return RetrievalDecision(
                sufficient=False,
                reason="充分性判断格式异常，已自动补充检索一次以降低漏检风险。",
                next_query=question,
            )
        return RetrievalDecision(
            sufficient=sufficient,
            reason=reason or ("资料足以回答。" if sufficient else "资料仍不完整。"),
            next_query="" if sufficient else (next_query or question),
        )

    def answer(
        self,
        question: str,
        results: Sequence[SearchResult],
        *,
        knowledge_base_sufficient: bool = True,
        history: Sequence[dict[str, str]] | None = None,
    ) -> str:
        """依据检索资料、充分性结论和对话历史生成带引用的回答。"""
        response = self._completion(
            system=ANSWER_SYSTEM_PROMPT,
            user=(
                f"对话上下文：\n{_history_text(history)}\n\n"
                f"问题：\n{question}\n\n"
                f"检索充分性：{'充分' if knowledge_base_sufficient else '不足'}\n\n"
                f"检索资料：\n{build_context(results)}"
            ),
            max_tokens=1900,
            temperature=0.1,
        )
        return response or "模型没有返回文本。"
