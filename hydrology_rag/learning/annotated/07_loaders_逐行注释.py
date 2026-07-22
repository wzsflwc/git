# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：rag_core/loaders.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""文档解析层：把不同文件格式统一转换为 DocumentPart。"""

# 教学注释｜原第 3 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 5 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import csv
# 教学注释｜原第 6 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import re
# 教学注释｜原第 7 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from collections.abc import Callable, Iterable
# 教学注释｜原第 8 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from pathlib import Path

# 教学注释｜原第 10 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .errors import DocumentLoadError
# 教学注释｜原第 11 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .models import DocumentPart, LoadResult
# 教学注释｜原第 12 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .ocr import ocr_image

# 教学注释｜原第 14 行：定义模块级常量；全大写是约定，表示运行中不应随意修改。
IMAGE_EXTENSIONS = frozenset({".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"})

# 教学注释｜原第 16 行：定义模块级常量；全大写是约定，表示运行中不应随意修改。
SUPPORTED_EXTENSIONS = frozenset(
    # 教学注释｜原第 17 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    {
        # 教学注释｜原第 18 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        ".md",
        # 教学注释｜原第 19 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        ".markdown",
        # 教学注释｜原第 20 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        ".txt",
        # 教学注释｜原第 21 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        ".pdf",
        # 教学注释｜原第 22 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        ".docx",
        # 教学注释｜原第 23 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        ".pptx",
        # 教学注释｜原第 24 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        ".xlsx",
        # 教学注释｜原第 25 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        ".xlsm",
        # 教学注释｜原第 26 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        ".csv",
        # 教学注释｜原第 27 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        ".tsv",
        # 教学注释｜原第 28 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        ".html",
        # 教学注释｜原第 29 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        ".htm",
        # 教学注释｜原第 30 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        *IMAGE_EXTENSIONS,
    # 教学注释｜原第 31 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    }
# 教学注释｜原第 32 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
)
# 教学注释｜原第 33 行：定义模块级常量；全大写是约定，表示运行中不应随意修改。
LEGACY_EXTENSIONS = frozenset({".doc", ".ppt", ".xls"})
# 教学注释｜原第 34 行：定义模块级常量；全大写是约定，表示运行中不应随意修改。
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")


# 教学注释｜原第 37 行：定义函数 read_text；缩进代码构成函数体，只有调用时才执行。
def read_text(path: Path) -> str:
    # 教学注释｜原第 38 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """按常见中英文编码顺序读取文本文件。"""
    # 教学注释｜原第 39 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for encoding in ("utf-8-sig", "utf-8", "gb18030", "gbk"):
        # 教学注释｜原第 40 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
        try:
            # 教学注释｜原第 41 行：结束当前函数，并把右侧结果返回给调用者。
            return path.read_text(encoding=encoding)
        # 教学注释｜原第 42 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
        except UnicodeDecodeError:
            # 教学注释｜原第 43 行：跳过本轮循环的剩余语句，直接处理下一个元素。
            continue
    # 教学注释｜原第 44 行：主动抛出异常，阻止无效状态继续向后运行。
    raise DocumentLoadError(f"无法识别文本编码：{path}")


# 教学注释｜原第 47 行：定义函数 _markdown_parts；缩进代码构成函数体，只有调用时才执行。
def _markdown_parts(text: str) -> tuple[DocumentPart, ...]:
    # 教学注释｜原第 48 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """按 Markdown 标题层级把正文拆成带章节路径的内容单元。"""
    # 教学注释｜原第 49 行：计算右侧表达式，并把结果保存到变量或字段 heading_stack: list[str]。
    heading_stack: list[str] = []
    # 教学注释｜原第 50 行：计算右侧表达式，并把结果保存到变量或字段 body_lines: list[str]。
    body_lines: list[str] = []
    # 教学注释｜原第 51 行：给变量 parts 赋值：用于收集文档逻辑部分的列表或元组。
    parts: list[DocumentPart] = []

    # 教学注释｜原第 53 行：定义函数 flush；缩进代码构成函数体，只有调用时才执行。
    def flush() -> None:
        # 教学注释｜原第 54 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """把当前标题下累积的正文输出为一个内容单元。"""
        # 教学注释｜原第 55 行：计算右侧表达式，并把结果保存到变量或字段 body。
        body = "\n".join(body_lines).strip()
        # 教学注释｜原第 56 行：条件判断；表达式为真时执行下面缩进代码块。
        if body:
            # 教学注释｜原第 57 行：计算右侧表达式，并把结果保存到变量或字段 title。
            title = " > ".join(heading_stack) if heading_stack else "文档开头"
            # 教学注释｜原第 58 行：调用 list.append，把一个新元素追加到列表末尾。
            parts.append(DocumentPart(locator=f"章节：{title}", text=body))
        # 教学注释｜原第 59 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        body_lines.clear()

    # 教学注释｜原第 61 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for line in text.splitlines():
        # 教学注释｜原第 62 行：使用结构化模式匹配，根据值的形状选择处理分支。
        match = HEADING_RE.match(line)
        # 教学注释｜原第 63 行：条件判断；表达式为真时执行下面缩进代码块。
        if not match:
            # 教学注释｜原第 64 行：调用 list.append，把一个新元素追加到列表末尾。
            body_lines.append(line.rstrip())
            # 教学注释｜原第 65 行：跳过本轮循环的剩余语句，直接处理下一个元素。
            continue
        # 教学注释｜原第 66 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        flush()
        # 教学注释｜原第 67 行：计算右侧表达式，并把结果保存到变量或字段 level。
        level = len(match.group(1))
        # 教学注释｜原第 68 行：计算右侧表达式，并把结果保存到变量或字段 heading_stack[level - 1 :]。
        heading_stack[level - 1 :] = [match.group(2).strip()]
    # 教学注释｜原第 69 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    flush()
    # 教学注释｜原第 70 行：结束当前函数，并把右侧结果返回给调用者。
    return tuple(parts)


