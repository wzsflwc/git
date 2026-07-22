# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：rag_core/generator.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""生成层：检索充分性判断与最终回答都通过统一的 DeepSeek 适配器完成。"""

# 教学注释｜原第 3 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 5 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import json
# 教学注释｜原第 6 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import re
# 教学注释｜原第 7 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from collections.abc import Sequence

# 教学注释｜原第 9 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .errors import GenerationError
# 教学注释｜原第 10 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .models import RetrievalDecision, SearchResult
# 教学注释｜原第 11 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .settings import Settings

# 教学注释｜原第 13 行：定义模块级常量；全大写是约定，表示运行中不应随意修改。
ANSWER_SYSTEM_PROMPT = """你是严谨的水务与水文学知识库问答助手。
# 教学注释｜原第 14 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
回答时必须区分“知识库证据”和“模型通用知识”，不能混为一谈。
# 教学注释｜原第 15 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
要求：
# 教学注释｜原第 16 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
1. 优先根据检索资料直接回答，每个由资料支持的关键结论后标注 [资料1] 或 [资料1][资料3]。
# 教学注释｜原第 17 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
2. 引用编号只能来自本次检索资料，不得编造页码、公式、定义、数据或标准条文。
# 教学注释｜原第 18 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
3. 资料冲突时，分别说明不同来源及位置。
# 教学注释｜原第 19 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
4. 如果知识库不足，开头明确写“当前知识库未完整覆盖这个问题”。随后分成：
   # 教学注释｜原第 20 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（3 个空格）判断它所属的函数、条件或数据结构。
   - “知识库中能确认的内容”：仅写资料支持的内容并引用；
   # 教学注释｜原第 21 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（3 个空格）判断它所属的函数、条件或数据结构。
   - “模型补充（非知识库内容）”：可用通用知识补全，但必须提醒用户核验，不得添加虚假引用。
# 教学注释｜原第 22 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
5. 如果知识库完全没有相关内容，也要明确说明，再给出简洁、有用、标注清楚的模型补充。
# 教学注释｜原第 23 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
6. 保留原文中的专业术语、变量、单位和公式含义。
# 教学注释｜原第 24 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""

# 教学注释｜原第 26 行：定义模块级常量；全大写是约定，表示运行中不应随意修改。
JUDGE_SYSTEM_PROMPT = """你负责判断知识库检索结果是否足以回答用户问题。
# 教学注释｜原第 27 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
只输出一个 JSON 对象，不要输出 Markdown。
# 教学注释｜原第 28 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
字段为 sufficient（布尔值）、reason（给用户看的简短原因）、
# 教学注释｜原第 29 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
next_query（不足时给出改写查询，充分时为空字符串）。
# 教学注释｜原第 30 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
判断标准：核心对象、条件、结论均有资料依据才算充分；只有泛泛相关、缺少关键条件或问题有多个子问题而资料只覆盖一部分，都算不足。
# 教学注释｜原第 31 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""


