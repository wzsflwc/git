"""索引构建用例：发现文件、增量解析、向量化并保存。"""

from __future__ import annotations

import hashlib
import logging
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import numpy as np

from .chunking import split_long_text
from .embedding import Embedder, SentenceTransformerEmbedder
from .loaders import LEGACY_EXTENSIONS, SUPPORTED_EXTENSIONS, load_document
from .models import BuildSummary, Chunk
from .settings import Settings
from .storage import save_index, save_report, try_load_index

logger = logging.getLogger(__name__)


def path_key(path: Path | str) -> str:
    """生成不受 Windows 路径大小写影响的绝对路径键。"""
    return str(Path(path).resolve()).casefold()


def file_sha256(path: Path) -> str:
    """分块计算文件摘要，避免大文件一次性进入内存。"""
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for block in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def discover_files(settings: Settings) -> tuple[list[Path], list[str]]:
    """扫描所有资料目录，返回支持的文件及可恢复问题列表。"""
    files: dict[str, Path] = {}
    warnings: list[str] = []
    for root in settings.source_dirs:
        if not root.exists():
            warnings.append(f"资料目录不存在，已跳过：{root}")
            continue
        for path in root.rglob("*"):
            if not path.is_file() or path.name.startswith("~$"):
                continue
            suffix = path.suffix.lower()
            if suffix in SUPPORTED_EXTENSIONS:
                files[path_key(path)] = path.resolve()
            elif suffix in LEGACY_EXTENSIONS:
                warnings.append(
                    f"旧格式需要先另存为新格式：{path}（.doc→.docx、.ppt→.pptx、.xls→.xlsx）"
                )
    ordered = sorted(files.values(), key=lambda item: str(item).casefold())
    return ordered, warnings


def make_chunks(
    path: Path,
    source_hash: str,
    settings: Settings,
) -> tuple[list[Chunk], list[str]]:
    """解析一个文件并把其中各内容单元切成可索引片段。"""
    loaded = load_document(
        path,
        ocr_enabled=settings.ocr_enabled,
        ocr_max_pdf_pages=settings.ocr_max_pdf_pages,
    )
    chunks: list[Chunk] = []
    for part_number, part in enumerate(loaded.parts, start=1):
        # 将来源信息写入向量文本，使脱离界面检索时仍保留上下文。
        prefix = f"文件：{path.name}\n位置：{part.locator}\n"
        body_size = max(200, settings.chunk_size - len(prefix))
        pieces = split_long_text(part.text, body_size, settings.chunk_overlap)
        for piece_number, piece in enumerate(pieces, start=1):
            chunk_text = prefix + piece
            identity = f"{path.resolve()}|{source_hash}|{part_number}|{piece_number}|{chunk_text}"
            chunks.append(
                Chunk(
                    id=hashlib.sha256(identity.encode("utf-8")).hexdigest()[:24],
                    source=path.name,
                    source_path=str(path.resolve()),
                    source_hash=source_hash,
                    file_type=path.suffix.lower().lstrip("."),
                    locator=part.locator,
                    text=chunk_text,
                    content_kind=part.content_kind,
                    media_path=part.media_path,
                    media_page=part.media_page,
                )
            )
    return chunks, list(loaded.warnings)


def _reusable_sources(
    settings: Settings,
    old_index: tuple[dict[str, Any], np.ndarray] | None,
) -> dict[str, tuple[str, list[Chunk], np.ndarray]]:
    """从参数兼容的旧索引中整理出可按文件复用的片段和向量。"""
    if old_index is None:
        return {}
    payload, embeddings = old_index
    # 任何影响片段或向量含义的参数变化都会使旧索引失效。
    compatible = (
        payload.get("index_version") == settings.index_version
        and payload.get("embedding_model") == settings.embedding_model
        and payload.get("chunk_size") == settings.chunk_size
        and payload.get("chunk_overlap") == settings.chunk_overlap
    )
    if not compatible:
        return {}

    source_hashes = {
        path_key(item["path"]): str(item["sha256"]) for item in payload.get("sources", [])
    }
    chunk_objects = [Chunk.from_dict(item) for item in payload.get("chunks", [])]
    indices: dict[str, list[int]] = {}
    for index, chunk in enumerate(chunk_objects):
        indices.setdefault(path_key(chunk.source_path), []).append(index)

    reusable: dict[str, tuple[str, list[Chunk], np.ndarray]] = {}
    for key, item_indices in indices.items():
        reusable[key] = (
            source_hashes.get(key, ""),
            [chunk_objects[index] for index in item_indices],
            embeddings[item_indices],
        )
    return reusable


