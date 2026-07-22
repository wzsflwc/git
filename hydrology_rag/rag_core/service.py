"""应用服务层：编排检索循环、证据合并与最终回答。"""

from __future__ import annotations

from collections.abc import Sequence

from .generator import DeepSeekGenerator
from .models import AnswerResult, RetrievalRound, SearchResult
from .retriever import HybridRetriever
from .settings import Settings


class RAGService:
    def __init__(
        self,
        retriever: HybridRetriever,
        generator: DeepSeekGenerator,
    ) -> None:
        self.retriever = retriever
        self.generator = generator

    @classmethod
    def create(cls, settings: Settings) -> RAGService:
        return cls(
            retriever=HybridRetriever(settings),
            generator=DeepSeekGenerator(settings),
        )

    @property
    def stats(self) -> dict[str, int | str]:
        return self.retriever.stats

    @property
    def sources(self) -> list[dict]:
        return self.retriever.sources

    @property
    def chunks(self) -> list:
        return self.retriever.chunks

    def search(self, question: str, top_k: int | None = None) -> list[SearchResult]:
        return self.retriever.search(question, top_k)

    @staticmethod
    def _merge_results(
        accumulated: dict[str, SearchResult],
        incoming: Sequence[SearchResult],
    ) -> None:
        for result in incoming:
            previous = accumulated.get(result.chunk.id)
            if previous is None or result.score > previous.score:
                accumulated[result.chunk.id] = result

    @staticmethod
    def _rank_results(results: Sequence[SearchResult], limit: int) -> list[SearchResult]:
        ordered = sorted(results, key=lambda item: item.score, reverse=True)[:limit]
        return [
            SearchResult(
                rank=rank,
                score=item.score,
                vector_score=item.vector_score,
                keyword_score=item.keyword_score,
                chunk=item.chunk,
            )
            for rank, item in enumerate(ordered, start=1)
        ]

    def answer_with_trace(
        self,
        question: str,
        top_k: int | None = None,
        history: Sequence[dict[str, str]] | None = None,
    ) -> AnswerResult:
        wanted = top_k or self.retriever.settings.top_k
        query = question.strip()
        accumulated: dict[str, SearchResult] = {}
        rounds: list[RetrievalRound] = []
        sufficient = False

        for round_number in range(1, self.retriever.settings.max_search_rounds + 1):
            current = self.search(query, wanted)
            self._merge_results(accumulated, current)
            candidates = self._rank_results(list(accumulated.values()), wanted * 2)
            decision = self.generator.assess_retrieval(question, candidates, history)
            rounds.append(
                RetrievalRound(
                    number=round_number,
                    query=query,
                    result_count=len(current),
                    sufficient=decision.sufficient,
                    reason=decision.reason,
                )
            )
            sufficient = decision.sufficient
            if sufficient or round_number >= self.retriever.settings.max_search_rounds:
                break
            query = decision.next_query or question

        sources = self._rank_results(list(accumulated.values()), wanted * 2)
        answer = self.generator.answer(
            question,
            sources,
            knowledge_base_sufficient=sufficient,
            history=history,
        )
        return AnswerResult(
            answer=answer,
            sources=tuple(sources),
            rounds=tuple(rounds),
            knowledge_base_sufficient=sufficient,
        )

    def answer(
        self,
        question: str,
        top_k: int | None = None,
    ) -> tuple[str, list[SearchResult]]:
        result = self.answer_with_trace(question, top_k)
        return result.answer, list(result.sources)
