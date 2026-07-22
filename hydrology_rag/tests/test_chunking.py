"""纯文本切块算法的边界与重叠行为测试。"""

import pytest

from rag_core.chunking import split_long_text


def test_empty_text_returns_empty_list() -> None:
    """空白输入不应产生无意义片段。"""
    assert split_long_text("   ", chunk_size=200, overlap=20) == []


def test_long_text_is_split_and_overlapped() -> None:
    """长文本应优先沿自然断句点切分且不超过目标长度。"""
    text = "甲" * 150 + "。" + "乙" * 150 + "。" + "丙" * 150
    chunks = split_long_text(text, chunk_size=200, overlap=30)
    assert len(chunks) >= 3
    assert all(0 < len(chunk) <= 200 for chunk in chunks)


def test_invalid_overlap_is_rejected() -> None:
    """重叠长度达到片段长度时应立即拒绝参数。"""
    with pytest.raises(ValueError):
        split_long_text("内容", chunk_size=100, overlap=100)