def build_index(settings: Settings, embedder: Embedder | None = None) -> BuildSummary:
    """增量构建知识库索引，仅重新解析和编码发生变化的文件。"""
    settings.ensure_directories()
    files, discovery_warnings = discover_files(settings)
    if not files:
        roots = "、".join(map(str, settings.source_dirs))
        raise FileNotFoundError(f"没有发现可读取的资料文件。已扫描：{roots}")

    reusable = _reusable_sources(settings, try_load_index(settings))
    max_bytes = settings.max_file_mb * 1024 * 1024
    entries: list[dict[str, Any]] = []
    report_files: list[dict[str, Any]] = []
    warnings = list(discovery_warnings)
    changed_texts: list[str] = []
    rebuilt_count = 0
    reused_count = 0

    # 先逐文件决定复用或重建；变更文本稍后统一批量编码。
    for path in files:
        if path.stat().st_size > max_bytes:
            warning = f"文件超过 {settings.max_file_mb} MB，已跳过：{path}"
            warnings.append(warning)
            report_files.append({"path": str(path), "status": "skipped", "reason": warning})
            continue

        source_hash = file_sha256(path)
        cached = reusable.get(path_key(path))
        if cached and cached[0] == source_hash:
            chunks, vectors = cached[1], cached[2]
            entries.append(
                {"path": path, "hash": source_hash, "chunks": chunks, "vectors": vectors}
            )
            reused_count += 1
            report_files.append({"path": str(path), "status": "reused", "chunks": len(chunks)})
            logger.info("复用 %s：%s 个片段", path.name, len(chunks))
            continue

        try:
            chunks, file_warnings = make_chunks(path, source_hash, settings)
        except Exception as error:
            warning = f"读取失败：{path}：{type(error).__name__}: {error}"
            warnings.append(warning)
            report_files.append({"path": str(path), "status": "failed", "reason": warning})
            logger.error("%s", warning)
            continue

        if not chunks:
            warning = f"未提取到文字，已跳过：{path}"
            warnings.append(warning)
            report_files.append({"path": str(path), "status": "empty", "reason": warning})
            continue

        start = len(changed_texts)
        changed_texts.extend(chunk.text for chunk in chunks)
        entries.append(
            {
                "path": path,
                "hash": source_hash,
                "chunks": chunks,
                "vectors": None,
                "vector_slice": (start, len(changed_texts)),
            }
        )
        rebuilt_count += 1
        warnings.extend(f"{path.name}：{warning}" for warning in file_warnings)
        report_files.append(
            {
                "path": str(path),
                "status": "rebuilt",
                "chunks": len(chunks),
                "warnings": file_warnings,
            }
        )
        logger.info("重建 %s：%s 个片段", path.name, len(chunks))

    if not entries:
        raise RuntimeError("所有文件都读取失败或为空，请查看日志。")

    # 合并编码能够充分利用向量模型的批处理能力。
    if changed_texts:
        active_embedder = embedder or SentenceTransformerEmbedder(settings.embedding_model)
        changed_vectors = active_embedder.encode(changed_texts)
        for entry in entries:
            if entry["vectors"] is None:
                start, end = entry["vector_slice"]
                entry["vectors"] = changed_vectors[start:end]

    all_chunks: list[Chunk] = []
    vector_groups: list[np.ndarray] = []
    sources: list[dict[str, Any]] = []
    for entry in entries:
        all_chunks.extend(entry["chunks"])
        vector_groups.append(entry["vectors"])
        sources.append(
            {
                "path": str(entry["path"].resolve()),
                "size": entry["path"].stat().st_size,
                "sha256": entry["hash"],
                "chunk_count": len(entry["chunks"]),
            }
        )

    # 片段和向量按同一 entries 顺序展开，二者下标必须始终一一对应。
    embeddings = np.concatenate(vector_groups, axis=0).astype(np.float32)
    created_at = datetime.now(UTC).isoformat()
    payload = {
        "index_version": settings.index_version,
        "created_at": created_at,
        "embedding_model": settings.embedding_model,
        "chunk_size": settings.chunk_size,
        "chunk_overlap": settings.chunk_overlap,
        "sources": sources,
        "chunks": [chunk.to_dict() for chunk in all_chunks],
    }
    report = {
        "created_at": created_at,
        "file_count": len(sources),
        "chunk_count": len(all_chunks),
        "files": report_files,
        "warnings": warnings,
    }
    save_index(settings, payload, embeddings)
    save_report(settings, report)
    return BuildSummary(
        file_count=len(sources),
        chunk_count=len(all_chunks),
        rebuilt_files=rebuilt_count,
        reused_files=reused_count,
        warning_count=len(warnings),
    )
