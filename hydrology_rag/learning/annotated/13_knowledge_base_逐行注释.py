# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：rag_core/knowledge_base.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""知识库文件管理：校验上传、避免覆盖并以原子方式落盘。"""

# 教学注释｜原第 3 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 5 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import hashlib
# 教学注释｜原第 6 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import os
# 教学注释｜原第 7 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import re
# 教学注释｜原第 8 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from dataclasses import dataclass
# 教学注释｜原第 9 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from pathlib import Path
# 教学注释｜原第 10 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from typing import Protocol

# 教学注释｜原第 12 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .loaders import SUPPORTED_EXTENSIONS

# 教学注释｜原第 14 行：定义模块级常量；全大写是约定，表示运行中不应随意修改。
INVALID_FILENAME_RE = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


# 教学注释｜原第 17 行：定义名为 UploadedFileLike 的类，把相关数据和行为组织成可实例化的对象。
class UploadedFileLike(Protocol):
    # 教学注释｜原第 18 行：这是 rag_core/knowledge_base.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    name: str
    # 教学注释｜原第 19 行：这是 rag_core/knowledge_base.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    size: int

    # 教学注释｜原第 21 行：定义函数 getvalue；缩进代码构成函数体，只有调用时才执行。
    def getvalue(self) -> bytes: ...


# 教学注释｜原第 24 行：使用 dataclass 装饰器自动生成初始化等样板代码，并限制数据对象被随意修改。
@dataclass(frozen=True, slots=True)
# 教学注释｜原第 25 行：定义名为 UploadOutcome 的类，把相关数据和行为组织成可实例化的对象。
class UploadOutcome:
    # 教学注释｜原第 26 行：这是 rag_core/knowledge_base.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    original_name: str
    # 教学注释｜原第 27 行：这是 rag_core/knowledge_base.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    saved_path: Path | None
    # 教学注释｜原第 28 行：这是 rag_core/knowledge_base.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    status: str
    # 教学注释｜原第 29 行：这是 rag_core/knowledge_base.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    message: str


# 教学注释｜原第 32 行：定义函数 supported_upload_types；缩进代码构成函数体，只有调用时才执行。
def supported_upload_types() -> list[str]:
    # 教学注释｜原第 33 行：结束当前函数，并把右侧结果返回给调用者。
    return sorted(extension.lstrip(".") for extension in SUPPORTED_EXTENSIONS)


# 教学注释｜原第 36 行：定义函数 _safe_filename；缩进代码构成函数体，只有调用时才执行。
def _safe_filename(name: str) -> str:
    # 教学注释｜原第 37 行：计算右侧表达式，并把结果保存到变量或字段 cleaned。
    cleaned = INVALID_FILENAME_RE.sub("_", Path(name).name).strip(" .")
    # 教学注释｜原第 38 行：结束当前函数，并把右侧结果返回给调用者。
    return cleaned or "uploaded_file"


# 教学注释｜原第 41 行：定义函数 _sha256；缩进代码构成函数体，只有调用时才执行。
def _sha256(data: bytes) -> str:
    # 教学注释｜原第 42 行：结束当前函数，并把右侧结果返回给调用者。
    return hashlib.sha256(data).hexdigest()


# 教学注释｜原第 45 行：定义函数 _available_path；缩进代码构成函数体，只有调用时才执行。
def _available_path(raw_dir: Path, filename: str, data: bytes) -> tuple[Path, bool]:
    # 教学注释｜原第 46 行：计算右侧表达式，并把结果保存到变量或字段 candidate。
    candidate = raw_dir / filename
    # 教学注释｜原第 47 行：条件判断；表达式为真时执行下面缩进代码块。
    if not candidate.exists():
        # 教学注释｜原第 48 行：结束当前函数，并把右侧结果返回给调用者。
        return candidate, False
    # 教学注释｜原第 49 行：条件判断；表达式为真时执行下面缩进代码块。
    if candidate.is_file() and _sha256(candidate.read_bytes()) == _sha256(data):
        # 教学注释｜原第 50 行：结束当前函数，并把右侧结果返回给调用者。
        return candidate, True
    # 教学注释｜原第 51 行：计算右侧表达式，并把结果保存到变量或字段 stem, suffix。
    stem, suffix = candidate.stem, candidate.suffix
    # 教学注释｜原第 52 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for index in range(2, 10_000):
        # 教学注释｜原第 53 行：计算右侧表达式，并把结果保存到变量或字段 alternative。
        alternative = raw_dir / f"{stem} ({index}){suffix}"
        # 教学注释｜原第 54 行：条件判断；表达式为真时执行下面缩进代码块。
        if not alternative.exists():
            # 教学注释｜原第 55 行：结束当前函数，并把右侧结果返回给调用者。
            return alternative, False
    # 教学注释｜原第 56 行：主动抛出异常，阻止无效状态继续向后运行。
    raise RuntimeError(f"无法为上传文件生成可用名称：{filename}")


