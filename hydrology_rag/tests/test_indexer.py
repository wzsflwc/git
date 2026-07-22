"""索引增量构建与文件级向量复用测试。"""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np

from rag_core.indexer import build_index
from rag_core.settings import Settings


class FakeEmbedder:
    """测试替身：不用下载真实模型，也能验证索引流程。"""

    def encode(self, texts: Sequence[str]) -> np.ndarray:
        """按关键词生成确定性三维向量。"""
        vectors = []
        for text in texts:
            vector = np.array(
                [float("降雨" in text), float("蒸发" in text), 1.0],
                dtype=np.float32,
            )
            vector /= np.linalg.norm(vector)
            vectors.append(vector)
        return np.vstack(vectors)


def test_second_build_reuses_unchanged_files(settings: Settings) -> None:
    """连续两次建库时，未变化文件应全部复用旧向量。"""
    (settings.raw_dir / "a.txt").write_text("降雨形成径流。", encoding="utf-8")
    (settings.raw_dir / "b.txt").write_text("蒸发消耗水量。", encoding="utf-8")

    first = build_index(settings, embedder=FakeEmbedder())
    second = build_index(settings, embedder=FakeEmbedder())

    assert first.rebuilt_files == 2
    assert second.rebuilt_files == 0
    assert second.reused_files == 2


def test_only_changed_file_is_rebuilt(settings: Settings) -> None:
    """修改一个来源文件后只应重建该文件。"""
    first_file = settings.raw_dir / "a.txt"
    second_file = settings.raw_dir / "b.txt"
    first_file.write_text("降雨形成径流。", encoding="utf-8")
    second_file.write_text("蒸发消耗水量。", encoding="utf-8")
    build_index(settings, embedder=FakeEmbedder())

    first_file.write_text("降雨和入渗共同影响径流。", encoding="utf-8")
    summary = build_index(settings, embedder=FakeEmbedder())

    assert summary.rebuilt_files == 1
    assert summary.reused_files == 1
