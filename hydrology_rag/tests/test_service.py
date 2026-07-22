"""RAG 服务多轮检索编排测试。"""

from __future__ import annotations

from dataclasses import dataclass

from rag_core.models import Chunk, RetrievalDecision, SearchResult
from rag_core.service import RAGService


def make_result(chunk_id: str, rank: int = 1) -> SearchResult:
    """构造字段完整、内容可预测的检索结果。"""
    return SearchResult(
        rank=rank,
        score=1.0,
        vector_score=0.9,
        keyword_score=0.8,
        chunk=Chunk(
            id=chunk_id,
            source=f"{chunk_id}.txt",
            source_path=f"/{chunk_id}.txt",
            source_hash="hash",
            file_type="txt",
            locator="全文",
            text=f"片段 {chunk_id}",
        ),
    )


@dataclass
class FakeSettings:
    """服务测试仅需要的检索数量与最大轮数配置。"""

    top_k: int = 2
    max_search_rounds: int = 2


class FakeRetriever:
    """记录查询并为每轮返回不同片段的检索器替身。"""

    settings = FakeSettings()
    sources: list[dict] = []
    chunks: list[Chunk] = []

    def __init__(self) -> None:
        """初始化查询调用记录。"""
        self.queries: list[str] = []

    @property
    def stats(self) -> dict:
        """返回固定的空知识库统计。"""
        return {"source_count": 0, "chunk_count": 0, "embedding_model": "fake"}

    def search(self, query: str, top_k: int | None = None) -> list[SearchResult]:
        """记录查询，并让第一、二轮返回不同片段。"""
        self.queries.append(query)
        return [make_result("first" if len(self.queries) == 1 else "second")]


class FakeGenerator:
    """先判定证据不足、再判定充分的生成器替身。"""

    def __init__(self) -> None:
        """准备两轮依次消费的充分性判断。"""
        self.decisions = [
            RetrievalDecision(False, "缺少关键条件", "改写后的查询"),
            RetrievalDecision(True, "证据已经覆盖", ""),
        ]

    def assess_retrieval(self, question, results, history=None):
        """按预设顺序返回下一条充分性判断。"""
        return self.decisions.pop(0)

    def answer(self, question, results, *, knowledge_base_sufficient, history=None):
        """确认服务已达到充分状态后返回固定答案。"""
        assert knowledge_base_sufficient is True
        return "完成"


def test_service_runs_second_search_when_first_round_is_insufficient() -> None:
    """第一轮证据不足时应使用改写查询继续第二轮。"""
    retriever = FakeRetriever()
    service = RAGService(retriever, FakeGenerator())  # type: ignore[arg-type]

    result = service.answer_with_trace("原问题")

    assert retriever.queries == ["原问题", "改写后的查询"]
    assert len(result.rounds) == 2
    assert {source.chunk.id for source in result.sources} == {"first", "second"}
    assert result.knowledge_base_sufficient is True
