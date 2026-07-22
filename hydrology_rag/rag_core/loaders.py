"""文档解析层：把不同文件格式统一转换为 DocumentPart。"""

from __future__ import annotations

import csv
import re
from collections.abc import Callable, Iterable
from pathlib import Path

from .errors import DocumentLoadError
from .models import DocumentPart, LoadResult
from .ocr import ocr_image

IMAGE_EXTENSIONS = frozenset({".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"})

SUPPORTED_EXTENSIONS = frozenset(
    {
        ".md",
        ".markdown",
        ".txt",
        ".pdf",
        ".docx",
        ".pptx",
        ".xlsx",
        ".xlsm",
        ".csv",
        ".tsv",
        ".html",
        ".htm",
        *IMAGE_EXTENSIONS,
    }
)
LEGACY_EXTENSIONS = frozenset({".doc", ".ppt", ".xls"})
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")


def read_text(path: Path) -> str:
    """按常见中英文编码顺序读取文本文件。"""
    for encoding in ("utf-8-sig", "utf-8", "gb18030", "gbk"):
        try:
            return path.read_text(encoding=encoding)
        except UnicodeDecodeError:
            continue
    raise DocumentLoadError(f"无法识别文本编码：{path}")


def _markdown_parts(text: str) -> tuple[DocumentPart, ...]:
    """按 Markdown 标题层级把正文拆成带章节路径的内容单元。"""
    heading_stack: list[str] = []
    body_lines: list[str] = []
    parts: list[DocumentPart] = []

    def flush() -> None:
        """把当前标题下累积的正文输出为一个内容单元。"""
        body = "\n".join(body_lines).strip()
        if body:
            title = " > ".join(heading_stack) if heading_stack else "文档开头"
            parts.append(DocumentPart(locator=f"章节：{title}", text=body))
        body_lines.clear()

    for line in text.splitlines():
        match = HEADING_RE.match(line)
        if not match:
            body_lines.append(line.rstrip())
            continue
        flush()
        level = len(match.group(1))
        heading_stack[level - 1 :] = [match.group(2).strip()]
    flush()
    return tuple(parts)


def _load_text(path: Path) -> LoadResult:
    """把普通文本文件作为一个全文内容单元加载。"""
    text = read_text(path).strip()
    parts = (DocumentPart(locator="全文", text=text),) if text else ()
    return LoadResult(parts=parts)


def _load_markdown(path: Path) -> LoadResult:
    """加载 Markdown 并保留标题层级定位。"""
    return LoadResult(parts=_markdown_parts(read_text(path)))


def _load_pdf(path: Path, ocr_enabled: bool = True, ocr_max_pages: int = 200) -> LoadResult:
    """逐页读取 PDF 文字层，并按需对无文字页面执行 OCR。"""
    try:
        import pymupdf
    except ImportError as error:
        raise DocumentLoadError("缺少 PyMuPDF，请运行 pip install -e .") from error

    try:
        document = pymupdf.open(path)
        if document.needs_pass:
            raise DocumentLoadError(f"PDF 已加密，无法读取：{path}")
    except Exception as error:
        if isinstance(error, DocumentLoadError):
            raise
        raise DocumentLoadError(f"PDF 无法打开或已加密：{path}") from error

    parts: list[DocumentPart] = []
    empty_pages: list[int] = []
    ocr_pages = 0
    ocr_attempts = 0
    ocr_failures: list[str] = []
    # 每页独立形成内容单元，便于检索结果准确回到原 PDF 页码。
    for page_number, page in enumerate(document, start=1):
        text = page.get_text("text", sort=True).strip()
        if text:
            parts.append(
                DocumentPart(
                    locator=f"第 {page_number} 页",
                    text=text,
                    content_kind="pdf_page",
                    media_path=str(path.resolve()),
                    media_page=page_number,
                )
            )
            continue

        # 没有文字层通常意味着扫描件；在配置上限内转为图片识别。
        empty_pages.append(page_number)
        if not ocr_enabled or ocr_attempts >= ocr_max_pages:
            continue
        ocr_attempts += 1
        try:
            pixmap = page.get_pixmap(dpi=160, alpha=False)
            result = ocr_image(pixmap.tobytes("png"))
        except Exception as error:
            ocr_failures.append(f"第 {page_number} 页：{error}")
            continue
        if result.text:
            parts.append(
                DocumentPart(
                    locator=f"第 {page_number} 页（OCR）",
                    text="图片 OCR 文字：\n" + result.text,
                    content_kind="ocr_pdf_page",
                    media_path=str(path.resolve()),
                    media_page=page_number,
                )
            )
            ocr_pages += 1

    document.close()

    warnings: list[str] = []
    if empty_pages:
        preview = "、".join(map(str, empty_pages[:10]))
        suffix = "……" if len(empty_pages) > 10 else ""
        if ocr_enabled:
            warnings.append(
                f"有 {len(empty_pages)} 页没有文字层，已对其中 {ocr_pages} 页完成 OCR"
                f"（页码：{preview}{suffix}）。"
            )
        else:
            warnings.append(
                f"有 {len(empty_pages)} 页未提取到文字（页码：{preview}{suffix}），OCR 已关闭。"
            )
    if len(empty_pages) > ocr_max_pages:
        warnings.append(
            f"扫描 PDF 超过 OCR_MAX_PDF_PAGES={ocr_max_pages} 的限制，其余空白页未做 OCR。"
        )
    if ocr_failures:
        warnings.append("部分页面 OCR 失败：" + "；".join(ocr_failures[:5]))
    return LoadResult(parts=tuple(parts), warnings=tuple(warnings))


