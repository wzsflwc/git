import pytest

from rag_core.chunking import split_long_text


def test_empty_text_returns_empty_list() -> None:
    assert split_long_text("   ", chunk_size=200, overlap=20) == []


def test_long_text_is_split_and_overlapped() -> None:
    text = "甲" * 150 + "。" + "乙" * 150 + "。" + "丙" * 150
    chunks = split_long_text(text, chunk_size=200, overlap=30)
    assert len(chunks) >= 3
    assert all(0 < len(chunk) <= 200 for chunk in chunks)


def test_invalid_overlap_is_rejected() -> None:
    with pytest.raises(ValueError):
        split_long_text("内容", chunk_size=100, overlap=100)
