"""混合检索器端到端相关性测试。"""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np

from rag_core.indexer import build_index
from rag_core.retriever import HybridRetriever
from rag_core.settings import Settings


class FakeEmbedder:
    """通过关键词生成确定向量的检索测试替身。"""

    def encode(self, texts: Sequence[str]) -> np.ndarray:
        """返回可区分“降雨”和“蒸发”的归一化向量。"""
        vectors = []
        for text in texts:
            vector = np.array(
                [float("降雨" in text), float("蒸发" in text), 0.1],
                dtype=np.float32,
            )
            vector /= np.linalg.norm(vector)
            vectors.append(vector)
        return np.vstack(vectors)


def test_retriever_returns_relevant_document(settings: Settings) -> None:
    """查询降雨时应把降雨资料排在蒸发资料之前。"""
    (settings.raw_dir / "rain.txt").write_text("降雨会形成地表径流。", encoding="utf-8")
    (settings.raw_dir / "evaporation.txt").write_text("蒸发是水分损失过程。", encoding="utf-8")
    embedder = FakeEmbedder()
    build_index(settings, embedder=embedder)

    retriever = HybridRetriever(settings, embedder=embedder)
    results = retriever.search("降雨怎样形成径流", top_k=1)

    assert len(results) == 1
    assert results[0].chunk.source == "rain.txt"
