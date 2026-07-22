"""索引的持久化：只负责读取和安全写入文件。"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import numpy as np

from .errors import IndexErrorBase
from .settings import Settings


def _atomic_write_text(path: Path, text: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(text, encoding="utf-8")
    os.replace(temporary, path)


def _atomic_save_array(path: Path, array: np.ndarray) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("wb") as file:
        np.save(file, array)
    os.replace(temporary, path)


def save_index(settings: Settings, payload: dict[str, Any], embeddings: np.ndarray) -> None:
    settings.ensure_directories()
    _atomic_save_array(settings.embeddings_file, embeddings)
    _atomic_write_text(
        settings.chunks_file,
        json.dumps(payload, ensure_ascii=False, indent=2),
    )


def save_report(settings: Settings, report: dict[str, Any]) -> None:
    settings.ensure_directories()
    _atomic_write_text(
        settings.build_report_file,
        json.dumps(report, ensure_ascii=False, indent=2),
    )


def load_index(settings: Settings) -> tuple[dict[str, Any], np.ndarray]:
    if not settings.chunks_file.exists() or not settings.embeddings_file.exists():
        raise IndexErrorBase("知识库索引不存在，请先运行：python main.py build")
    try:
        payload = json.loads(settings.chunks_file.read_text(encoding="utf-8"))
        embeddings = np.load(settings.embeddings_file)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        raise IndexErrorBase("知识库索引损坏，请重新运行 python main.py build") from error

    if len(payload.get("chunks", [])) != len(embeddings):
        raise IndexErrorBase("文本片段与向量数量不一致，请重新建立索引。")
    return payload, embeddings


def try_load_index(settings: Settings) -> tuple[dict[str, Any], np.ndarray] | None:
    try:
        return load_index(settings)
    except IndexErrorBase:
        return None
