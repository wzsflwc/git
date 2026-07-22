"""应用服务层：编排检索循环、证据合并与最终回答。"""

from __future__ import annotations

from collections.abc import Sequence

from .generator import DeepSeekGenerator
from .models import AnswerResult, RetrievalRound, SearchResult
from .retriever import HybridRetriever
from .settings import Settings


class RAGService:
    """对界面与命令行暴露的 RAG 应用服务门面。"""

    def __init__(
        self,
        retriever: HybridRetriever,
        generator: DeepSeekGenerator,
    ) -> None:
        """注入检索器和生成器，便于测试时替换为轻量假对象。"""
        self.retriever = retriever
        self.generator = generator

    @classmethod
    def create(cls, settings: Settings) -> RAGService:
        """根据设置创建默认检索器与 DeepSeek 生成器。"""
        return cls(
            retriever=HybridRetriever(settings),
            generator=DeepSeekGenerator(settings),
        )

    @property
    def stats(self) -> dict[str, int | str]:
        """透传当前知识库的概要统计。"""
        return self.retriever.stats

    @property
    def sources(self) -> list[dict]:
        """返回索引记录的来源文件元数据。"""
        return self.retriever.sources

    @property
    def chunks(self) -> list:
        """返回索引中的全部片段对象。"""
        return self.retriever.chunks

    def search(self, question: str, top_k: int | None = None) -> list[SearchResult]:
        """执行一次不调用大模型的本地检索。"""
        return self.retriever.search(question, top_k)

    @staticmethod
    def _merge_results(
        accumulated: dict[str, SearchResult],
        incoming: Sequence[SearchResult],
    ) -> None:
        """按片段编号合并结果，同一片段只保留最高分版本。"""
        for result in incoming:
            previous = accumulated.get(result.chunk.id)
            if previous is None or result.score > previous.score:
                accumulated[result.chunk.id] = result

    @staticmethod
    def _rank_results(results: Sequence[SearchResult], limit: int) -> list[SearchResult]:
        """按综合得分截断结果，并重新生成连续引用排名。"""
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
        """运行至多配置轮数的检索—判断循环，并返回完整轨迹。"""
        wanted = top_k or self.retriever.settings.top_k
        query = question.strip()
        accumulated: dict[str, SearchResult] = {}
        rounds: list[RetrievalRound] = []
        sufficient = False

        # 每轮都合并旧证据，避免改写查询后丢失第一轮的有效片段。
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
        """兼容简单调用方，仅返回答案文本和引用结果。"""
        result = self.answer_with_trace(question, top_k)
        return result.answer, list(result.sources)