# 教学注释｜原第 34 行：定义函数 build_context；缩进代码构成函数体，只有调用时才执行。
def build_context(results: Sequence[SearchResult]) -> str:
    # 教学注释｜原第 35 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """把排序后的检索结果组装为带稳定引用编号的提示词上下文。"""
    # 教学注释｜原第 36 行：计算右侧表达式，并把结果保存到变量或字段 blocks。
    blocks = []
    # 教学注释｜原第 37 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for item in results:
        # 教学注释｜原第 38 行：计算右侧表达式，并把结果保存到变量或字段 chunk。
        chunk = item.chunk
        # 教学注释｜原第 39 行：调用 list.append，把一个新元素追加到列表末尾。
        blocks.append(
            # 教学注释｜原第 40 行：这是 f-string，会把花括号中的变量值插入最终字符串。
            f"[资料{item.rank}]\n"
            # 教学注释｜原第 41 行：这是 f-string，会把花括号中的变量值插入最终字符串。
            f"来源文件：{chunk.source}\n"
            # 教学注释｜原第 42 行：这是 f-string，会把花括号中的变量值插入最终字符串。
            f"文件位置：{chunk.locator}\n"
            # 教学注释｜原第 43 行：这是 f-string，会把花括号中的变量值插入最终字符串。
            f"原文：\n{chunk.text}"
        # 教学注释｜原第 44 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
    # 教学注释｜原第 45 行：结束当前函数，并把右侧结果返回给调用者。
    return "\n\n---\n\n".join(blocks) if blocks else "（本次没有检索到资料）"


# 教学注释｜原第 48 行：定义函数 _history_text；缩进代码构成函数体，只有调用时才执行。
def _history_text(history: Sequence[dict[str, str]] | None) -> str:
    # 教学注释｜原第 49 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """截取最近六条对话并限制单条长度，控制提示词体积。"""
    # 教学注释｜原第 50 行：条件判断；表达式为真时执行下面缩进代码块。
    if not history:
        # 教学注释｜原第 51 行：结束当前函数，并把右侧结果返回给调用者。
        return "（无）"
    # 教学注释｜原第 52 行：计算右侧表达式，并把结果保存到变量或字段 recent。
    recent = history[-6:]
    # 教学注释｜原第 53 行：结束当前函数，并把右侧结果返回给调用者。
    return "\n".join(
        # 教学注释｜原第 54 行：计算右侧表达式，并把结果保存到变量或字段 f"{'用户' if item.get('role')。
        f"{'用户' if item.get('role') == 'user' else '助手'}：{item.get('content', '')[:600]}"
        # 教学注释｜原第 55 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
        for item in recent
    # 教学注释｜原第 56 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    )


# 教学注释｜原第 59 行：定义函数 _json_object；缩进代码构成函数体，只有调用时才执行。
def _json_object(text: str) -> dict[str, object]:
    # 教学注释｜原第 60 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """从可能夹带说明文字的模型响应中提取首个 JSON 对象。"""
    # 教学注释｜原第 61 行：使用结构化模式匹配，根据值的形状选择处理分支。
    match = re.search(r"\{.*\}", text, flags=re.DOTALL)
    # 教学注释｜原第 62 行：条件判断；表达式为真时执行下面缩进代码块。
    if not match:
        # 教学注释｜原第 63 行：主动抛出异常，阻止无效状态继续向后运行。
        raise ValueError("模型没有返回 JSON 对象")
    # 教学注释｜原第 64 行：给变量 payload 赋值：准备保存或刚读取出的 JSON 主体数据。
    payload = json.loads(match.group(0))
    # 教学注释｜原第 65 行：条件判断；表达式为真时执行下面缩进代码块。
    if not isinstance(payload, dict):
        # 教学注释｜原第 66 行：主动抛出异常，阻止无效状态继续向后运行。
        raise ValueError("模型返回的 JSON 不是对象")
    # 教学注释｜原第 67 行：结束当前函数，并把右侧结果返回给调用者。
    return payload


# 教学注释｜原第 70 行：定义名为 DeepSeekGenerator 的类，把相关数据和行为组织成可实例化的对象。
class DeepSeekGenerator:
    # 教学注释｜原第 71 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """通过 OpenAI 兼容接口调用 DeepSeek 的生成适配器。"""

    # 教学注释｜原第 73 行：定义函数 __init__；缩进代码构成函数体，只有调用时才执行。
    def __init__(self, settings: Settings) -> None:
        # 教学注释｜原第 74 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """保存模型与服务端点设置，实际客户端在调用时创建。"""
        # 教学注释｜原第 75 行：把右侧值保存为当前对象的实例属性，供其他方法继续使用。
        self.settings = settings

    # 教学注释｜原第 77 行：定义函数 _completion；缩进代码构成函数体，只有调用时才执行。
    def _completion(
        # 教学注释｜原第 78 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        self,
        # 教学注释｜原第 79 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        *,
        # 教学注释｜原第 80 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        system: str,
        # 教学注释｜原第 81 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        user: str,
        # 教学注释｜原第 82 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        max_tokens: int,
        # 教学注释｜原第 83 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        temperature: float,
    # 教学注释｜原第 84 行：这一行开启一个新的缩进代码块，下一行必须比它多缩进。
    ) -> str:
        # 教学注释｜原第 85 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """执行一次非流式聊天补全，并统一转换依赖与网络异常。"""
        # 教学注释｜原第 86 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
        try:
            # 教学注释｜原第 87 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
            from openai import OpenAI
        # 教学注释｜原第 88 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
        except ImportError as error:
            # 教学注释｜原第 89 行：主动抛出异常，阻止无效状态继续向后运行。
            raise GenerationError("缺少 openai，请先运行 pip install -e .") from error
        # 教学注释｜原第 90 行：给变量 client 赋值：调用外部 API 的客户端对象。
        client = OpenAI(
            # 教学注释｜原第 91 行：计算右侧表达式，并把结果保存到变量或字段 api_key。
            api_key=self.settings.require_api_key(),
            # 教学注释｜原第 92 行：计算右侧表达式，并把结果保存到变量或字段 base_url。
            base_url=self.settings.deepseek_base_url,
        # 教学注释｜原第 93 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
        # 教学注释｜原第 94 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
        try:
            # 教学注释｜原第 95 行：给变量 response 赋值：外部模型或函数返回的响应对象。
            response = client.chat.completions.create(
                # 教学注释｜原第 96 行：计算右侧表达式，并把结果保存到变量或字段 model。
                model=self.settings.deepseek_model,
                # 教学注释｜原第 97 行：计算右侧表达式，并把结果保存到变量或字段 messages。
                messages=[
                    # 教学注释｜原第 98 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（20 个空格）判断它所属的函数、条件或数据结构。
                    {"role": "system", "content": system},
                    # 教学注释｜原第 99 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（20 个空格）判断它所属的函数、条件或数据结构。
                    {"role": "user", "content": user},
                # 教学注释｜原第 100 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
                ],
                # 教学注释｜原第 101 行：计算右侧表达式，并把结果保存到变量或字段 temperature。
                temperature=temperature,
                # 教学注释｜原第 102 行：计算右侧表达式，并把结果保存到变量或字段 max_tokens。
                max_tokens=max_tokens,
                # 教学注释｜原第 103 行：计算右侧表达式，并把结果保存到变量或字段 stream。
                stream=False,
                # 教学注释｜原第 104 行：计算右侧表达式，并把结果保存到变量或字段 extra_body。
                extra_body={"thinking": {"type": "disabled"}},
            # 教学注释｜原第 105 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
        # 教学注释｜原第 106 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
        except Exception as error:
            # 教学注释｜原第 107 行：主动抛出异常，阻止无效状态继续向后运行。
            raise GenerationError(f"DeepSeek 调用失败：{error}") from error
        # 教学注释｜原第 108 行：结束当前函数，并把右侧结果返回给调用者。
        return response.choices[0].message.content or ""

    # 教学注释｜原第 110 行：定义函数 assess_retrieval；缩进代码构成函数体，只有调用时才执行。
    def assess_retrieval(
        # 教学注释｜原第 111 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        self,
        # 教学注释｜原第 112 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        question: str,
        # 教学注释｜原第 113 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        results: Sequence[SearchResult],
        # 教学注释｜原第 114 行：计算右侧表达式，并把结果保存到变量或字段 history: Sequence[dict[str, str]] | None。
        history: Sequence[dict[str, str]] | None = None,
    # 教学注释｜原第 115 行：这一行开启一个新的缩进代码块，下一行必须比它多缩进。
    ) -> RetrievalDecision:
        # 教学注释｜原第 116 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """让模型判断候选资料是否足够，并在不足时生成改写查询。"""
        # 教学注释｜原第 117 行：给变量 response 赋值：外部模型或函数返回的响应对象。
        response = self._completion(
            # 教学注释｜原第 118 行：计算右侧表达式，并把结果保存到变量或字段 system。
            system=JUDGE_SYSTEM_PROMPT,
            # 教学注释｜原第 119 行：计算右侧表达式，并把结果保存到变量或字段 user。
            user=(
                # 教学注释｜原第 120 行：这是 f-string，会把花括号中的变量值插入最终字符串。
                f"对话上下文：\n{_history_text(history)}\n\n"
                # 教学注释｜原第 121 行：这是 f-string，会把花括号中的变量值插入最终字符串。
                f"当前问题：\n{question}\n\n"
                # 教学注释｜原第 122 行：这是 f-string，会把花括号中的变量值插入最终字符串。
                f"候选资料：\n{build_context(results)}"
            # 教学注释｜原第 123 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            ),
            # 教学注释｜原第 124 行：计算右侧表达式，并把结果保存到变量或字段 max_tokens。
            max_tokens=350,
            # 教学注释｜原第 125 行：计算右侧表达式，并把结果保存到变量或字段 temperature。
            temperature=0.0,
        # 教学注释｜原第 126 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
        # 教学注释｜原第 127 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
        try:
            # 教学注释｜原第 128 行：给变量 payload 赋值：准备保存或刚读取出的 JSON 主体数据。
            payload = _json_object(response)
            # 教学注释｜原第 129 行：计算右侧表达式，并把结果保存到变量或字段 sufficient。
            sufficient = bool(payload.get("sufficient", False))
            # 教学注释｜原第 130 行：计算右侧表达式，并把结果保存到变量或字段 reason。
            reason = str(payload.get("reason", "未给出判断原因")).strip()
            # 教学注释｜原第 131 行：计算右侧表达式，并把结果保存到变量或字段 next_query。
            next_query = str(payload.get("next_query", "")).strip()
        # 教学注释｜原第 132 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
        # 判断响应不可解析时宁可继续检索，降低误判“资料充分”的风险。
        # 教学注释｜原第 133 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
        except (ValueError, TypeError, json.JSONDecodeError):
            # 教学注释｜原第 134 行：结束当前函数，并把右侧结果返回给调用者。
            return RetrievalDecision(
                # 教学注释｜原第 135 行：计算右侧表达式，并把结果保存到变量或字段 sufficient。
                sufficient=False,
                # 教学注释｜原第 136 行：计算右侧表达式，并把结果保存到变量或字段 reason。
                reason="充分性判断格式异常，已自动补充检索一次以降低漏检风险。",
                # 教学注释｜原第 137 行：计算右侧表达式，并把结果保存到变量或字段 next_query。
                next_query=question,
            # 教学注释｜原第 138 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
        # 教学注释｜原第 139 行：结束当前函数，并把右侧结果返回给调用者。
        return RetrievalDecision(
            # 教学注释｜原第 140 行：计算右侧表达式，并把结果保存到变量或字段 sufficient。
            sufficient=sufficient,
            # 教学注释｜原第 141 行：计算右侧表达式，并把结果保存到变量或字段 reason。
            reason=reason or ("资料足以回答。" if sufficient else "资料仍不完整。"),
            # 教学注释｜原第 142 行：计算右侧表达式，并把结果保存到变量或字段 next_query。
            next_query="" if sufficient else (next_query or question),
        # 教学注释｜原第 143 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )

    # 教学注释｜原第 145 行：定义函数 answer；缩进代码构成函数体，只有调用时才执行。
    def answer(
        # 教学注释｜原第 146 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        self,
        # 教学注释｜原第 147 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        question: str,
        # 教学注释｜原第 148 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        results: Sequence[SearchResult],
        # 教学注释｜原第 149 行：这是 rag_core/generator.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        *,
        # 教学注释｜原第 150 行：计算右侧表达式，并把结果保存到变量或字段 knowledge_base_sufficient: bool。
        knowledge_base_sufficient: bool = True,
        # 教学注释｜原第 151 行：计算右侧表达式，并把结果保存到变量或字段 history: Sequence[dict[str, str]] | None。
        history: Sequence[dict[str, str]] | None = None,
    # 教学注释｜原第 152 行：这一行开启一个新的缩进代码块，下一行必须比它多缩进。
    ) -> str:
        # 教学注释｜原第 153 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """依据检索资料、充分性结论和对话历史生成带引用的回答。"""
        # 教学注释｜原第 154 行：给变量 response 赋值：外部模型或函数返回的响应对象。
        response = self._completion(
            # 教学注释｜原第 155 行：计算右侧表达式，并把结果保存到变量或字段 system。
            system=ANSWER_SYSTEM_PROMPT,
            # 教学注释｜原第 156 行：计算右侧表达式，并把结果保存到变量或字段 user。
            user=(
                # 教学注释｜原第 157 行：这是 f-string，会把花括号中的变量值插入最终字符串。
                f"对话上下文：\n{_history_text(history)}\n\n"
                # 教学注释｜原第 158 行：这是 f-string，会把花括号中的变量值插入最终字符串。
                f"问题：\n{question}\n\n"
                # 教学注释｜原第 159 行：这是 f-string，会把花括号中的变量值插入最终字符串。
                f"检索充分性：{'充分' if knowledge_base_sufficient else '不足'}\n\n"
                # 教学注释｜原第 160 行：这是 f-string，会把花括号中的变量值插入最终字符串。
                f"检索资料：\n{build_context(results)}"
            # 教学注释｜原第 161 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            ),
            # 教学注释｜原第 162 行：计算右侧表达式，并把结果保存到变量或字段 max_tokens。
            max_tokens=1900,
            # 教学注释｜原第 163 行：计算右侧表达式，并把结果保存到变量或字段 temperature。
            temperature=0.1,
        # 教学注释｜原第 164 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
        # 教学注释｜原第 165 行：结束当前函数，并把右侧结果返回给调用者。
        return response or "模型没有返回文本。"
