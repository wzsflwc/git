from pathlib import Path

from rag_core.loaders import load_document


def test_markdown_is_split_by_heading(tmp_path: Path) -> None:
    path = tmp_path / "sample.md"
    path.write_text("# 第一章\n正文一\n## 第二节\n正文二", encoding="utf-8")
    result = load_document(path)
    assert len(result.parts) == 2
    assert "第一章" in result.parts[0].locator
    assert "第二节" in result.parts[1].locator


def test_csv_keeps_row_location(tmp_path: Path) -> None:
    path = tmp_path / "sample.csv"
    path.write_text("name,value\nrainfall,10\nrunoff,6", encoding="utf-8")
    result = load_document(path)
    assert result.parts
    assert "第 1" in result.parts[0].locator
    assert "rainfall" in result.parts[0].text
