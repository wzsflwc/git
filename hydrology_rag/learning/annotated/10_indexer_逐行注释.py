# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：rag_core/indexer.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""索引构建用例：发现文件、增量解析、向量化并保存。"""

# 教学注释｜原第 3 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 5 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import hashlib
# 教学注释｜原第 6 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import logging
# 教学注释｜原第 7 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from datetime import UTC, datetime
# 教学注释｜原第 8 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from pathlib import Path
# 教学注释｜原第 9 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from typing import Any

# 教学注释｜原第 11 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import numpy as np

# 教学注释｜原第 13 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .chunking import split_long_text
# 教学注释｜原第 14 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .embedding import Embedder, SentenceTransformerEmbedder
# 教学注释｜原第 15 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .loaders import LEGACY_EXTENSIONS, SUPPORTED_EXTENSIONS, load_document
# 教学注释｜原第 16 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .models import BuildSummary, Chunk
# 教学注释｜原第 17 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .settings import Settings
# 教学注释｜原第 18 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .storage import save_index, save_report, try_load_index

# 教学注释｜原第 20 行：给变量 logger 赋值：当前模块使用的标准日志记录器。
logger = logging.getLogger(__name__)


# 教学注释｜原第 23 行：定义函数 path_key；缩进代码构成函数体，只有调用时才执行。
def path_key(path: Path | str) -> str:
    # 教学注释｜原第 24 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """生成不受 Windows 路径大小写影响的绝对路径键。"""
    # 教学注释｜原第 25 行：结束当前函数，并把右侧结果返回给调用者。
    return str(Path(path).resolve()).casefold()


# 教学注释｜原第 28 行：定义函数 file_sha256；缩进代码构成函数体，只有调用时才执行。
def file_sha256(path: Path) -> str:
    # 教学注释｜原第 29 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """分块计算文件摘要，避免大文件一次性进入内存。"""
    # 教学注释｜原第 30 行：计算右侧表达式，并把结果保存到变量或字段 digest。
    digest = hashlib.sha256()
    # 教学注释｜原第 31 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
    with path.open("rb") as file:
        # 教学注释｜原第 32 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
        for block in iter(lambda: file.read(1024 * 1024), b""):
            # 教学注释｜原第 33 行：这是 rag_core/indexer.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            digest.update(block)
    # 教学注释｜原第 34 行：结束当前函数，并把右侧结果返回给调用者。
    return digest.hexdigest()


# 教学注释｜原第 37 行：定义函数 discover_files；缩进代码构成函数体，只有调用时才执行。
def discover_files(settings: Settings) -> tuple[list[Path], list[str]]:
    # 教学注释｜原第 38 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """扫描所有资料目录，返回支持的文件及可恢复问题列表。"""
    # 教学注释｜原第 39 行：计算右侧表达式，并把结果保存到变量或字段 files: dict[str, Path]。
    files: dict[str, Path] = {}
    # 教学注释｜原第 40 行：给变量 warnings 赋值：用于收集不阻断流程的提醒信息。
    warnings: list[str] = []
    # 教学注释｜原第 41 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for root in settings.source_dirs:
        # 教学注释｜原第 42 行：条件判断；表达式为真时执行下面缩进代码块。
        if not root.exists():
            # 教学注释｜原第 43 行：调用 list.append，把一个新元素追加到列表末尾。
            warnings.append(f"资料目录不存在，已跳过：{root}")
            # 教学注释｜原第 44 行：跳过本轮循环的剩余语句，直接处理下一个元素。
            continue
        # 教学注释｜原第 45 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
        for path in root.rglob("*"):
            # 教学注释｜原第 46 行：条件判断；表达式为真时执行下面缩进代码块。
            if not path.is_file() or path.name.startswith("~$"):
                # 教学注释｜原第 47 行：跳过本轮循环的剩余语句，直接处理下一个元素。
                continue
            # 教学注释｜原第 48 行：计算右侧表达式，并把结果保存到变量或字段 suffix。
            suffix = path.suffix.lower()
            # 教学注释｜原第 49 行：条件判断；表达式为真时执行下面缩进代码块。
            if suffix in SUPPORTED_EXTENSIONS:
                # 教学注释｜原第 50 行：计算右侧表达式，并把结果保存到变量或字段 files[path_key(path)]。
                files[path_key(path)] = path.resolve()
            # 教学注释｜原第 51 行：前面的条件不成立时继续判断这一条件。
            elif suffix in LEGACY_EXTENSIONS:
                # 教学注释｜原第 52 行：调用 list.append，把一个新元素追加到列表末尾。
                warnings.append(
                    # 教学注释｜原第 53 行：这是 f-string，会把花括号中的变量值插入最终字符串。
                    f"旧格式需要先另存为新格式：{path}（.doc→.docx、.ppt→.pptx、.xls→.xlsx）"
                # 教学注释｜原第 54 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
                )
    # 教学注释｜原第 55 行：计算右侧表达式，并把结果保存到变量或字段 ordered。
    ordered = sorted(files.values(), key=lambda item: str(item).casefold())
    # 教学注释｜原第 56 行：结束当前函数，并把右侧结果返回给调用者。
    return ordered, warnings


