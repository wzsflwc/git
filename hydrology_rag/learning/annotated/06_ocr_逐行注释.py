# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：rag_core/ocr.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""本地 OCR 适配层：延迟加载模型，避免普通文本建库承担额外开销。"""

# 教学注释｜原第 3 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 5 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from dataclasses import dataclass
# 教学注释｜原第 6 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from functools import lru_cache
# 教学注释｜原第 7 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from io import BytesIO
# 教学注释｜原第 8 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from pathlib import Path

# 教学注释｜原第 10 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import numpy as np

# 教学注释｜原第 12 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .errors import DocumentLoadError


# 教学注释｜原第 15 行：使用 dataclass 装饰器自动生成初始化等样板代码，并限制数据对象被随意修改。
@dataclass(frozen=True, slots=True)
# 教学注释｜原第 16 行：定义名为 OCRResult 的类，把相关数据和行为组织成可实例化的对象。
class OCRResult:
    # 教学注释｜原第 17 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """OCR 文本、有效行数和平均置信度。"""

    # 教学注释｜原第 19 行：这是 rag_core/ocr.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    text: str
    # 教学注释｜原第 20 行：这是 rag_core/ocr.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    line_count: int
    # 教学注释｜原第 21 行：这是 rag_core/ocr.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    average_score: float


# 教学注释｜原第 24 行：这是装饰器，在不修改函数主体的前提下为下一对象增加行为。
@lru_cache(maxsize=1)
# 教学注释｜原第 25 行：定义函数 _engine；缩进代码构成函数体，只有调用时才执行。
def _engine() -> object:
    # 教学注释｜原第 26 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """创建并缓存唯一的 RapidOCR 引擎实例。"""
    # 教学注释｜原第 27 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 28 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
        from rapidocr import RapidOCR
    # 教学注释｜原第 29 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except ImportError as error:
        # 教学注释｜原第 30 行：主动抛出异常，阻止无效状态继续向后运行。
        raise DocumentLoadError("图片 OCR 依赖未安装，请运行 pip install -e . 后重试。") from error
    # 教学注释｜原第 31 行：结束当前函数，并把右侧结果返回给调用者。
    return RapidOCR()


# 教学注释｜原第 34 行：定义函数 ocr_image；缩进代码构成函数体，只有调用时才执行。
def ocr_image(image: str | Path | bytes, minimum_score: float = 0.45) -> OCRResult:
    # 教学注释｜原第 35 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """识别图片中的中英文文字，不把低置信度噪声写入知识库。"""
    # 教学注释｜原第 36 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 37 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
        from PIL import Image
    # 教学注释｜原第 38 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except ImportError as error:
        # 教学注释｜原第 39 行：主动抛出异常，阻止无效状态继续向后运行。
        raise DocumentLoadError("缺少 Pillow，无法读取图片。") from error

    # 教学注释｜原第 41 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 42 行：条件判断；表达式为真时执行下面缩进代码块。
        if isinstance(image, bytes):
            # 教学注释｜原第 43 行：计算右侧表达式，并把结果保存到变量或字段 source。
            source = BytesIO(image)
        # 教学注释｜原第 44 行：前面所有条件都不成立时执行这一分支。
        else:
            # 教学注释｜原第 45 行：计算右侧表达式，并把结果保存到变量或字段 source。
            source = str(image)
        # 教学注释｜原第 46 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
        with Image.open(source) as opened:
            # 教学注释｜原第 47 行：计算右侧表达式，并把结果保存到变量或字段 pixels。
            pixels = np.asarray(opened.convert("RGB"))
        # 教学注释｜原第 48 行：计算右侧表达式，并把结果保存到变量或字段 output。
        output = _engine()(pixels)
    # 教学注释｜原第 49 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except DocumentLoadError:
        # 教学注释｜原第 50 行：这是 rag_core/ocr.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        raise
    # 教学注释｜原第 51 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except Exception as error:
        # 教学注释｜原第 52 行：主动抛出异常，阻止无效状态继续向后运行。
        raise DocumentLoadError(f"图片 OCR 失败：{error}") from error

    # 教学注释｜原第 54 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
    # RapidOCR 的返回对象可能没有结果字段，因此统一回退为空元组。
    # 教学注释｜原第 55 行：计算右侧表达式，并把结果保存到变量或字段 texts。
    texts = tuple(getattr(output, "txts", ()) or ())
    # 教学注释｜原第 56 行：计算右侧表达式，并把结果保存到变量或字段 scores。
    scores = tuple(float(value) for value in (getattr(output, "scores", ()) or ()))
    # 教学注释｜原第 57 行：计算右侧表达式，并把结果保存到变量或字段 accepted。
    accepted = [
        # 教学注释｜原第 58 行：这是 rag_core/ocr.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        text.strip()
        # 教学注释｜原第 59 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
        for text, score in zip(texts, scores, strict=False)
        # 教学注释｜原第 60 行：条件判断；表达式为真时执行下面缩进代码块。
        if text and text.strip() and score >= minimum_score
    # 教学注释｜原第 61 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    ]
    # 教学注释｜原第 62 行：计算右侧表达式，并把结果保存到变量或字段 accepted_scores。
    accepted_scores = [score for score in scores if score >= minimum_score]
    # 教学注释｜原第 63 行：计算右侧表达式，并把结果保存到变量或字段 average。
    average = sum(accepted_scores) / len(accepted_scores) if accepted_scores else 0.0
    # 教学注释｜原第 64 行：结束当前函数，并把右侧结果返回给调用者。
    return OCRResult(text="\n".join(accepted), line_count=len(accepted), average_score=average)