# 教学注释｜原第 73 行：定义函数 _load_text；缩进代码构成函数体，只有调用时才执行。
def _load_text(path: Path) -> LoadResult:
    # 教学注释｜原第 74 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """把普通文本文件作为一个全文内容单元加载。"""
    # 教学注释｜原第 75 行：给变量 text 赋值：当前处理的文本字符串。
    text = read_text(path).strip()
    # 教学注释｜原第 76 行：给变量 parts 赋值：用于收集文档逻辑部分的列表或元组。
    parts = (DocumentPart(locator="全文", text=text),) if text else ()
    # 教学注释｜原第 77 行：结束当前函数，并把右侧结果返回给调用者。
    return LoadResult(parts=parts)


# 教学注释｜原第 80 行：定义函数 _load_markdown；缩进代码构成函数体，只有调用时才执行。
def _load_markdown(path: Path) -> LoadResult:
    # 教学注释｜原第 81 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """加载 Markdown 并保留标题层级定位。"""
    # 教学注释｜原第 82 行：结束当前函数，并把右侧结果返回给调用者。
    return LoadResult(parts=_markdown_parts(read_text(path)))


# 教学注释｜原第 85 行：定义函数 _load_pdf；缩进代码构成函数体，只有调用时才执行。
def _load_pdf(path: Path, ocr_enabled: bool = True, ocr_max_pages: int = 200) -> LoadResult:
    # 教学注释｜原第 86 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """逐页读取 PDF 文字层，并按需对无文字页面执行 OCR。"""
    # 教学注释｜原第 87 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 88 行：导入一个模块，后续通过模块名访问其函数、类或常量。
        import pymupdf
    # 教学注释｜原第 89 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except ImportError as error:
        # 教学注释｜原第 90 行：主动抛出异常，阻止无效状态继续向后运行。
        raise DocumentLoadError("缺少 PyMuPDF，请运行 pip install -e .") from error

    # 教学注释｜原第 92 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 93 行：计算右侧表达式，并把结果保存到变量或字段 document。
        document = pymupdf.open(path)
        # 教学注释｜原第 94 行：条件判断；表达式为真时执行下面缩进代码块。
        if document.needs_pass:
            # 教学注释｜原第 95 行：主动抛出异常，阻止无效状态继续向后运行。
            raise DocumentLoadError(f"PDF 已加密，无法读取：{path}")
    # 教学注释｜原第 96 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except Exception as error:
        # 教学注释｜原第 97 行：条件判断；表达式为真时执行下面缩进代码块。
        if isinstance(error, DocumentLoadError):
            # 教学注释｜原第 98 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            raise
        # 教学注释｜原第 99 行：主动抛出异常，阻止无效状态继续向后运行。
        raise DocumentLoadError(f"PDF 无法打开或已加密：{path}") from error

    # 教学注释｜原第 101 行：给变量 parts 赋值：用于收集文档逻辑部分的列表或元组。
    parts: list[DocumentPart] = []
    # 教学注释｜原第 102 行：计算右侧表达式，并把结果保存到变量或字段 empty_pages: list[int]。
    empty_pages: list[int] = []
    # 教学注释｜原第 103 行：计算右侧表达式，并把结果保存到变量或字段 ocr_pages。
    ocr_pages = 0
    # 教学注释｜原第 104 行：计算右侧表达式，并把结果保存到变量或字段 ocr_attempts。
    ocr_attempts = 0
    # 教学注释｜原第 105 行：计算右侧表达式，并把结果保存到变量或字段 ocr_failures: list[str]。
    ocr_failures: list[str] = []
    # 教学注释｜原第 106 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
    # 每页独立形成内容单元，便于检索结果准确回到原 PDF 页码。
    # 教学注释｜原第 107 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for page_number, page in enumerate(document, start=1):
        # 教学注释｜原第 108 行：给变量 text 赋值：当前处理的文本字符串。
        text = page.get_text("text", sort=True).strip()
        # 教学注释｜原第 109 行：条件判断；表达式为真时执行下面缩进代码块。
        if text:
            # 教学注释｜原第 110 行：调用 list.append，把一个新元素追加到列表末尾。
            parts.append(
                # 教学注释｜原第 111 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（16 个空格）判断它所属的函数、条件或数据结构。
                DocumentPart(
                    # 教学注释｜原第 112 行：给变量 locator 赋值：页码、章节、幻灯片或工作表等来源位置。
                    locator=f"第 {page_number} 页",
                    # 教学注释｜原第 113 行：给变量 text 赋值：当前处理的文本字符串。
                    text=text,
                    # 教学注释｜原第 114 行：计算右侧表达式，并把结果保存到变量或字段 content_kind。
                    content_kind="pdf_page",
                    # 教学注释｜原第 115 行：计算右侧表达式，并把结果保存到变量或字段 media_path。
                    media_path=str(path.resolve()),
                    # 教学注释｜原第 116 行：计算右侧表达式，并把结果保存到变量或字段 media_page。
                    media_page=page_number,
                # 教学注释｜原第 117 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
                )
            # 教学注释｜原第 118 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
            # 教学注释｜原第 119 行：跳过本轮循环的剩余语句，直接处理下一个元素。
            continue

        # 教学注释｜原第 121 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
        # 没有文字层通常意味着扫描件；在配置上限内转为图片识别。
        # 教学注释｜原第 122 行：调用 list.append，把一个新元素追加到列表末尾。
        empty_pages.append(page_number)
        # 教学注释｜原第 123 行：条件判断；表达式为真时执行下面缩进代码块。
        if not ocr_enabled or ocr_attempts >= ocr_max_pages:
            # 教学注释｜原第 124 行：跳过本轮循环的剩余语句，直接处理下一个元素。
            continue
        # 教学注释｜原第 125 行：计算右侧表达式，并把结果保存到变量或字段 ocr_attempts +。
        ocr_attempts += 1
        # 教学注释｜原第 126 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
        try:
            # 教学注释｜原第 127 行：计算右侧表达式，并把结果保存到变量或字段 pixmap。
            pixmap = page.get_pixmap(dpi=160, alpha=False)
            # 教学注释｜原第 128 行：计算右侧表达式，并把结果保存到变量或字段 result。
            result = ocr_image(pixmap.tobytes("png"))
        # 教学注释｜原第 129 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
        except Exception as error:
            # 教学注释｜原第 130 行：调用 list.append，把一个新元素追加到列表末尾。
            ocr_failures.append(f"第 {page_number} 页：{error}")
            # 教学注释｜原第 131 行：跳过本轮循环的剩余语句，直接处理下一个元素。
            continue
        # 教学注释｜原第 132 行：条件判断；表达式为真时执行下面缩进代码块。
        if result.text:
            # 教学注释｜原第 133 行：调用 list.append，把一个新元素追加到列表末尾。
            parts.append(
                # 教学注释｜原第 134 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（16 个空格）判断它所属的函数、条件或数据结构。
                DocumentPart(
                    # 教学注释｜原第 135 行：给变量 locator 赋值：页码、章节、幻灯片或工作表等来源位置。
                    locator=f"第 {page_number} 页（OCR）",
                    # 教学注释｜原第 136 行：给变量 text 赋值：当前处理的文本字符串。
                    text="图片 OCR 文字：\n" + result.text,
                    # 教学注释｜原第 137 行：计算右侧表达式，并把结果保存到变量或字段 content_kind。
                    content_kind="ocr_pdf_page",
                    # 教学注释｜原第 138 行：计算右侧表达式，并把结果保存到变量或字段 media_path。
                    media_path=str(path.resolve()),
                    # 教学注释｜原第 139 行：计算右侧表达式，并把结果保存到变量或字段 media_page。
                    media_page=page_number,
                # 教学注释｜原第 140 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
                )
            # 教学注释｜原第 141 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
            # 教学注释｜原第 142 行：计算右侧表达式，并把结果保存到变量或字段 ocr_pages +。
            ocr_pages += 1

    # 教学注释｜原第 144 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    document.close()

    # 教学注释｜原第 146 行：给变量 warnings 赋值：用于收集不阻断流程的提醒信息。
    warnings: list[str] = []
    # 教学注释｜原第 147 行：条件判断；表达式为真时执行下面缩进代码块。
    if empty_pages:
        # 教学注释｜原第 148 行：计算右侧表达式，并把结果保存到变量或字段 preview。
        preview = "、".join(map(str, empty_pages[:10]))
        # 教学注释｜原第 149 行：计算右侧表达式，并把结果保存到变量或字段 suffix。
        suffix = "……" if len(empty_pages) > 10 else ""
        # 教学注释｜原第 150 行：条件判断；表达式为真时执行下面缩进代码块。
        if ocr_enabled:
            # 教学注释｜原第 151 行：调用 list.append，把一个新元素追加到列表末尾。
            warnings.append(
                # 教学注释｜原第 152 行：这是 f-string，会把花括号中的变量值插入最终字符串。
                f"有 {len(empty_pages)} 页没有文字层，已对其中 {ocr_pages} 页完成 OCR"
                # 教学注释｜原第 153 行：这是 f-string，会把花括号中的变量值插入最终字符串。
                f"（页码：{preview}{suffix}）。"
            # 教学注释｜原第 154 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
        # 教学注释｜原第 155 行：前面所有条件都不成立时执行这一分支。
        else:
            # 教学注释｜原第 156 行：调用 list.append，把一个新元素追加到列表末尾。
            warnings.append(
                # 教学注释｜原第 157 行：这是 f-string，会把花括号中的变量值插入最终字符串。
                f"有 {len(empty_pages)} 页未提取到文字（页码：{preview}{suffix}），OCR 已关闭。"
            # 教学注释｜原第 158 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
    # 教学注释｜原第 159 行：条件判断；表达式为真时执行下面缩进代码块。
    if len(empty_pages) > ocr_max_pages:
        # 教学注释｜原第 160 行：调用 list.append，把一个新元素追加到列表末尾。
        warnings.append(
            # 教学注释｜原第 161 行：计算右侧表达式，并把结果保存到变量或字段 f"扫描 PDF 超过 OCR_MAX_PDF_PAGES。
            f"扫描 PDF 超过 OCR_MAX_PDF_PAGES={ocr_max_pages} 的限制，其余空白页未做 OCR。"
        # 教学注释｜原第 162 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
    # 教学注释｜原第 163 行：条件判断；表达式为真时执行下面缩进代码块。
    if ocr_failures:
        # 教学注释｜原第 164 行：调用 list.append，把一个新元素追加到列表末尾。
        warnings.append("部分页面 OCR 失败：" + "；".join(ocr_failures[:5]))
    # 教学注释｜原第 165 行：结束当前函数，并把右侧结果返回给调用者。
    return LoadResult(parts=tuple(parts), warnings=tuple(warnings))


# 教学注释｜原第 168 行：定义函数 _load_image；缩进代码构成函数体，只有调用时才执行。
def _load_image(path: Path, ocr_enabled: bool = True) -> LoadResult:
    # 教学注释｜原第 169 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """加载图片并把 OCR 结果与原图路径一起写入内容单元。"""
    # 教学注释｜原第 170 行：条件判断；表达式为真时执行下面缩进代码块。
    if not ocr_enabled:
        # 教学注释｜原第 171 行：结束当前函数，并把右侧结果返回给调用者。
        return LoadResult(
            # 教学注释｜原第 172 行：给变量 parts 赋值：用于收集文档逻辑部分的列表或元组。
            parts=(
                # 教学注释｜原第 173 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（16 个空格）判断它所属的函数、条件或数据结构。
                DocumentPart(
                    # 教学注释｜原第 174 行：给变量 locator 赋值：页码、章节、幻灯片或工作表等来源位置。
                    locator="原图",
                    # 教学注释｜原第 175 行：给变量 text 赋值：当前处理的文本字符串。
                    text=f"图片文件：{path.name}。OCR 已关闭，当前仅保留原图供查看。",
                    # 教学注释｜原第 176 行：计算右侧表达式，并把结果保存到变量或字段 content_kind。
                    content_kind="image",
                    # 教学注释｜原第 177 行：计算右侧表达式，并把结果保存到变量或字段 media_path。
                    media_path=str(path.resolve()),
                # 教学注释｜原第 178 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
                ),
            # 教学注释｜原第 179 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            ),
            # 教学注释｜原第 180 行：给变量 warnings 赋值：用于收集不阻断流程的提醒信息。
            warnings=("OCR 已关闭，图片仅按文件名建立索引。",),
        # 教学注释｜原第 181 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )

    # 教学注释｜原第 183 行：计算右侧表达式，并把结果保存到变量或字段 result。
    result = ocr_image(path)
    # 教学注释｜原第 184 行：条件判断；表达式为真时执行下面缩进代码块。
    if result.text:
        # 教学注释｜原第 185 行：给变量 text 赋值：当前处理的文本字符串。
        text = (
            # 教学注释｜原第 186 行：这是 f-string，会把花括号中的变量值插入最终字符串。
            f"图片文件：{path.name}\n"
            # 教学注释｜原第 187 行：这是 f-string，会把花括号中的变量值插入最终字符串。
            f"图片 OCR 文字（平均置信度 {result.average_score:.2f}）：\n{result.text}"
        # 教学注释｜原第 188 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
        # 教学注释｜原第 189 行：计算右侧表达式，并把结果保存到变量或字段 warnings: tuple[str, ...]。
        warnings: tuple[str, ...] = ()
    # 教学注释｜原第 190 行：前面所有条件都不成立时执行这一分支。
    else:
        # 教学注释｜原第 191 行：给变量 text 赋值：当前处理的文本字符串。
        text = f"图片文件：{path.name}。OCR 未识别到可靠文字，请结合原图人工核对。"
        # 教学注释｜原第 192 行：给变量 warnings 赋值：用于收集不阻断流程的提醒信息。
        warnings = ("OCR 未识别到可靠文字；纯图形含义需要视觉模型或人工说明。",)
    # 教学注释｜原第 193 行：结束当前函数，并把右侧结果返回给调用者。
    return LoadResult(
        # 教学注释｜原第 194 行：给变量 parts 赋值：用于收集文档逻辑部分的列表或元组。
        parts=(
            # 教学注释｜原第 195 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            DocumentPart(
                # 教学注释｜原第 196 行：给变量 locator 赋值：页码、章节、幻灯片或工作表等来源位置。
                locator="原图（OCR）",
                # 教学注释｜原第 197 行：给变量 text 赋值：当前处理的文本字符串。
                text=text,
                # 教学注释｜原第 198 行：计算右侧表达式，并把结果保存到变量或字段 content_kind。
                content_kind="image_ocr",
                # 教学注释｜原第 199 行：计算右侧表达式，并把结果保存到变量或字段 media_path。
                media_path=str(path.resolve()),
            # 教学注释｜原第 200 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            ),
        # 教学注释｜原第 201 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        ),
        # 教学注释｜原第 202 行：给变量 warnings 赋值：用于收集不阻断流程的提醒信息。
        warnings=warnings,
    # 教学注释｜原第 203 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    )


# 教学注释｜原第 206 行：定义函数 _docx_table_text；缩进代码构成函数体，只有调用时才执行。
def _docx_table_text(table: object) -> str:
    # 教学注释｜原第 207 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """把 Word 表格转换为保留行列关系的纯文本。"""
    # 教学注释｜原第 208 行：计算右侧表达式，并把结果保存到变量或字段 rows: list[str]。
    rows: list[str] = []
    # 教学注释｜原第 209 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for row in table.rows:
        # 教学注释｜原第 210 行：计算右侧表达式，并把结果保存到变量或字段 values。
        values = [cell.text.strip().replace("\n", " ") for cell in row.cells]
        # 教学注释｜原第 211 行：条件判断；表达式为真时执行下面缩进代码块。
        if any(values):
            # 教学注释｜原第 212 行：调用 list.append，把一个新元素追加到列表末尾。
            rows.append(" | ".join(values))
    # 教学注释｜原第 213 行：结束当前函数，并把右侧结果返回给调用者。
    return "\n".join(rows)


# 教学注释｜原第 216 行：定义函数 _iter_docx_blocks；缩进代码构成函数体，只有调用时才执行。
def _iter_docx_blocks(document: object) -> Iterable[object]:
    # 教学注释｜原第 217 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """按文档原始顺序迭代 Word 段落与表格。"""
    # 教学注释｜原第 218 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
    from docx.oxml.table import CT_Tbl
    # 教学注释｜原第 219 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
    from docx.oxml.text.paragraph import CT_P
    # 教学注释｜原第 220 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
    from docx.table import Table
    # 教学注释｜原第 221 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
    from docx.text.paragraph import Paragraph

    # 教学注释｜原第 223 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for child in document.element.body.iterchildren():
        # 教学注释｜原第 224 行：条件判断；表达式为真时执行下面缩进代码块。
        if isinstance(child, CT_P):
            # 教学注释｜原第 225 行：逐个产生结果并暂停函数，下一次迭代时从这里继续。
            yield Paragraph(child, document)
        # 教学注释｜原第 226 行：前面的条件不成立时继续判断这一条件。
        elif isinstance(child, CT_Tbl):
            # 教学注释｜原第 227 行：逐个产生结果并暂停函数，下一次迭代时从这里继续。
            yield Table(child, document)


# 教学注释｜原第 230 行：定义函数 _load_docx；缩进代码构成函数体，只有调用时才执行。
def _load_docx(path: Path) -> LoadResult:
    # 教学注释｜原第 231 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """按标题分段加载 Word，同时把表格插回原始位置。"""
    # 教学注释｜原第 232 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 233 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
        from docx import Document
        # 教学注释｜原第 234 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
        from docx.table import Table
    # 教学注释｜原第 235 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except ImportError as error:
        # 教学注释｜原第 236 行：主动抛出异常，阻止无效状态继续向后运行。
        raise DocumentLoadError("缺少 python-docx，请运行 pip install -e .") from error

    # 教学注释｜原第 238 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 239 行：计算右侧表达式，并把结果保存到变量或字段 document。
        document = Document(str(path))
    # 教学注释｜原第 240 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except Exception as error:
        # 教学注释｜原第 241 行：主动抛出异常，阻止无效状态继续向后运行。
        raise DocumentLoadError(f"Word 文档无法打开：{path}") from error

    # 教学注释｜原第 243 行：计算右侧表达式，并把结果保存到变量或字段 current_heading。
    current_heading = "文档开头"
    # 教学注释｜原第 244 行：计算右侧表达式，并把结果保存到变量或字段 body: list[str]。
    body: list[str] = []
    # 教学注释｜原第 245 行：给变量 parts 赋值：用于收集文档逻辑部分的列表或元组。
    parts: list[DocumentPart] = []

    # 教学注释｜原第 247 行：定义函数 flush；缩进代码构成函数体，只有调用时才执行。
    def flush() -> None:
        # 教学注释｜原第 248 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """输出当前 Word 标题下累积的段落和表格。"""
        # 教学注释｜原第 249 行：给变量 text 赋值：当前处理的文本字符串。
        text = "\n\n".join(item for item in body if item.strip()).strip()
        # 教学注释｜原第 250 行：条件判断；表达式为真时执行下面缩进代码块。
        if text:
            # 教学注释｜原第 251 行：调用 list.append，把一个新元素追加到列表末尾。
            parts.append(DocumentPart(locator=f"章节：{current_heading}", text=text))
        # 教学注释｜原第 252 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        body.clear()

    # 教学注释｜原第 254 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for block in _iter_docx_blocks(document):
        # 教学注释｜原第 255 行：条件判断；表达式为真时执行下面缩进代码块。
        if isinstance(block, Table):
            # 教学注释｜原第 256 行：计算右侧表达式，并把结果保存到变量或字段 table_text。
            table_text = _docx_table_text(block)
            # 教学注释｜原第 257 行：条件判断；表达式为真时执行下面缩进代码块。
            if table_text:
                # 教学注释｜原第 258 行：调用 list.append，把一个新元素追加到列表末尾。
                body.append("表格：\n" + table_text)
            # 教学注释｜原第 259 行：跳过本轮循环的剩余语句，直接处理下一个元素。
            continue

        # 教学注释｜原第 261 行：给变量 text 赋值：当前处理的文本字符串。
        text = block.text.strip()
        # 教学注释｜原第 262 行：条件判断；表达式为真时执行下面缩进代码块。
        if not text:
            # 教学注释｜原第 263 行：跳过本轮循环的剩余语句，直接处理下一个元素。
            continue
        # 教学注释｜原第 264 行：计算右侧表达式，并把结果保存到变量或字段 style_name。
        style_name = (block.style.name or "").lower() if block.style else ""
        # 教学注释｜原第 265 行：条件判断；表达式为真时执行下面缩进代码块。
        if style_name.startswith("heading") or style_name.startswith("标题"):
            # 教学注释｜原第 266 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            flush()
            # 教学注释｜原第 267 行：计算右侧表达式，并把结果保存到变量或字段 current_heading。
            current_heading = text
        # 教学注释｜原第 268 行：前面所有条件都不成立时执行这一分支。
        else:
            # 教学注释｜原第 269 行：调用 list.append，把一个新元素追加到列表末尾。
            body.append(text)
    # 教学注释｜原第 270 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    flush()
    # 教学注释｜原第 271 行：结束当前函数，并把右侧结果返回给调用者。
    return LoadResult(parts=tuple(parts))


# 教学注释｜原第 274 行：定义函数 _load_pptx；缩进代码构成函数体，只有调用时才执行。
def _load_pptx(path: Path) -> LoadResult:
    # 教学注释｜原第 275 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """逐张幻灯片提取标题、文本框和表格内容。"""
    # 教学注释｜原第 276 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 277 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
        from pptx import Presentation
    # 教学注释｜原第 278 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except ImportError as error:
        # 教学注释｜原第 279 行：主动抛出异常，阻止无效状态继续向后运行。
        raise DocumentLoadError("缺少 python-pptx，请运行 pip install -e .") from error

    # 教学注释｜原第 281 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 282 行：计算右侧表达式，并把结果保存到变量或字段 presentation。
        presentation = Presentation(str(path))
    # 教学注释｜原第 283 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except Exception as error:
        # 教学注释｜原第 284 行：主动抛出异常，阻止无效状态继续向后运行。
        raise DocumentLoadError(f"PowerPoint 无法打开：{path}") from error

    # 教学注释｜原第 286 行：给变量 parts 赋值：用于收集文档逻辑部分的列表或元组。
    parts: list[DocumentPart] = []
    # 教学注释｜原第 287 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for slide_number, slide in enumerate(presentation.slides, start=1):
        # 教学注释｜原第 288 行：计算右侧表达式，并把结果保存到变量或字段 lines: list[str]。
        lines: list[str] = []
        # 教学注释｜原第 289 行：计算右侧表达式，并把结果保存到变量或字段 title。
        title = slide.shapes.title.text.strip() if slide.shapes.title is not None else ""
        # 教学注释｜原第 290 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
        for shape in slide.shapes:
            # 教学注释｜原第 291 行：条件判断；表达式为真时执行下面缩进代码块。
            if getattr(shape, "has_text_frame", False):
                # 教学注释｜原第 292 行：给变量 text 赋值：当前处理的文本字符串。
                text = shape.text.strip()
                # 教学注释｜原第 293 行：条件判断；表达式为真时执行下面缩进代码块。
                if text and text != title:
                    # 教学注释｜原第 294 行：调用 list.append，把一个新元素追加到列表末尾。
                    lines.append(text)
            # 教学注释｜原第 295 行：条件判断；表达式为真时执行下面缩进代码块。
            if getattr(shape, "has_table", False):
                # 教学注释｜原第 296 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
                for row in shape.table.rows:
                    # 教学注释｜原第 297 行：计算右侧表达式，并把结果保存到变量或字段 values。
                    values = [cell.text.strip().replace("\n", " ") for cell in row.cells]
                    # 教学注释｜原第 298 行：条件判断；表达式为真时执行下面缩进代码块。
                    if any(values):
                        # 教学注释｜原第 299 行：调用 list.append，把一个新元素追加到列表末尾。
                        lines.append(" | ".join(values))

        # 教学注释｜原第 301 行：给变量 text 赋值：当前处理的文本字符串。
        text = "\n\n".join(lines).strip()
        # 教学注释｜原第 302 行：条件判断；表达式为真时执行下面缩进代码块。
        if title:
            # 教学注释｜原第 303 行：给变量 text 赋值：当前处理的文本字符串。
            text = f"标题：{title}\n\n{text}".strip()
        # 教学注释｜原第 304 行：条件判断；表达式为真时执行下面缩进代码块。
        if text:
            # 教学注释｜原第 305 行：给变量 locator 赋值：页码、章节、幻灯片或工作表等来源位置。
            locator = f"第 {slide_number} 张幻灯片"
            # 教学注释｜原第 306 行：条件判断；表达式为真时执行下面缩进代码块。
            if title:
                # 教学注释｜原第 307 行：计算右侧表达式，并把结果保存到变量或字段 locator +。
                locator += f"：{title}"
            # 教学注释｜原第 308 行：调用 list.append，把一个新元素追加到列表末尾。
            parts.append(DocumentPart(locator=locator, text=text))
    # 教学注释｜原第 309 行：结束当前函数，并把右侧结果返回给调用者。
    return LoadResult(parts=tuple(parts))


# 教学注释｜原第 312 行：定义函数 _cell_text；缩进代码构成函数体，只有调用时才执行。
def _cell_text(value: object) -> str:
    # 教学注释｜原第 313 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """把单元格值规范成不含换行的可索引文本。"""
    # 教学注释｜原第 314 行：结束当前函数，并把右侧结果返回给调用者。
    return "" if value is None else str(value).replace("\n", " ").strip()


# 教学注释｜原第 317 行：定义函数 _load_xlsx；缩进代码构成函数体，只有调用时才执行。
def _load_xlsx(path: Path) -> LoadResult:
    # 教学注释｜原第 318 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """以只读模式加载 Excel，并按行数或字符数分批生成内容单元。"""
    # 教学注释｜原第 319 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 320 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
        from openpyxl import load_workbook
    # 教学注释｜原第 321 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except ImportError as error:
        # 教学注释｜原第 322 行：主动抛出异常，阻止无效状态继续向后运行。
        raise DocumentLoadError("缺少 openpyxl，请运行 pip install -e .") from error

    # 教学注释｜原第 324 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 325 行：计算右侧表达式，并把结果保存到变量或字段 workbook。
        workbook = load_workbook(str(path), read_only=True, data_only=True, keep_vba=False)
    # 教学注释｜原第 326 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except Exception as error:
        # 教学注释｜原第 327 行：主动抛出异常，阻止无效状态继续向后运行。
        raise DocumentLoadError(f"Excel 工作簿无法打开：{path}") from error

    # 教学注释｜原第 329 行：给变量 parts 赋值：用于收集文档逻辑部分的列表或元组。
    parts: list[DocumentPart] = []
    # 教学注释｜原第 330 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for sheet in workbook.worksheets:
        # 教学注释｜原第 331 行：计算右侧表达式，并把结果保存到变量或字段 buffer: list[str]。
        buffer: list[str] = []
        # 教学注释｜原第 332 行：计算右侧表达式，并把结果保存到变量或字段 start_row。
        start_row = 0
        # 教学注释｜原第 333 行：计算右侧表达式，并把结果保存到变量或字段 last_row。
        last_row = 0

        # 教学注释｜原第 335 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
        for row_number, row in enumerate(sheet.iter_rows(values_only=True), start=1):
            # 教学注释｜原第 336 行：计算右侧表达式，并把结果保存到变量或字段 values。
            values = [_cell_text(value) for value in row]
            # 教学注释｜原第 337 行：条件判断；表达式为真时执行下面缩进代码块。
            if not any(values):
                # 教学注释｜原第 338 行：跳过本轮循环的剩余语句，直接处理下一个元素。
                continue
            # 教学注释｜原第 339 行：条件判断；表达式为真时执行下面缩进代码块。
            if not start_row:
                # 教学注释｜原第 340 行：计算右侧表达式，并把结果保存到变量或字段 start_row。
                start_row = row_number
            # 教学注释｜原第 341 行：计算右侧表达式，并把结果保存到变量或字段 last_row。
            last_row = row_number
            # 教学注释｜原第 342 行：调用 list.append，把一个新元素追加到列表末尾。
            buffer.append("\t".join(values))
            # 教学注释｜原第 343 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
            # 双阈值避免稀疏表格片段过碎，也避免长文本单元格撑大片段。
            # 教学注释｜原第 344 行：条件判断；表达式为真时执行下面缩进代码块。
            if len(buffer) >= 40 or sum(map(len, buffer)) >= 4000:
                # 教学注释｜原第 345 行：调用 list.append，把一个新元素追加到列表末尾。
                parts.append(
                    # 教学注释｜原第 346 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（20 个空格）判断它所属的函数、条件或数据结构。
                    DocumentPart(
                        # 教学注释｜原第 347 行：给变量 locator 赋值：页码、章节、幻灯片或工作表等来源位置。
                        locator=f"工作表“{sheet.title}”第 {start_row}–{last_row} 行",
                        # 教学注释｜原第 348 行：给变量 text 赋值：当前处理的文本字符串。
                        text="\n".join(buffer),
                    # 教学注释｜原第 349 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
                    )
                # 教学注释｜原第 350 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
                )
                # 教学注释｜原第 351 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（16 个空格）判断它所属的函数、条件或数据结构。
                buffer.clear()
                # 教学注释｜原第 352 行：计算右侧表达式，并把结果保存到变量或字段 start_row。
                start_row = 0
        # 教学注释｜原第 353 行：条件判断；表达式为真时执行下面缩进代码块。
        if buffer:
            # 教学注释｜原第 354 行：调用 list.append，把一个新元素追加到列表末尾。
            parts.append(
                # 教学注释｜原第 355 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（16 个空格）判断它所属的函数、条件或数据结构。
                DocumentPart(
                    # 教学注释｜原第 356 行：给变量 locator 赋值：页码、章节、幻灯片或工作表等来源位置。
                    locator=f"工作表“{sheet.title}”第 {start_row}–{last_row} 行",
                    # 教学注释｜原第 357 行：给变量 text 赋值：当前处理的文本字符串。
                    text="\n".join(buffer),
                # 教学注释｜原第 358 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
                )
            # 教学注释｜原第 359 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
    # 教学注释｜原第 360 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    workbook.close()
    # 教学注释｜原第 361 行：给变量 warnings 赋值：用于收集不阻断流程的提醒信息。
    warnings = () if parts else ("工作簿中没有读取到非空单元格。",)
    # 教学注释｜原第 362 行：结束当前函数，并把右侧结果返回给调用者。
    return LoadResult(parts=tuple(parts), warnings=warnings)


# 教学注释｜原第 365 行：定义函数 _load_delimited；缩进代码构成函数体，只有调用时才执行。
def _load_delimited(path: Path) -> LoadResult:
    # 教学注释｜原第 366 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """自动识别分隔符并分批加载 CSV、TSV 等表格文本。"""
    # 教学注释｜原第 367 行：给变量 text 赋值：当前处理的文本字符串。
    text = read_text(path)
    # 教学注释｜原第 368 行：计算右侧表达式，并把结果保存到变量或字段 delimiter。
    delimiter = "\t" if path.suffix.lower() == ".tsv" else ","
    # 教学注释｜原第 369 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
    # Sniffer 失败时沿用由扩展名推断的默认分隔符。
    # 教学注释｜原第 370 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 371 行：计算右侧表达式，并把结果保存到变量或字段 delimiter。
        delimiter = csv.Sniffer().sniff(text[:4096], delimiters=",\t;|").delimiter
    # 教学注释｜原第 372 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except csv.Error:
        # 教学注释｜原第 373 行：空语句，占据语法位置但不执行任何操作。
        pass

    # 教学注释｜原第 375 行：给变量 parts 赋值：用于收集文档逻辑部分的列表或元组。
    parts: list[DocumentPart] = []
    # 教学注释｜原第 376 行：计算右侧表达式，并把结果保存到变量或字段 buffer: list[str]。
    buffer: list[str] = []
    # 教学注释｜原第 377 行：计算右侧表达式，并把结果保存到变量或字段 start_row。
    start_row = 0
    # 教学注释｜原第 378 行：计算右侧表达式，并把结果保存到变量或字段 last_row。
    last_row = 0
    # 教学注释｜原第 379 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for row_number, row in enumerate(csv.reader(text.splitlines(), delimiter=delimiter), start=1):
        # 教学注释｜原第 380 行：计算右侧表达式，并把结果保存到变量或字段 values。
        values = [value.strip() for value in row]
        # 教学注释｜原第 381 行：条件判断；表达式为真时执行下面缩进代码块。
        if not any(values):
            # 教学注释｜原第 382 行：跳过本轮循环的剩余语句，直接处理下一个元素。
            continue
        # 教学注释｜原第 383 行：条件判断；表达式为真时执行下面缩进代码块。
        if not start_row:
            # 教学注释｜原第 384 行：计算右侧表达式，并把结果保存到变量或字段 start_row。
            start_row = row_number
        # 教学注释｜原第 385 行：计算右侧表达式，并把结果保存到变量或字段 last_row。
        last_row = row_number
        # 教学注释｜原第 386 行：调用 list.append，把一个新元素追加到列表末尾。
        buffer.append("\t".join(values))
        # 教学注释｜原第 387 行：条件判断；表达式为真时执行下面缩进代码块。
        if len(buffer) >= 50 or sum(map(len, buffer)) >= 4000:
            # 教学注释｜原第 388 行：调用 list.append，把一个新元素追加到列表末尾。
            parts.append(
                # 教学注释｜原第 389 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（16 个空格）判断它所属的函数、条件或数据结构。
                DocumentPart(
                    # 教学注释｜原第 390 行：给变量 locator 赋值：页码、章节、幻灯片或工作表等来源位置。
                    locator=f"第 {start_row}–{last_row} 行",
                    # 教学注释｜原第 391 行：给变量 text 赋值：当前处理的文本字符串。
                    text="\n".join(buffer),
                # 教学注释｜原第 392 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
                )
            # 教学注释｜原第 393 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
            # 教学注释｜原第 394 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            buffer.clear()
            # 教学注释｜原第 395 行：计算右侧表达式，并把结果保存到变量或字段 start_row。
            start_row = 0
    # 教学注释｜原第 396 行：条件判断；表达式为真时执行下面缩进代码块。
    if buffer:
        # 教学注释｜原第 397 行：调用 list.append，把一个新元素追加到列表末尾。
        parts.append(
            # 教学注释｜原第 398 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            DocumentPart(
                # 教学注释｜原第 399 行：给变量 locator 赋值：页码、章节、幻灯片或工作表等来源位置。
                locator=f"第 {start_row}–{last_row} 行",
                # 教学注释｜原第 400 行：给变量 text 赋值：当前处理的文本字符串。
                text="\n".join(buffer),
            # 教学注释｜原第 401 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
        # 教学注释｜原第 402 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
    # 教学注释｜原第 403 行：结束当前函数，并把右侧结果返回给调用者。
    return LoadResult(parts=tuple(parts))


# 教学注释｜原第 406 行：定义函数 _load_html；缩进代码构成函数体，只有调用时才执行。
def _load_html(path: Path) -> LoadResult:
    # 教学注释｜原第 407 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """移除脚本和样式后提取 HTML 可见正文。"""
    # 教学注释｜原第 408 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 409 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
        from bs4 import BeautifulSoup
    # 教学注释｜原第 410 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except ImportError as error:
        # 教学注释｜原第 411 行：主动抛出异常，阻止无效状态继续向后运行。
        raise DocumentLoadError("缺少 beautifulsoup4，请运行 pip install -e .") from error

    # 教学注释｜原第 413 行：计算右侧表达式，并把结果保存到变量或字段 soup。
    soup = BeautifulSoup(read_text(path), "html.parser")
    # 教学注释｜原第 414 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for element in soup(["script", "style", "noscript"]):
        # 教学注释｜原第 415 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        element.decompose()
    # 教学注释｜原第 416 行：给变量 text 赋值：当前处理的文本字符串。
    text = soup.get_text("\n", strip=True)
    # 教学注释｜原第 417 行：给变量 parts 赋值：用于收集文档逻辑部分的列表或元组。
    parts = (DocumentPart(locator="网页正文", text=text),) if text else ()
    # 教学注释｜原第 418 行：结束当前函数，并把右侧结果返回给调用者。
    return LoadResult(parts=parts)


# 教学注释｜原第 421 行：计算右侧表达式，并把结果保存到变量或字段 Loader。
Loader = Callable[[Path], LoadResult]
# 教学注释｜原第 422 行：定义模块级常量；全大写是约定，表示运行中不应随意修改。
LOADERS: dict[str, Loader] = {
    # 教学注释｜原第 423 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    ".md": _load_markdown,
    # 教学注释｜原第 424 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    ".markdown": _load_markdown,
    # 教学注释｜原第 425 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    ".txt": _load_text,
    # 教学注释｜原第 426 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    ".docx": _load_docx,
    # 教学注释｜原第 427 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    ".pptx": _load_pptx,
    # 教学注释｜原第 428 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    ".xlsx": _load_xlsx,
    # 教学注释｜原第 429 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    ".xlsm": _load_xlsx,
    # 教学注释｜原第 430 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    ".csv": _load_delimited,
    # 教学注释｜原第 431 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    ".tsv": _load_delimited,
    # 教学注释｜原第 432 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    ".html": _load_html,
    # 教学注释｜原第 433 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    ".htm": _load_html,
# 教学注释｜原第 434 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
}


# 教学注释｜原第 437 行：定义函数 load_document；缩进代码构成函数体，只有调用时才执行。
def load_document(
    # 教学注释｜原第 438 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    path: Path,
    # 教学注释｜原第 439 行：这是 rag_core/loaders.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    *,
    # 教学注释｜原第 440 行：计算右侧表达式，并把结果保存到变量或字段 ocr_enabled: bool。
    ocr_enabled: bool = True,
    # 教学注释｜原第 441 行：计算右侧表达式，并把结果保存到变量或字段 ocr_max_pdf_pages: int。
    ocr_max_pdf_pages: int = 200,
# 教学注释｜原第 442 行：这一行开启一个新的缩进代码块，下一行必须比它多缩进。
) -> LoadResult:
    # 教学注释｜原第 443 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """根据扩展名选择格式加载器，并传递 OCR 相关配置。"""
    # 教学注释｜原第 444 行：计算右侧表达式，并把结果保存到变量或字段 suffix。
    suffix = path.suffix.lower()
    # 教学注释｜原第 445 行：条件判断；表达式为真时执行下面缩进代码块。
    if suffix == ".pdf":
        # 教学注释｜原第 446 行：结束当前函数，并把右侧结果返回给调用者。
        return _load_pdf(path, ocr_enabled=ocr_enabled, ocr_max_pages=ocr_max_pdf_pages)
    # 教学注释｜原第 447 行：条件判断；表达式为真时执行下面缩进代码块。
    if suffix in IMAGE_EXTENSIONS:
        # 教学注释｜原第 448 行：结束当前函数，并把右侧结果返回给调用者。
        return _load_image(path, ocr_enabled=ocr_enabled)
    # 教学注释｜原第 449 行：计算右侧表达式，并把结果保存到变量或字段 loader。
    loader = LOADERS.get(suffix)
    # 教学注释｜原第 450 行：条件判断；表达式为真时执行下面缩进代码块。
    if loader is None:
        # 教学注释｜原第 451 行：主动抛出异常，阻止无效状态继续向后运行。
        raise DocumentLoadError(f"暂不支持的文件格式：{suffix}")
    # 教学注释｜原第 452 行：结束当前函数，并把右侧结果返回给调用者。
    return loader(path)
