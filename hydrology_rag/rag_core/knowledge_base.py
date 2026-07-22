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
    """Streamlit 上传对象所需的最小接口。"""

    name: str
    size: int

    def getvalue(self) -> bytes:
        """返回上传文件的完整二进制内容。"""
        ...


@dataclass(frozen=True, slots=True)
class UploadOutcome:
    """单个上传文件的保存状态及面向用户的说明。"""

    original_name: str
    saved_path: Path | None
    status: str
    message: str


def supported_upload_types() -> list[str]:
    """返回去掉点号、可直接传给上传组件的扩展名列表。"""
    return sorted(extension.lstrip(".") for extension in SUPPORTED_EXTENSIONS)


def _safe_filename(name: str) -> str:
    """移除目录部分和 Windows 非法字符，得到安全文件名。"""
    cleaned = INVALID_FILENAME_RE.sub("_", Path(name).name).strip(" .")
    return cleaned or "uploaded_file"


def _sha256(data: bytes) -> str:
    """计算二进制内容的 SHA-256 摘要。"""
    return hashlib.sha256(data).hexdigest()


def _available_path(raw_dir: Path, filename: str, data: bytes) -> tuple[Path, bool]:
    """为文件选择不冲突的保存路径，并识别内容完全相同的副本。"""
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
    """校验并原子保存一批上传文件，逐个返回处理结果。"""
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

        # 只有格式和体积校验通过后才把完整文件读取到内存。
        data = uploaded.getvalue()
        target, duplicate = _available_path(raw_dir, filename, data)
        if duplicate:
            outcomes.append(UploadOutcome(uploaded.name, target, "unchanged", "相同文件已存在"))
            continue

        # 临时文件写完后再替换目标，防止中断留下损坏文件。
        temporary = target.with_suffix(target.suffix + ".uploading")
        temporary.write_bytes(data)
        os.replace(temporary, target)
        outcomes.append(UploadOutcome(uploaded.name, target, "saved", f"已保存为 {target.name}"))
    return outcomes