# 教学注释｜原第 59 行：定义函数 make_chunks；缩进代码构成函数体，只有调用时才执行。
def make_chunks(
    # 教学注释｜原第 60 行：这是 rag_core/indexer.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    path: Path,
    # 教学注释｜原第 61 行：这是 rag_core/indexer.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    source_hash: str,
    # 教学注释｜原第 62 行：这是 rag_core/indexer.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    settings: Settings,
# 教学注释｜原第 63 行：这一行开启一个新的缩进代码块，下一行必须比它多缩进。
) -> tuple[list[Chunk], list[str]]:
    # 教学注释｜原第 64 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """解析一个文件并把其中各内容单元切成可索引片段。"""
    # 教学注释｜原第 65 行：计算右侧表达式，并把结果保存到变量或字段 loaded。
    loaded = load_document(
        # 教学注释｜原第 66 行：这是 rag_core/indexer.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        path,
        # 教学注释｜原第 67 行：计算右侧表达式，并把结果保存到变量或字段 ocr_enabled。
        ocr_enabled=settings.ocr_enabled,
        # 教学注释｜原第 68 行：计算右侧表达式，并把结果保存到变量或字段 ocr_max_pdf_pages。
        ocr_max_pdf_pages=settings.ocr_max_pdf_pages,
    # 教学注释｜原第 69 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    )
    # 教学注释｜原第 70 行：给变量 chunks 赋值：用于收集知识库文本块的列表。
    chunks: list[Chunk] = []
    # 教学注释｜原第 71 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for part_number, part in enumerate(loaded.parts, start=1):
        # 教学注释｜原第 72 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
        # 将来源信息写入向量文本，使脱离界面检索时仍保留上下文。
        # 教学注释｜原第 73 行：计算右侧表达式，并把结果保存到变量或字段 prefix。
        prefix = f"文件：{path.name}\n位置：{part.locator}\n"
        # 教学注释｜原第 74 行：计算右侧表达式，并把结果保存到变量或字段 body_size。
        body_size = max(200, settings.chunk_size - len(prefix))
        # 教学注释｜原第 75 行：计算右侧表达式，并把结果保存到变量或字段 pieces。
        pieces = split_long_text(part.text, body_size, settings.chunk_overlap)
        # 教学注释｜原第 76 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
        for piece_number, piece in enumerate(pieces, start=1):
            # 教学注释｜原第 77 行：计算右侧表达式，并把结果保存到变量或字段 chunk_text。
            chunk_text = prefix + piece
            # 教学注释｜原第 78 行：计算右侧表达式，并把结果保存到变量或字段 identity。
            identity = f"{path.resolve()}|{source_hash}|{part_number}|{piece_number}|{chunk_text}"
            # 教学注释｜原第 79 行：调用 list.append，把一个新元素追加到列表末尾。
            chunks.append(
                # 教学注释｜原第 80 行：这是 rag_core/indexer.py 中当前语句的一部分；结合缩进（16 个空格）判断它所属的函数、条件或数据结构。
                Chunk(
                    # 教学注释｜原第 81 行：计算右侧表达式，并把结果保存到变量或字段 id。
                    id=hashlib.sha256(identity.encode("utf-8")).hexdigest()[:24],
                    # 教学注释｜原第 82 行：计算右侧表达式，并把结果保存到变量或字段 source。
                    source=path.name,
                    # 教学注释｜原第 83 行：计算右侧表达式，并把结果保存到变量或字段 source_path。
                    source_path=str(path.resolve()),
                    # 教学注释｜原第 84 行：给变量 source_hash 赋值：根据文件内容计算出的 SHA-256 指纹。
                    source_hash=source_hash,
                    # 教学注释｜原第 85 行：计算右侧表达式，并把结果保存到变量或字段 file_type。
                    file_type=path.suffix.lower().lstrip("."),
                    # 教学注释｜原第 86 行：给变量 locator 赋值：页码、章节、幻灯片或工作表等来源位置。
                    locator=part.locator,
                    # 教学注释｜原第 87 行：给变量 text 赋值：当前处理的文本字符串。
                    text=chunk_text,
                    # 教学注释｜原第 88 行：计算右侧表达式，并把结果保存到变量或字段 content_kind。
                    content_kind=part.content_kind,
                    # 教学注释｜原第 89 行：计算右侧表达式，并把结果保存到变量或字段 media_path。
                    media_path=part.media_path,
                    # 教学注释｜原第 90 行：计算右侧表达式，并把结果保存到变量或字段 media_page。
                    media_page=part.media_page,
                # 教学注释｜原第 91 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
                )
            # 教学注释｜原第 92 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
    # 教学注释｜原第 93 行：结束当前函数，并把右侧结果返回给调用者。
    return chunks, list(loaded.warnings)


# 教学注释｜原第 96 行：定义函数 _reusable_sources；缩进代码构成函数体，只有调用时才执行。
def _reusable_sources(
    # 教学注释｜原第 97 行：这是 rag_core/indexer.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    settings: Settings,
    # 教学注释｜原第 98 行：这是 rag_core/indexer.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    old_index: tuple[dict[str, Any], np.ndarray] | None,
# 教学注释｜原第 99 行：这一行开启一个新的缩进代码块，下一行必须比它多缩进。
) -> dict[str, tuple[str, list[Chunk], np.ndarray]]:
    # 教学注释｜原第 100 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """从参数兼容的旧索引中整理出可按文件复用的片段和向量。"""
    # 教学注释｜原第 101 行：条件判断；表达式为真时执行下面缩进代码块。
    if old_index is None:
        # 教学注释｜原第 102 行：结束当前函数，并把右侧结果返回给调用者。
        return {}
    # 教学注释｜原第 103 行：计算右侧表达式，并把结果保存到变量或字段 payload, embeddings。
    payload, embeddings = old_index
    # 教学注释｜原第 104 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
    # 任何影响片段或向量含义的参数变化都会使旧索引失效。
    # 教学注释｜原第 105 行：计算右侧表达式，并把结果保存到变量或字段 compatible。
    compatible = (
        # 教学注释｜原第 106 行：计算右侧表达式，并把结果保存到变量或字段 payload.get("index_version")。
        payload.get("index_version") == settings.index_version
        # 教学注释｜原第 107 行：计算右侧表达式，并把结果保存到变量或字段 and payload.get("embedding_model")。
        and payload.get("embedding_model") == settings.embedding_model
        # 教学注释｜原第 108 行：计算右侧表达式，并把结果保存到变量或字段 and payload.get("chunk_size")。
        and payload.get("chunk_size") == settings.chunk_size
        # 教学注释｜原第 109 行：计算右侧表达式，并把结果保存到变量或字段 and payload.get("chunk_overlap")。
        and payload.get("chunk_overlap") == settings.chunk_overlap
    # 教学注释｜原第 110 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    )
    # 教学注释｜原第 111 行：条件判断；表达式为真时执行下面缩进代码块。
    if not compatible:
        # 教学注释｜原第 112 行：结束当前函数，并把右侧结果返回给调用者。
        return {}

    # 教学注释｜原第 114 行：计算右侧表达式，并把结果保存到变量或字段 source_hashes。
    source_hashes = {
        # 教学注释｜原第 115 行：这是 rag_core/indexer.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        path_key(item["path"]): str(item["sha256"]) for item in payload.get("sources", [])
    # 教学注释｜原第 116 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    }
    # 教学注释｜原第 117 行：计算右侧表达式，并把结果保存到变量或字段 chunk_objects。
    chunk_objects = [Chunk.from_dict(item) for item in payload.get("chunks", [])]
    # 教学注释｜原第 118 行：计算右侧表达式，并把结果保存到变量或字段 indices: dict[str, list[int]]。
    indices: dict[str, list[int]] = {}
    # 教学注释｜原第 119 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for index, chunk in enumerate(chunk_objects):
        # 教学注释｜原第 120 行：调用 list.append，把一个新元素追加到列表末尾。
        indices.setdefault(path_key(chunk.source_path), []).append(index)

    # 教学注释｜原第 122 行：计算右侧表达式，并把结果保存到变量或字段 reusable: dict[str, tuple[str, list[Chunk], np.ndarray]]。
    reusable: dict[str, tuple[str, list[Chunk], np.ndarray]] = {}
    # 教学注释｜原第 123 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for key, item_indices in indices.items():
        # 教学注释｜原第 124 行：计算右侧表达式，并把结果保存到变量或字段 reusable[key]。
        reusable[key] = (
            # 教学注释｜原第 125 行：这是 rag_core/indexer.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            source_hashes.get(key, ""),
            # 教学注释｜原第 126 行：这是 rag_core/indexer.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            [chunk_objects[index] for index in item_indices],
            # 教学注释｜原第 127 行：这是 rag_core/indexer.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            embeddings[item_indices],
        # 教学注释｜原第 128 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
    # 教学注释｜原第 129 行：结束当前函数，并把右侧结果返回给调用者。
    return reusable


# 教学注释｜原第 132 行：定义函数 build_index；缩进代码构成函数体，只有调用时才执行。
def build_index(settings: Settings, embedder: Embedder | None = None) -> BuildSummary:
    # 教学注释｜原第 133 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """增量构建知识库索引，仅重新解析和编码发生变化的文件。"""
    # 教学注释｜原第 134 行：这是 rag_core/indexer.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    settings.ensure_directories()
    # 教学注释｜原第 135 行：计算右侧表达式，并把结果保存到变量或字段 files, discovery_warnings。
    files, discovery_warnings = discover_files(settings)
    # 教学注释｜原第 136 行：条件判断；表达式为真时执行下面缩进代码块。
    if not files:
        # 教学注释｜原第 137 行：计算右侧表达式，并把结果保存到变量或字段 roots。
        roots = "、".join(map(str, settings.source_dirs))
        # 教学注释｜原第 138 行：主动抛出异常，阻止无效状态继续向后运行。
        raise FileNotFoundError(f"没有发现可读取的资料文件。已扫描：{roots}")

    # 教学注释｜原第 140 行：计算右侧表达式，并把结果保存到变量或字段 reusable。
    reusable = _reusable_sources(settings, try_load_index(settings))
    # 教学注释｜原第 141 行：计算右侧表达式，并把结果保存到变量或字段 max_bytes。
    max_bytes = settings.max_file_mb * 1024 * 1024
    # 教学注释｜原第 142 行：计算右侧表达式，并把结果保存到变量或字段 entries: list[dict[str, Any]]。
    entries: list[dict[str, Any]] = []
    # 教学注释｜原第 143 行：计算右侧表达式，并把结果保存到变量或字段 report_files: list[dict[str, Any]]。
    report_files: list[dict[str, Any]] = []
    # 教学注释｜原第 144 行：给变量 warnings 赋值：用于收集不阻断流程的提醒信息。
    warnings = list(discovery_warnings)
    # 教学注释｜原第 145 行：计算右侧表达式，并把结果保存到变量或字段 changed_texts: list[str]。
    changed_texts: list[str] = []
    # 教学注释｜原第 146 行：计算右侧表达式，并把结果保存到变量或字段 rebuilt_count。
    rebuilt_count = 0
    # 教学注释｜原第 147 行：计算右侧表达式，并把结果保存到变量或字段 reused_count。
    reused_count = 0

    # 教学注释｜原第 149 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
    # 先逐文件决定复用或重建；变更文本稍后统一批量编码。
    # 教学注释｜原第 150 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for path in files:
        # 教学注释｜原第 151 行：条件判断；表达式为真时执行下面缩进代码块。
        if path.stat().st_size > max_bytes:
            # 教学注释｜原第 152 行：计算右侧表达式，并把结果保存到变量或字段 warning。
            warning = f"文件超过 {settings.max_file_mb} MB，已跳过：{path}"
            # 教学注释｜原第 153 行：调用 list.append，把一个新元素追加到列表末尾。
            warnings.append(warning)
            # 教学注释｜原第 154 行：调用 list.append，把一个新元素追加到列表末尾。
            report_files.append({"path": str(path), "status": "skipped", "reason": warning})
            # 教学注释｜原第 155 行：跳过本轮循环的剩余语句，直接处理下一个元素。
            continue

        # 教学注释｜原第 157 行：给变量 source_hash 赋值：根据文件内容计算出的 SHA-256 指纹。
        source_hash = file_sha256(path)
        # 教学注释｜原第 158 行：计算右侧表达式，并把结果保存到变量或字段 cached。
        cached = reusable.get(path_key(path))
        # 教学注释｜原第 159 行：条件判断；表达式为真时执行下面缩进代码块。
        if cached and cached[0] == source_hash:
            # 教学注释｜原第 160 行：计算右侧表达式，并把结果保存到变量或字段 chunks, vectors。
            chunks, vectors = cached[1], cached[2]
            # 教学注释｜原第 161 行：调用 list.append，把一个新元素追加到列表末尾。
            entries.append(
                # 教学注释｜原第 162 行：这是 rag_core/indexer.py 中当前语句的一部分；结合缩进（16 个空格）判断它所属的函数、条件或数据结构。
                {"path": path, "hash": source_hash, "chunks": chunks, "vectors": vectors}
            # 教学注释｜原第 163 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
            # 教学注释｜原第 164 行：计算右侧表达式，并把结果保存到变量或字段 reused_count +。
            reused_count += 1
            # 教学注释｜原第 165 行：调用 list.append，把一个新元素追加到列表末尾。
            report_files.append({"path": str(path), "status": "reused", "chunks": len(chunks)})
            # 教学注释｜原第 166 行：通过标准 logging 记录运行信息，由命令入口决定最终显示格式和级别。
            logger.info("复用 %s：%s 个片段", path.name, len(chunks))
            # 教学注释｜原第 167 行：跳过本轮循环的剩余语句，直接处理下一个元素。
            continue

        # 教学注释｜原第 169 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
        try:
            # 教学注释｜原第 170 行：计算右侧表达式，并把结果保存到变量或字段 chunks, file_warnings。
            chunks, file_warnings = make_chunks(path, source_hash, settings)
        # 教学注释｜原第 171 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
        except Exception as error:
            # 教学注释｜原第 172 行：计算右侧表达式，并把结果保存到变量或字段 warning。
            warning = f"读取失败：{path}：{type(error).__name__}: {error}"
            # 教学注释｜原第 173 行：调用 list.append，把一个新元素追加到列表末尾。
            warnings.append(warning)
            # 教学注释｜原第 174 行：调用 list.append，把一个新元素追加到列表末尾。
            report_files.append({"path": str(path), "status": "failed", "reason": warning})
            # 教学注释｜原第 175 行：通过标准 logging 记录运行信息，由命令入口决定最终显示格式和级别。
            logger.error("%s", warning)
            # 教学注释｜原第 176 行：跳过本轮循环的剩余语句，直接处理下一个元素。
            continue

        # 教学注释｜原第 178 行：条件判断；表达式为真时执行下面缩进代码块。
        if not chunks:
            # 教学注释｜原第 179 行：计算右侧表达式，并把结果保存到变量或字段 warning。
            warning = f"未提取到文字，已跳过：{path}"
            # 教学注释｜原第 180 行：调用 list.append，把一个新元素追加到列表末尾。
            warnings.append(warning)
            # 教学注释｜原第 181 行：调用 list.append，把一个新元素追加到列表末尾。
            report_files.append({"path": str(path), "status": "empty", "reason": warning})
            # 教学注释｜原第 182 行：跳过本轮循环的剩余语句，直接处理下一个元素。
            continue

        # 教学注释｜原第 184 行：计算右侧表达式，并把结果保存到变量或字段 start。
        start = len(changed_texts)
        # 教学注释｜原第 185 行：调用 list.extend，把一组元素逐个追加到现有列表。
        changed_texts.extend(chunk.text for chunk in chunks)
        # 教学注释｜原第 186 行：调用 list.append，把一个新元素追加到列表末尾。
        entries.append(
            # 教学注释｜原第 187 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            {
                # 教学注释｜原第 188 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
                "path": path,
                # 教学注释｜原第 189 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
                "hash": source_hash,
                # 教学注释｜原第 190 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
                "chunks": chunks,
                # 教学注释｜原第 191 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
                "vectors": None,
                # 教学注释｜原第 192 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
                "vector_slice": (start, len(changed_texts)),
            # 教学注释｜原第 193 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            }
        # 教学注释｜原第 194 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
        # 教学注释｜原第 195 行：计算右侧表达式，并把结果保存到变量或字段 rebuilt_count +。
        rebuilt_count += 1
        # 教学注释｜原第 196 行：调用 list.extend，把一组元素逐个追加到现有列表。
        warnings.extend(f"{path.name}：{warning}" for warning in file_warnings)
        # 教学注释｜原第 197 行：调用 list.append，把一个新元素追加到列表末尾。
        report_files.append(
            # 教学注释｜原第 198 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            {
                # 教学注释｜原第 199 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
                "path": str(path),
                # 教学注释｜原第 200 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
                "status": "rebuilt",
                # 教学注释｜原第 201 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
                "chunks": len(chunks),
                # 教学注释｜原第 202 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
                "warnings": file_warnings,
            # 教学注释｜原第 203 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            }
        # 教学注释｜原第 204 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
        # 教学注释｜原第 205 行：通过标准 logging 记录运行信息，由命令入口决定最终显示格式和级别。
        logger.info("重建 %s：%s 个片段", path.name, len(chunks))

    # 教学注释｜原第 207 行：条件判断；表达式为真时执行下面缩进代码块。
    if not entries:
        # 教学注释｜原第 208 行：主动抛出异常，阻止无效状态继续向后运行。
        raise RuntimeError("所有文件都读取失败或为空，请查看日志。")

    # 教学注释｜原第 210 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
    # 合并编码能够充分利用向量模型的批处理能力。
    # 教学注释｜原第 211 行：条件判断；表达式为真时执行下面缩进代码块。
    if changed_texts:
        # 教学注释｜原第 212 行：计算右侧表达式，并把结果保存到变量或字段 active_embedder。
        active_embedder = embedder or SentenceTransformerEmbedder(settings.embedding_model)
        # 教学注释｜原第 213 行：计算右侧表达式，并把结果保存到变量或字段 changed_vectors。
        changed_vectors = active_embedder.encode(changed_texts)
        # 教学注释｜原第 214 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
        for entry in entries:
            # 教学注释｜原第 215 行：条件判断；表达式为真时执行下面缩进代码块。
            if entry["vectors"] is None:
                # 教学注释｜原第 216 行：计算右侧表达式，并把结果保存到变量或字段 start, end。
                start, end = entry["vector_slice"]
                # 教学注释｜原第 217 行：计算右侧表达式，并把结果保存到变量或字段 entry["vectors"]。
                entry["vectors"] = changed_vectors[start:end]

    # 教学注释｜原第 219 行：计算右侧表达式，并把结果保存到变量或字段 all_chunks: list[Chunk]。
    all_chunks: list[Chunk] = []
    # 教学注释｜原第 220 行：计算右侧表达式，并把结果保存到变量或字段 vector_groups: list[np.ndarray]。
    vector_groups: list[np.ndarray] = []
    # 教学注释｜原第 221 行：计算右侧表达式，并把结果保存到变量或字段 sources: list[dict[str, Any]]。
    sources: list[dict[str, Any]] = []
    # 教学注释｜原第 222 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for entry in entries:
        # 教学注释｜原第 223 行：调用 list.extend，把一组元素逐个追加到现有列表。
        all_chunks.extend(entry["chunks"])
        # 教学注释｜原第 224 行：调用 list.append，把一个新元素追加到列表末尾。
        vector_groups.append(entry["vectors"])
        # 教学注释｜原第 225 行：调用 list.append，把一个新元素追加到列表末尾。
        sources.append(
            # 教学注释｜原第 226 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            {
                # 教学注释｜原第 227 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
                "path": str(entry["path"].resolve()),
                # 教学注释｜原第 228 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
                "size": entry["path"].stat().st_size,
                # 教学注释｜原第 229 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
                "sha256": entry["hash"],
                # 教学注释｜原第 230 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
                "chunk_count": len(entry["chunks"]),
            # 教学注释｜原第 231 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            }
        # 教学注释｜原第 232 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )

    # 教学注释｜原第 234 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
    # 片段和向量按同一 entries 顺序展开，二者下标必须始终一一对应。
    # 教学注释｜原第 235 行：给变量 embeddings 赋值：知识库中所有文本块的向量矩阵。
    embeddings = np.concatenate(vector_groups, axis=0).astype(np.float32)
    # 教学注释｜原第 236 行：计算右侧表达式，并把结果保存到变量或字段 created_at。
    created_at = datetime.now(UTC).isoformat()
    # 教学注释｜原第 237 行：给变量 payload 赋值：准备保存或刚读取出的 JSON 主体数据。
    payload = {
        # 教学注释｜原第 238 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
        "index_version": settings.index_version,
        # 教学注释｜原第 239 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
        "created_at": created_at,
        # 教学注释｜原第 240 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
        "embedding_model": settings.embedding_model,
        # 教学注释｜原第 241 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
        "chunk_size": settings.chunk_size,
        # 教学注释｜原第 242 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
        "chunk_overlap": settings.chunk_overlap,
        # 教学注释｜原第 243 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
        "sources": sources,
        # 教学注释｜原第 244 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
        "chunks": [chunk.to_dict() for chunk in all_chunks],
    # 教学注释｜原第 245 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    }
    # 教学注释｜原第 246 行：计算右侧表达式，并把结果保存到变量或字段 report。
    report = {
        # 教学注释｜原第 247 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
        "created_at": created_at,
        # 教学注释｜原第 248 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
        "file_count": len(sources),
        # 教学注释｜原第 249 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
        "chunk_count": len(all_chunks),
        # 教学注释｜原第 250 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
        "files": report_files,
        # 教学注释｜原第 251 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
        "warnings": warnings,
    # 教学注释｜原第 252 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    }
    # 教学注释｜原第 253 行：这是 rag_core/indexer.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    save_index(settings, payload, embeddings)
    # 教学注释｜原第 254 行：这是 rag_core/indexer.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    save_report(settings, report)
    # 教学注释｜原第 255 行：结束当前函数，并把右侧结果返回给调用者。
    return BuildSummary(
        # 教学注释｜原第 256 行：计算右侧表达式，并把结果保存到变量或字段 file_count。
        file_count=len(sources),
        # 教学注释｜原第 257 行：计算右侧表达式，并把结果保存到变量或字段 chunk_count。
        chunk_count=len(all_chunks),
        # 教学注释｜原第 258 行：计算右侧表达式，并把结果保存到变量或字段 rebuilt_files。
        rebuilt_files=rebuilt_count,
        # 教学注释｜原第 259 行：计算右侧表达式，并把结果保存到变量或字段 reused_files。
        reused_files=reused_count,
        # 教学注释｜原第 260 行：计算右侧表达式，并把结果保存到变量或字段 warning_count。
        warning_count=len(warnings),
    # 教学注释｜原第 261 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    )
