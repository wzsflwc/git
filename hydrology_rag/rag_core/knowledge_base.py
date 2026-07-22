"""知识库文件管理：校验上传、避免覆盖并以原子方式落盘。"""

from __future__ import annotations

import hashlib
import os
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

from .loaders import SUPPORTED_EXTENSIONS

INVALID_FILENAME_RE = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


class UploadedFileLike(Protocol):
    name: str
    size: int

    def getvalue(self) -> bytes: ...


@dataclass(frozen=True, slots=True)
class UploadOutcome:
    original_name: str
    saved_path: Path | None
    status: str
    message: str


def supported_upload_types() -> list[str]:
    return sorted(extension.lstrip(".") for extension in SUPPORTED_EXTENSIONS)


def _safe_filename(name: str) -> str:
    cleaned = INVALID_FILENAME_RE.sub("_", Path(name).name).strip(" .")
    return cleaned or "uploaded_file"


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _available_path(raw_dir: Path, filename: str, data: bytes) -> tuple[Path, bool]:
    candidate = raw_dir / filename
    if not candidate.exists():
        return candidate, False
    if candidate.is_file() and _sha256(candidate.read_bytes()) == _sha256(data):
        return candidate, True
    stem, suffix = candidate.stem, candidate.suffix
    for index in range(2, 10_000):
        alternative = raw_dir / f"{stem} ({index}){suffix}"
        if not alternative.exists():
            return alternative, False
    raise RuntimeError(f"无法为上传文件生成可用名称：{filename}")


def save_uploaded_files(
    files: list[UploadedFileLike],
    raw_dir: Path,
    max_file_mb: int,
) -> list[UploadOutcome]:
    raw_dir.mkdir(parents=True, exist_ok=True)
    limit = max_file_mb * 1024 * 1024
    outcomes: list[UploadOutcome] = []

    for uploaded in files:
        filename = _safe_filename(uploaded.name)
        suffix = Path(filename).suffix.lower()
        if suffix not in SUPPORTED_EXTENSIONS:
            outcomes.append(
                UploadOutcome(
                    uploaded.name, None, "rejected", f"不支持 {suffix or '无扩展名'} 格式"
                )
            )
            continue
        if uploaded.size > limit:
            outcomes.append(
                UploadOutcome(
                    uploaded.name,
                    None,
                    "rejected",
                    f"文件超过 {max_file_mb} MB 限制",
                )
            )
            continue

        data = uploaded.getvalue()
        target, duplicate = _available_path(raw_dir, filename, data)
        if duplicate:
            outcomes.append(UploadOutcome(uploaded.name, target, "unchanged", "相同文件已存在"))
            continue

        temporary = target.with_suffix(target.suffix + ".uploading")
        temporary.write_bytes(data)
        os.replace(temporary, target)
        outcomes.append(UploadOutcome(uploaded.name, target, "saved", f"已保存为 {target.name}"))
    return outcomes
