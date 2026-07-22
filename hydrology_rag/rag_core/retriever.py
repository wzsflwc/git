"""检索层：向量语义和关键词混合排序。"""

from __future__ import annotations

import re

import numpy as np

from .embedding import Embedder, SentenceTransformerEmbedder
from .errors import IndexErrorBase
from .models import Chunk, SearchResult
from .settings import Settings
from .storage import load_index

QUERY_PREFIX = "为这个句子生成表示以用于检索相关文章："
ASCII_WORD_RE = re.compile(r"[a-zA-Z0-9_\.%-]+")
CJK_RE = re.compile(r"[\u3400-\u9fff]+")


def keyword_tokens(text: str) -> set[str]:
    """提取英文词、完整中文序列及中文二元词作为关键词集合。"""
    lowered = text.lower()
    tokens = set(ASCII_WORD_RE.findall(lowered))
    for sequence in CJK_RE.findall(lowered):
        if len(sequence) == 1:
            tokens.add(sequence)
        else:
            tokens.add(sequence)
            tokens.update(sequence[index : index + 2] for index in range(len(sequence) - 1))
    return tokens


def minmax(values: np.ndarray) -> np.ndarray:
    """把一维得分缩放到 0～1；常量数组直接归零。"""
    minimum = float(values.min())
    maximum = float(values.max())
    if maximum - minimum < 1e-8:
        return np.zeros_like(values, dtype=np.float32)
    return ((values - minimum) / (maximum - minimum)).astype(np.float32)


class HybridRetriever:
    """融合语义向量与关键词命中率的本地检索器。"""

    def __init__(self, settings: Settings, embedder: Embedder | None = None) -> None:
        """加载现有索引，并预计算每个片段的关键词集合。"""
        payload, self._embeddings = load_index(settings)
        if payload.get("embedding_model") != settings.embedding_model:
            raise IndexErrorBase("当前向量模型与建库时不同，请重新建立索引。")
        self.settings = settings
        self.chunks = [Chunk.from_dict(item) for item in payload["chunks"]]
        self.sources = list(payload.get("sources", []))
        self._embedder = embedder or SentenceTransformerEmbedder(settings.embedding_model)
        self._keyword_sets = [keyword_tokens(chunk.text) for chunk in self.chunks]

    @property
    def stats(self) -> dict[str, int | str]:
        """返回知识库来源数、片段数和向量模型名称。"""
        return {
            "source_count": len(self.sources),
            "chunk_count": len(self.chunks),
            "embedding_model": self.settings.embedding_model,
        }

    def search(self, question: str, top_k: int | None = None) -> list[SearchResult]:
        """检索问题并返回兼顾相关性与来源多样性的排序结果。"""
        question = question.strip()
        if not question:
            return []

        # BGE 检索模型用查询前缀区分“问题”和普通文档文本。
        query_vector = self._embedder.encode([QUERY_PREFIX + question])[0]
        raw_vector = self._embeddings @ query_vector.astype(np.float32)
        query_keywords = keyword_tokens(question)
        raw_keyword = np.array(
            [
                len(query_keywords & chunk_tokens) / max(1, len(query_keywords))
                for chunk_tokens in self._keyword_sets
            ],
            dtype=np.float32,
        )
        # 两路分数先归一化再按配置权重融合，避免量纲差异主导排序。
        final = self.settings.vector_weight * minmax(raw_vector) + (
            1 - self.settings.vector_weight
        ) * minmax(raw_keyword)

        wanted = min(max(1, top_k or self.settings.top_k), len(final))
        pool_size = min(max(wanted * 4, wanted), len(final))
        pool = np.argpartition(final, -pool_size)[-pool_size:]
        ordered = pool[np.argsort(final[pool])[::-1]]

        # 第一遍限制同一文件定位最多出现两次，减少结果被单一段落占满。
        selected: list[int] = []
        locator_counts: dict[tuple[str, str], int] = {}
        for value in ordered:
            index = int(value)
            chunk = self.chunks[index]
            key = (chunk.source_path, chunk.locator)
            if locator_counts.get(key, 0) >= 2:
                continue
            locator_counts[key] = locator_counts.get(key, 0) + 1
            selected.append(index)
            if len(selected) == wanted:
                break

        # 若多样性约束导致数量不足，再用剩余高分结果补齐。
        for value in ordered:
            index = int(value)
            if len(selected) == wanted:
                break
            if index not in selected:
                selected.append(index)

        return [
            SearchResult(
                rank=rank,
                score=float(final[index]),
                vector_score=float(raw_vector[index]),
                keyword_score=float(raw_keyword[index]),
                chunk=self.chunks[index],
            )
            for rank, index in enumerate(selected, start=1)
        ]
