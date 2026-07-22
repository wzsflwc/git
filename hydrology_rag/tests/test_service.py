from __future__ import annotations

from dataclasses import dataclass

from rag_core.models import Chunk, RetrievalDecision, SearchResult
from rag_core.service import RAGService


def make_result(chunk_id: str, rank: int = 1) -> SearchResult:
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
    top_k: int = 2
    max_search_rounds: int = 2


class FakeRetriever:
    settings = FakeSettings()
    sources: list[dict] = []
    chunks: list[Chunk] = []

    def __init__(self) -> None:
        self.queries: list[str] = []

    @property
    def stats(self) -> dict:
        return {"source_count": 0, "chunk_count": 0, "embedding_model": "fake"}

    def search(self, query: str, top_k: int | None = None) -> list[SearchResult]:
        self.queries.append(query)
        return [make_result("first" if len(self.queries) == 1 else "second")]


class FakeGenerator:
    def __init__(self) -> None:
        self.decisions = [
            RetrievalDecision(False, "缺少关键条件", "改写后的查询"),
            RetrievalDecision(True, "证据已经覆盖", ""),
        ]

    def assess_retrieval(self, question, results, history=None):
        return self.decisions.pop(0)

    def answer(self, question, results, *, knowledge_base_sufficient, history=None):
        assert knowledge_base_sufficient is True
        return "完成"


def test_service_runs_second_search_when_first_round_is_insufficient() -> None:
    retriever = FakeRetriever()
    service = RAGService(retriever, FakeGenerator())  # type: ignore[arg-type]

    result = service.answer_with_trace("原问题")

    assert retriever.queries == ["原问题", "改写后的查询"]
    assert len(result.rounds) == 2
    assert {source.chunk.id for source in result.sources} == {"first", "second"}
    assert result.knowledge_base_sufficient is True