# 教学注释｜原第 59 行：定义函数 save_uploaded_files；缩进代码构成函数体，只有调用时才执行。
def save_uploaded_files(
    # 教学注释｜原第 60 行：这是 rag_core/knowledge_base.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    files: list[UploadedFileLike],
    # 教学注释｜原第 61 行：这是 rag_core/knowledge_base.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    raw_dir: Path,
    # 教学注释｜原第 62 行：这是 rag_core/knowledge_base.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    max_file_mb: int,
# 教学注释｜原第 63 行：这一行开启一个新的缩进代码块，下一行必须比它多缩进。
) -> list[UploadOutcome]:
    # 教学注释｜原第 64 行：计算右侧表达式，并把结果保存到变量或字段 raw_dir.mkdir(parents。
    raw_dir.mkdir(parents=True, exist_ok=True)
    # 教学注释｜原第 65 行：计算右侧表达式，并把结果保存到变量或字段 limit。
    limit = max_file_mb * 1024 * 1024
    # 教学注释｜原第 66 行：计算右侧表达式，并把结果保存到变量或字段 outcomes: list[UploadOutcome]。
    outcomes: list[UploadOutcome] = []

    # 教学注释｜原第 68 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for uploaded in files:
        # 教学注释｜原第 69 行：计算右侧表达式，并把结果保存到变量或字段 filename。
        filename = _safe_filename(uploaded.name)
        # 教学注释｜原第 70 行：计算右侧表达式，并把结果保存到变量或字段 suffix。
        suffix = Path(filename).suffix.lower()
        # 教学注释｜原第 71 行：条件判断；表达式为真时执行下面缩进代码块。
        if suffix not in SUPPORTED_EXTENSIONS:
            # 教学注释｜原第 72 行：调用 list.append，把一个新元素追加到列表末尾。
            outcomes.append(
                # 教学注释｜原第 73 行：这是 rag_core/knowledge_base.py 中当前语句的一部分；结合缩进（16 个空格）判断它所属的函数、条件或数据结构。
                UploadOutcome(
                    # 教学注释｜原第 74 行：这是 rag_core/knowledge_base.py 中当前语句的一部分；结合缩进（20 个空格）判断它所属的函数、条件或数据结构。
                    uploaded.name, None, "rejected", f"不支持 {suffix or '无扩展名'} 格式"
                # 教学注释｜原第 75 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
                )
            # 教学注释｜原第 76 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
            # 教学注释｜原第 77 行：跳过本轮循环的剩余语句，直接处理下一个元素。
            continue
        # 教学注释｜原第 78 行：条件判断；表达式为真时执行下面缩进代码块。
        if uploaded.size > limit:
            # 教学注释｜原第 79 行：调用 list.append，把一个新元素追加到列表末尾。
            outcomes.append(
                # 教学注释｜原第 80 行：这是 rag_core/knowledge_base.py 中当前语句的一部分；结合缩进（16 个空格）判断它所属的函数、条件或数据结构。
                UploadOutcome(
                    # 教学注释｜原第 81 行：这是 rag_core/knowledge_base.py 中当前语句的一部分；结合缩进（20 个空格）判断它所属的函数、条件或数据结构。
                    uploaded.name,
                    # 教学注释｜原第 82 行：这是 rag_core/knowledge_base.py 中当前语句的一部分；结合缩进（20 个空格）判断它所属的函数、条件或数据结构。
                    None,
                    # 教学注释｜原第 83 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
                    "rejected",
                    # 教学注释｜原第 84 行：这是 f-string，会把花括号中的变量值插入最终字符串。
                    f"文件超过 {max_file_mb} MB 限制",
                # 教学注释｜原第 85 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
                )
            # 教学注释｜原第 86 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
            # 教学注释｜原第 87 行：跳过本轮循环的剩余语句，直接处理下一个元素。
            continue

        # 教学注释｜原第 89 行：计算右侧表达式，并把结果保存到变量或字段 data。
        data = uploaded.getvalue()
        # 教学注释｜原第 90 行：计算右侧表达式，并把结果保存到变量或字段 target, duplicate。
        target, duplicate = _available_path(raw_dir, filename, data)
        # 教学注释｜原第 91 行：条件判断；表达式为真时执行下面缩进代码块。
        if duplicate:
            # 教学注释｜原第 92 行：调用 list.append，把一个新元素追加到列表末尾。
            outcomes.append(UploadOutcome(uploaded.name, target, "unchanged", "相同文件已存在"))
            # 教学注释｜原第 93 行：跳过本轮循环的剩余语句，直接处理下一个元素。
            continue

        # 教学注释｜原第 95 行：计算右侧表达式，并把结果保存到变量或字段 temporary。
        temporary = target.with_suffix(target.suffix + ".uploading")
        # 教学注释｜原第 96 行：这是 rag_core/knowledge_base.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        temporary.write_bytes(data)
        # 教学注释｜原第 97 行：这是 rag_core/knowledge_base.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        os.replace(temporary, target)
        # 教学注释｜原第 98 行：调用 list.append，把一个新元素追加到列表末尾。
        outcomes.append(UploadOutcome(uploaded.name, target, "saved", f"已保存为 {target.name}"))
    # 教学注释｜原第 99 行：结束当前函数，并把右侧结果返回给调用者。
    return outcomes
