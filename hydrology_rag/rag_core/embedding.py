"""Embedding 抽象与默认实现。"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

import numpy as np


class Embedder(Protocol):
    """任何满足 encode 接口的对象都可以替换默认向量模型。"""

    def encode(self, texts: Sequence[str]) -> np.ndarray: ...


class SentenceTransformerEmbedder:
    def __init__(self, model_name: str) -> None:
        try:
            from sentence_transformers import SentenceTransformer
        except ImportError as error:
            raise RuntimeError("缺少 sentence-transformers，请先运行 pip install -e .") from error
        self._model = SentenceTransformer(model_name)

    def encode(self, texts: Sequence[str]) -> np.ndarray:
        return self._model.encode(
            list(texts),
            batch_size=32,
            show_progress_bar=len(texts) > 1,
            normalize_embeddings=True,
            convert_to_numpy=True,
        ).astype(np.float32)
