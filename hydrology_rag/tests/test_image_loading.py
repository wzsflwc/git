"""图片 OCR 加载结果与原始媒体引用测试。"""

from __future__ import annotations

from pathlib import Path

from rag_core.loaders import load_document
from rag_core.ocr import OCRResult


def test_image_ocr_keeps_original_media_reference(monkeypatch, tmp_path: Path) -> None:
    """OCR 文本进入索引时仍应保留可供界面预览的原图路径。"""
    path = tmp_path / "diagram.png"
    path.write_bytes(b"fake-image")
    # 用固定 OCR 结果隔离真实模型和图片解码依赖。
    monkeypatch.setattr(
        "rag_core.loaders.ocr_image",
        lambda _: OCRResult(text="降雨 产流 汇流", line_count=3, average_score=0.96),
    )

    result = load_document(path)

    assert result.parts[0].content_kind == "image_ocr"
    assert result.parts[0].media_path == str(path.resolve())
    assert "降雨" in result.parts[0].text
