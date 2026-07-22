"""本地 OCR 适配层：延迟加载模型，避免普通文本建库承担额外开销。"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from io import BytesIO
from pathlib import Path

import numpy as np

from .errors import DocumentLoadError


@dataclass(frozen=True, slots=True)
class OCRResult:
    """OCR 文本、有效行数和平均置信度。"""

    text: str
    line_count: int
    average_score: float


@lru_cache(maxsize=1)
def _engine() -> object:
    """创建并缓存唯一的 RapidOCR 引擎实例。"""
    try:
        from rapidocr import RapidOCR
    except ImportError as error:
        raise DocumentLoadError("图片 OCR 依赖未安装，请运行 pip install -e . 后重试。") from error
    return RapidOCR()


def ocr_image(image: str | Path | bytes, minimum_score: float = 0.45) -> OCRResult:
    """识别图片中的中英文文字，不把低置信度噪声写入知识库。"""
    try:
        from PIL import Image
    except ImportError as error:
        raise DocumentLoadError("缺少 Pillow，无法读取图片。") from error

    try:
        if isinstance(image, bytes):
            source = BytesIO(image)
        else:
            source = str(image)
        with Image.open(source) as opened:
            pixels = np.asarray(opened.convert("RGB"))
        output = _engine()(pixels)
    except DocumentLoadError:
        raise
    except Exception as error:
        raise DocumentLoadError(f"图片 OCR 失败：{error}") from error

    # RapidOCR 的返回对象可能没有结果字段，因此统一回退为空元组。
    texts = tuple(getattr(output, "txts", ()) or ())
    scores = tuple(float(value) for value in (getattr(output, "scores", ()) or ()))
    accepted = [
        text.strip()
        for text, score in zip(texts, scores, strict=False)
        if text and text.strip() and score >= minimum_score
    ]
    accepted_scores = [score for score in scores if score >= minimum_score]
    average = sum(accepted_scores) / len(accepted_scores) if accepted_scores else 0.0
    return OCRResult(text="\n".join(accepted), line_count=len(accepted), average_score=average)
