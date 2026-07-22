# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：rag_core/storage.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""索引的持久化：只负责读取和安全写入文件。"""

# 教学注释｜原第 3 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 5 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import json
# 教学注释｜原第 6 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import os
# 教学注释｜原第 7 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from pathlib import Path
# 教学注释｜原第 8 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from typing import Any

# 教学注释｜原第 10 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import numpy as np

# 教学注释｜原第 12 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .errors import IndexErrorBase
# 教学注释｜原第 13 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .settings import Settings


# 教学注释｜原第 16 行：定义函数 _atomic_write_text；缩进代码构成函数体，只有调用时才执行。
def _atomic_write_text(path: Path, text: str) -> None:
    # 教学注释｜原第 17 行：计算右侧表达式，并把结果保存到变量或字段 temporary。
    temporary = path.with_suffix(path.suffix + ".tmp")
    # 教学注释｜原第 18 行：计算右侧表达式，并把结果保存到变量或字段 temporary.write_text(text, encoding。
    temporary.write_text(text, encoding="utf-8")
    # 教学注释｜原第 19 行：这是 rag_core/storage.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    os.replace(temporary, path)


# 教学注释｜原第 22 行：定义函数 _atomic_save_array；缩进代码构成函数体，只有调用时才执行。
def _atomic_save_array(path: Path, array: np.ndarray) -> None:
    # 教学注释｜原第 23 行：计算右侧表达式，并把结果保存到变量或字段 temporary。
    temporary = path.with_suffix(path.suffix + ".tmp")
    # 教学注释｜原第 24 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
    with temporary.open("wb") as file:
        # 教学注释｜原第 25 行：这是 rag_core/storage.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        np.save(file, array)
    # 教学注释｜原第 26 行：这是 rag_core/storage.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    os.replace(temporary, path)


# 教学注释｜原第 29 行：定义函数 save_index；缩进代码构成函数体，只有调用时才执行。
def save_index(settings: Settings, payload: dict[str, Any], embeddings: np.ndarray) -> None:
    # 教学注释｜原第 30 行：这是 rag_core/storage.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    settings.ensure_directories()
    # 教学注释｜原第 31 行：这是 rag_core/storage.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    _atomic_save_array(settings.embeddings_file, embeddings)
    # 教学注释｜原第 32 行：这是 rag_core/storage.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    _atomic_write_text(
        # 教学注释｜原第 33 行：这是 rag_core/storage.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        settings.chunks_file,
        # 教学注释｜原第 34 行：计算右侧表达式，并把结果保存到变量或字段 json.dumps(payload, ensure_ascii。
        json.dumps(payload, ensure_ascii=False, indent=2),
    # 教学注释｜原第 35 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    )


# 教学注释｜原第 38 行：定义函数 save_report；缩进代码构成函数体，只有调用时才执行。
def save_report(settings: Settings, report: dict[str, Any]) -> None:
    # 教学注释｜原第 39 行：这是 rag_core/storage.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    settings.ensure_directories()
    # 教学注释｜原第 40 行：这是 rag_core/storage.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    _atomic_write_text(
        # 教学注释｜原第 41 行：这是 rag_core/storage.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        settings.build_report_file,
        # 教学注释｜原第 42 行：计算右侧表达式，并把结果保存到变量或字段 json.dumps(report, ensure_ascii。
        json.dumps(report, ensure_ascii=False, indent=2),
    # 教学注释｜原第 43 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    )


# 教学注释｜原第 46 行：定义函数 load_index；缩进代码构成函数体，只有调用时才执行。
def load_index(settings: Settings) -> tuple[dict[str, Any], np.ndarray]:
    # 教学注释｜原第 47 行：条件判断；表达式为真时执行下面缩进代码块。
    if not settings.chunks_file.exists() or not settings.embeddings_file.exists():
        # 教学注释｜原第 48 行：主动抛出异常，阻止无效状态继续向后运行。
        raise IndexErrorBase("知识库索引不存在，请先运行：python main.py build")
    # 教学注释｜原第 49 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 50 行：给变量 payload 赋值：准备保存或刚读取出的 JSON 主体数据。
        payload = json.loads(settings.chunks_file.read_text(encoding="utf-8"))
        # 教学注释｜原第 51 行：给变量 embeddings 赋值：知识库中所有文本块的向量矩阵。
        embeddings = np.load(settings.embeddings_file)
    # 教学注释｜原第 52 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except (OSError, ValueError, json.JSONDecodeError) as error:
        # 教学注释｜原第 53 行：主动抛出异常，阻止无效状态继续向后运行。
        raise IndexErrorBase("知识库索引损坏，请重新运行 python main.py build") from error

    # 教学注释｜原第 55 行：条件判断；表达式为真时执行下面缩进代码块。
    if len(payload.get("chunks", [])) != len(embeddings):
        # 教学注释｜原第 56 行：主动抛出异常，阻止无效状态继续向后运行。
        raise IndexErrorBase("文本片段与向量数量不一致，请重新建立索引。")
    # 教学注释｜原第 57 行：结束当前函数，并把右侧结果返回给调用者。
    return payload, embeddings


# 教学注释｜原第 60 行：定义函数 try_load_index；缩进代码构成函数体，只有调用时才执行。
def try_load_index(settings: Settings) -> tuple[dict[str, Any], np.ndarray] | None:
    # 教学注释｜原第 61 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 62 行：结束当前函数，并把右侧结果返回给调用者。
        return load_index(settings)
    # 教学注释｜原第 63 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except IndexErrorBase:
        # 教学注释｜原第 64 行：结束当前函数，并把右侧结果返回给调用者。
        return None