def _load_image(path: Path, ocr_enabled: bool = True) -> LoadResult:
    """加载图片并把 OCR 结果与原图路径一起写入内容单元。"""
    if not ocr_enabled:
        return LoadResult(
            parts=(
                DocumentPart(
                    locator="原图",
                    text=f"图片文件：{path.name}。OCR 已关闭，当前仅保留原图供查看。",
                    content_kind="image",
                    media_path=str(path.resolve()),
                ),
            ),
            warnings=("OCR 已关闭，图片仅按文件名建立索引。",),
        )

    result = ocr_image(path)
    if result.text:
        text = (
            f"图片文件：{path.name}\n"
            f"图片 OCR 文字（平均置信度 {result.average_score:.2f}）：\n{result.text}"
        )
        warnings: tuple[str, ...] = ()
    else:
        text = f"图片文件：{path.name}。OCR 未识别到可靠文字，请结合原图人工核对。"
        warnings = ("OCR 未识别到可靠文字；纯图形含义需要视觉模型或人工说明。",)
    return LoadResult(
        parts=(
            DocumentPart(
                locator="原图（OCR）",
                text=text,
                content_kind="image_ocr",
                media_path=str(path.resolve()),
            ),
        ),
        warnings=warnings,
    )


def _docx_table_text(table: object) -> str:
    """把 Word 表格转换为保留行列关系的纯文本。"""
    rows: list[str] = []
    for row in table.rows:
        values = [cell.text.strip().replace("\n", " ") for cell in row.cells]
        if any(values):
            rows.append(" | ".join(values))
    return "\n".join(rows)


def _iter_docx_blocks(document: object) -> Iterable[object]:
    """按文档原始顺序迭代 Word 段落与表格。"""
    from docx.oxml.table import CT_Tbl
    from docx.oxml.text.paragraph import CT_P
    from docx.table import Table
    from docx.text.paragraph import Paragraph

    for child in document.element.body.iterchildren():
        if isinstance(child, CT_P):
            yield Paragraph(child, document)
        elif isinstance(child, CT_Tbl):
            yield Table(child, document)


def _load_docx(path: Path) -> LoadResult:
    """按标题分段加载 Word，同时把表格插回原始位置。"""
    try:
        from docx import Document
        from docx.table import Table
    except ImportError as error:
        raise DocumentLoadError("缺少 python-docx，请运行 pip install -e .") from error

    try:
        document = Document(str(path))
    except Exception as error:
        raise DocumentLoadError(f"Word 文档无法打开：{path}") from error

    current_heading = "文档开头"
    body: list[str] = []
    parts: list[DocumentPart] = []

    def flush() -> None:
        """输出当前 Word 标题下累积的段落和表格。"""
        text = "\n\n".join(item for item in body if item.strip()).strip()
        if text:
            parts.append(DocumentPart(locator=f"章节：{current_heading}", text=text))
        body.clear()

    for block in _iter_docx_blocks(document):
        if isinstance(block, Table):
            table_text = _docx_table_text(block)
            if table_text:
                body.append("表格：\n" + table_text)
            continue

        text = block.text.strip()
        if not text:
            continue
        style_name = (block.style.name or "").lower() if block.style else ""
        if style_name.startswith("heading") or style_name.startswith("标题"):
            flush()
            current_heading = text
        else:
            body.append(text)
    flush()
    return LoadResult(parts=tuple(parts))


def _load_pptx(path: Path) -> LoadResult:
    """逐张幻灯片提取标题、文本框和表格内容。"""
    try:
        from pptx import Presentation
    except ImportError as error:
        raise DocumentLoadError("缺少 python-pptx，请运行 pip install -e .") from error

    try:
        presentation = Presentation(str(path))
    except Exception as error:
        raise DocumentLoadError(f"PowerPoint 无法打开：{path}") from error

    parts: list[DocumentPart] = []
    for slide_number, slide in enumerate(presentation.slides, start=1):
        lines: list[str] = []
        title = slide.shapes.title.text.strip() if slide.shapes.title is not None else ""
        for shape in slide.shapes:
            if getattr(shape, "has_text_frame", False):
                text = shape.text.strip()
                if text and text != title:
                    lines.append(text)
            if getattr(shape, "has_table", False):
                for row in shape.table.rows:
                    values = [cell.text.strip().replace("\n", " ") for cell in row.cells]
                    if any(values):
                        lines.append(" | ".join(values))

        text = "\n\n".join(lines).strip()
        if title:
            text = f"标题：{title}\n\n{text}".strip()
        if text:
            locator = f"第 {slide_number} 张幻灯片"
            if title:
                locator += f"：{title}"
            parts.append(DocumentPart(locator=locator, text=text))
    return LoadResult(parts=tuple(parts))


def _cell_text(value: object) -> str:
    """把单元格值规范成不含换行的可索引文本。"""
    return "" if value is None else str(value).replace("\n", " ").strip()


def _load_xlsx(path: Path) -> LoadResult:
    """以只读模式加载 Excel，并按行数或字符数分批生成内容单元。"""
    try:
        from openpyxl import load_workbook
    except ImportError as error:
        raise DocumentLoadError("缺少 openpyxl，请运行 pip install -e .") from error

    try:
        workbook = load_workbook(str(path), read_only=True, data_only=True, keep_vba=False)
    except Exception as error:
        raise DocumentLoadError(f"Excel 工作簿无法打开：{path}") from error

    parts: list[DocumentPart] = []
    for sheet in workbook.worksheets:
        buffer: list[str] = []
        start_row = 0
        last_row = 0

        for row_number, row in enumerate(sheet.iter_rows(values_only=True), start=1):
            values = [_cell_text(value) for value in row]
            if not any(values):
                continue
            if not start_row:
                start_row = row_number
            last_row = row_number
            buffer.append("\t".join(values))
            # 双阈值避免稀疏表格片段过碎，也避免长文本单元格撑大片段。
            if len(buffer) >= 40 or sum(map(len, buffer)) >= 4000:
                parts.append(
                    DocumentPart(
                        locator=f"工作表“{sheet.title}”第 {start_row}–{last_row} 行",
                        text="\n".join(buffer),
                    )
                )
                buffer.clear()
                start_row = 0
        if buffer:
            parts.append(
                DocumentPart(
                    locator=f"工作表“{sheet.title}”第 {start_row}–{last_row} 行",
                    text="\n".join(buffer),
                )
            )
    workbook.close()
    warnings = () if parts else ("工作簿中没有读取到非空单元格。",)
    return LoadResult(parts=tuple(parts), warnings=warnings)


def _load_delimited(path: Path) -> LoadResult:
    """自动识别分隔符并分批加载 CSV、TSV 等表格文本。"""
    text = read_text(path)
    delimiter = "\t" if path.suffix.lower() == ".tsv" else ","
    # Sniffer 失败时沿用由扩展名推断的默认分隔符。
    try:
        delimiter = csv.Sniffer().sniff(text[:4096], delimiters=",\t;|").delimiter
    except csv.Error:
        pass

    parts: list[DocumentPart] = []
    buffer: list[str] = []
    start_row = 0
    last_row = 0
    for row_number, row in enumerate(csv.reader(text.splitlines(), delimiter=delimiter), start=1):
        values = [value.strip() for value in row]
        if not any(values):
            continue
        if not start_row:
            start_row = row_number
        last_row = row_number
        buffer.append("\t".join(values))
        if len(buffer) >= 50 or sum(map(len, buffer)) >= 4000:
            parts.append(
                DocumentPart(
                    locator=f"第 {start_row}–{last_row} 行",
                    text="\n".join(buffer),
                )
            )
            buffer.clear()
            start_row = 0
    if buffer:
        parts.append(
            DocumentPart(
                locator=f"第 {start_row}–{last_row} 行",
                text="\n".join(buffer),
            )
        )
    return LoadResult(parts=tuple(parts))


def _load_html(path: Path) -> LoadResult:
    """移除脚本和样式后提取 HTML 可见正文。"""
    try:
        from bs4 import BeautifulSoup
    except ImportError as error:
        raise DocumentLoadError("缺少 beautifulsoup4，请运行 pip install -e .") from error

    soup = BeautifulSoup(read_text(path), "html.parser")
    for element in soup(["script", "style", "noscript"]):
        element.decompose()
    text = soup.get_text("\n", strip=True)
    parts = (DocumentPart(locator="网页正文", text=text),) if text else ()
    return LoadResult(parts=parts)


Loader = Callable[[Path], LoadResult]
LOADERS: dict[str, Loader] = {
    ".md": _load_markdown,
    ".markdown": _load_markdown,
    ".txt": _load_text,
    ".docx": _load_docx,
    ".pptx": _load_pptx,
    ".xlsx": _load_xlsx,
    ".xlsm": _load_xlsx,
    ".csv": _load_delimited,
    ".tsv": _load_delimited,
    ".html": _load_html,
    ".htm": _load_html,
}


def load_document(
    path: Path,
    *,
    ocr_enabled: bool = True,
    ocr_max_pdf_pages: int = 200,
) -> LoadResult:
    """根据扩展名选择格式加载器，并传递 OCR 相关配置。"""
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return _load_pdf(path, ocr_enabled=ocr_enabled, ocr_max_pages=ocr_max_pdf_pages)
    if suffix in IMAGE_EXTENSIONS:
        return _load_image(path, ocr_enabled=ocr_enabled)
    loader = LOADERS.get(suffix)
    if loader is None:
        raise DocumentLoadError(f"暂不支持的文件格式：{suffix}")
    return loader(path)
