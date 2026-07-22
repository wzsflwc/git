# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：rag_core/settings.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""配置对象：把环境变量转换为有类型、可校验的 Python 数据。"""

# 教学注释｜原第 3 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 5 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import os
# 教学注释｜原第 6 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from dataclasses import dataclass
# 教学注释｜原第 7 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from pathlib import Path

# 教学注释｜原第 9 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from dotenv import load_dotenv

# 教学注释｜原第 11 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .errors import ConfigurationError


# 教学注释｜原第 14 行：使用 dataclass 装饰器自动生成初始化等样板代码，并限制数据对象被随意修改。
@dataclass(frozen=True, slots=True)
# 教学注释｜原第 15 行：定义名为 Settings 的类，把相关数据和行为组织成可实例化的对象。
class Settings:
    # 教学注释｜原第 16 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """集中保存路径、模型、检索、切块和 OCR 等运行参数。"""

    # 教学注释｜原第 18 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    project_dir: Path
    # 教学注释｜原第 19 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    raw_dir: Path
    # 教学注释｜原第 20 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    index_dir: Path
    # 教学注释｜原第 21 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    chunks_file: Path
    # 教学注释｜原第 22 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    embeddings_file: Path
    # 教学注释｜原第 23 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    build_report_file: Path
    # 教学注释｜原第 24 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    source_dirs: tuple[Path, ...]
    # 教学注释｜原第 25 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    deepseek_api_key: str
    # 教学注释｜原第 26 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    deepseek_base_url: str
    # 教学注释｜原第 27 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    deepseek_model: str
    # 教学注释｜原第 28 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    embedding_model: str
    # 教学注释｜原第 29 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    top_k: int
    # 教学注释｜原第 30 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    chunk_size: int
    # 教学注释｜原第 31 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    chunk_overlap: int
    # 教学注释｜原第 32 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    vector_weight: float
    # 教学注释｜原第 33 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    max_file_mb: int
    # 教学注释｜原第 34 行：计算右侧表达式，并把结果保存到变量或字段 max_search_rounds: int。
    max_search_rounds: int = 2
    # 教学注释｜原第 35 行：计算右侧表达式，并把结果保存到变量或字段 ocr_enabled: bool。
    ocr_enabled: bool = True
    # 教学注释｜原第 36 行：计算右侧表达式，并把结果保存到变量或字段 ocr_max_pdf_pages: int。
    ocr_max_pdf_pages: int = 200
    # 教学注释｜原第 37 行：计算右侧表达式，并把结果保存到变量或字段 index_version: int。
    index_version: int = 3

    # 教学注释｜原第 39 行：定义函数 validate；缩进代码构成函数体，只有调用时才执行。
    def validate(self) -> None:
        # 教学注释｜原第 40 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """校验所有具有范围约束的配置值。"""
        # 教学注释｜原第 41 行：条件判断；表达式为真时执行下面缩进代码块。
        if self.chunk_size < 200:
            # 教学注释｜原第 42 行：主动抛出异常，阻止无效状态继续向后运行。
            raise ConfigurationError("CHUNK_SIZE 不能小于 200。")
        # 教学注释｜原第 43 行：条件判断；表达式为真时执行下面缩进代码块。
        if not 0 <= self.chunk_overlap < self.chunk_size:
            # 教学注释｜原第 44 行：主动抛出异常，阻止无效状态继续向后运行。
            raise ConfigurationError("CHUNK_OVERLAP 必须大于等于 0 且小于 CHUNK_SIZE。")
        # 教学注释｜原第 45 行：条件判断；表达式为真时执行下面缩进代码块。
        if not 0 <= self.vector_weight <= 1:
            # 教学注释｜原第 46 行：主动抛出异常，阻止无效状态继续向后运行。
            raise ConfigurationError("VECTOR_WEIGHT 必须在 0 到 1 之间。")
        # 教学注释｜原第 47 行：条件判断；表达式为真时执行下面缩进代码块。
        if self.top_k < 1:
            # 教学注释｜原第 48 行：主动抛出异常，阻止无效状态继续向后运行。
            raise ConfigurationError("TOP_K 必须大于等于 1。")
        # 教学注释｜原第 49 行：条件判断；表达式为真时执行下面缩进代码块。
        if self.max_file_mb < 1:
            # 教学注释｜原第 50 行：主动抛出异常，阻止无效状态继续向后运行。
            raise ConfigurationError("MAX_FILE_MB 必须大于等于 1。")
        # 教学注释｜原第 51 行：条件判断；表达式为真时执行下面缩进代码块。
        if not 1 <= self.max_search_rounds <= 3:
            # 教学注释｜原第 52 行：主动抛出异常，阻止无效状态继续向后运行。
            raise ConfigurationError("MAX_SEARCH_ROUNDS 必须在 1 到 3 之间。")
        # 教学注释｜原第 53 行：条件判断；表达式为真时执行下面缩进代码块。
        if self.ocr_max_pdf_pages < 1:
            # 教学注释｜原第 54 行：主动抛出异常，阻止无效状态继续向后运行。
            raise ConfigurationError("OCR_MAX_PDF_PAGES 必须大于等于 1。")

    # 教学注释｜原第 56 行：定义函数 ensure_directories；缩进代码构成函数体，只有调用时才执行。
    def ensure_directories(self) -> None:
        # 教学注释｜原第 57 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """创建运行必需的原始资料目录和索引目录。"""
        # 教学注释｜原第 58 行：把右侧值保存为当前对象的实例属性，供其他方法继续使用。
        self.raw_dir.mkdir(parents=True, exist_ok=True)
        # 教学注释｜原第 59 行：把右侧值保存为当前对象的实例属性，供其他方法继续使用。
        self.index_dir.mkdir(parents=True, exist_ok=True)

    # 教学注释｜原第 61 行：定义函数 require_api_key；缩进代码构成函数体，只有调用时才执行。
    def require_api_key(self) -> str:
        # 教学注释｜原第 62 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """返回有效的 DeepSeek Key；缺失时给出可操作的配置错误。"""
        # 教学注释｜原第 63 行：计算右侧表达式，并把结果保存到变量或字段 key。
        key = self.deepseek_api_key.strip()
        # 教学注释｜原第 64 行：条件判断；表达式为真时执行下面缩进代码块。
        if not key or key.startswith("请填写"):
            # 教学注释｜原第 65 行：主动抛出异常，阻止无效状态继续向后运行。
            raise ConfigurationError("未检测到有效 DEEPSEEK_API_KEY。请在本机 .env 中填写新 Key。")
        # 教学注释｜原第 66 行：结束当前函数，并把右侧结果返回给调用者。
        return key


# 教学注释｜原第 69 行：定义函数 _env_int；缩进代码构成函数体，只有调用时才执行。
def _env_int(name: str, default: int) -> int:
    # 教学注释｜原第 70 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """读取整型环境变量，并把格式错误转换为项目配置异常。"""
    # 教学注释｜原第 71 行：计算右侧表达式，并把结果保存到变量或字段 value。
    value = os.getenv(name, str(default))
    # 教学注释｜原第 72 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 73 行：结束当前函数，并把右侧结果返回给调用者。
        return int(value)
    # 教学注释｜原第 74 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except ValueError as error:
        # 教学注释｜原第 75 行：主动抛出异常，阻止无效状态继续向后运行。
        raise ConfigurationError(f"{name} 必须是整数，当前值为 {value!r}。") from error


# 教学注释｜原第 78 行：定义函数 _env_float；缩进代码构成函数体，只有调用时才执行。
def _env_float(name: str, default: float) -> float:
    # 教学注释｜原第 79 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """读取浮点型环境变量，并提供统一的错误信息。"""
    # 教学注释｜原第 80 行：计算右侧表达式，并把结果保存到变量或字段 value。
    value = os.getenv(name, str(default))
    # 教学注释｜原第 81 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 82 行：结束当前函数，并把右侧结果返回给调用者。
        return float(value)
    # 教学注释｜原第 83 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except ValueError as error:
        # 教学注释｜原第 84 行：主动抛出异常，阻止无效状态继续向后运行。
        raise ConfigurationError(f"{name} 必须是数字，当前值为 {value!r}。") from error


# 教学注释｜原第 87 行：定义函数 _env_bool；缩进代码构成函数体，只有调用时才执行。
def _env_bool(name: str, default: bool) -> bool:
    # 教学注释｜原第 88 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """读取常见真假字符串形式的布尔环境变量。"""
    # 教学注释｜原第 89 行：计算右侧表达式，并把结果保存到变量或字段 value。
    value = os.getenv(name, "true" if default else "false").strip().lower()
    # 教学注释｜原第 90 行：条件判断；表达式为真时执行下面缩进代码块。
    if value in {"1", "true", "yes", "on"}:
        # 教学注释｜原第 91 行：结束当前函数，并把右侧结果返回给调用者。
        return True
    # 教学注释｜原第 92 行：条件判断；表达式为真时执行下面缩进代码块。
    if value in {"0", "false", "no", "off"}:
        # 教学注释｜原第 93 行：结束当前函数，并把右侧结果返回给调用者。
        return False
    # 教学注释｜原第 94 行：主动抛出异常，阻止无效状态继续向后运行。
    raise ConfigurationError(f"{name} 必须是 true/false，当前值为 {value!r}。")


# 教学注释｜原第 97 行：定义函数 load_settings；缩进代码构成函数体，只有调用时才执行。
def load_settings(project_dir: Path | None = None) -> Settings:
    # 教学注释｜原第 98 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """加载项目 .env 与系统环境变量，构造并校验设置对象。"""
    # 教学注释｜原第 99 行：计算右侧表达式，并把结果保存到变量或字段 root。
    root = project_dir or Path(__file__).resolve().parents[1]
    # 教学注释｜原第 100 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    load_dotenv(root / ".env")

    # 教学注释｜原第 102 行：计算右侧表达式，并把结果保存到变量或字段 raw_dir。
    raw_dir = root / "data" / "raw"
    # 教学注释｜原第 103 行：计算右侧表达式，并把结果保存到变量或字段 index_dir。
    index_dir = root / "data" / "index"
    # 教学注释｜原第 104 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
    # SOURCE_DIRS 支持用分号配置多个目录，同时兼容旧版单目录变量。
    # 教学注释｜原第 105 行：计算右侧表达式，并把结果保存到变量或字段 configured_dirs。
    configured_dirs = os.getenv("SOURCE_DIRS", "").strip()
    # 教学注释｜原第 106 行：条件判断；表达式为真时执行下面缩进代码块。
    if configured_dirs:
        # 教学注释｜原第 107 行：计算右侧表达式，并把结果保存到变量或字段 external_dirs。
        external_dirs = tuple(
            # 教学注释｜原第 108 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            Path(item.strip()) for item in configured_dirs.split(";") if item.strip()
        # 教学注释｜原第 109 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
    # 教学注释｜原第 110 行：前面的条件不成立时继续判断这一条件。
    elif single_dir := os.getenv("SOURCE_DIR", "").strip():
        # 教学注释｜原第 111 行：计算右侧表达式，并把结果保存到变量或字段 external_dirs。
        external_dirs = (Path(single_dir),)
    # 教学注释｜原第 112 行：前面所有条件都不成立时执行这一分支。
    else:
        # 教学注释｜原第 113 行：计算右侧表达式，并把结果保存到变量或字段 external_dirs。
        external_dirs = (Path(r"D:\水务数据"),)
    # 教学注释｜原第 114 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
    # 保序去重，并始终把应用上传目录纳入扫描范围。
    # 教学注释｜原第 115 行：计算右侧表达式，并把结果保存到变量或字段 source_dirs。
    source_dirs = tuple(dict.fromkeys((*external_dirs, raw_dir)))

    # 教学注释｜原第 117 行：给变量 settings 赋值：配置对象，集中保存路径、模型名和检索参数。
    settings = Settings(
        # 教学注释｜原第 118 行：计算右侧表达式，并把结果保存到变量或字段 project_dir。
        project_dir=root,
        # 教学注释｜原第 119 行：计算右侧表达式，并把结果保存到变量或字段 raw_dir。
        raw_dir=raw_dir,
        # 教学注释｜原第 120 行：计算右侧表达式，并把结果保存到变量或字段 index_dir。
        index_dir=index_dir,
        # 教学注释｜原第 121 行：计算右侧表达式，并把结果保存到变量或字段 chunks_file。
        chunks_file=index_dir / "chunks.json",
        # 教学注释｜原第 122 行：计算右侧表达式，并把结果保存到变量或字段 embeddings_file。
        embeddings_file=index_dir / "embeddings.npy",
        # 教学注释｜原第 123 行：计算右侧表达式，并把结果保存到变量或字段 build_report_file。
        build_report_file=index_dir / "build_report.json",
        # 教学注释｜原第 124 行：计算右侧表达式，并把结果保存到变量或字段 source_dirs。
        source_dirs=source_dirs,
        # 教学注释｜原第 125 行：计算右侧表达式，并把结果保存到变量或字段 deepseek_api_key。
        deepseek_api_key=os.getenv("DEEPSEEK_API_KEY", "").strip(),
        # 教学注释｜原第 126 行：计算右侧表达式，并把结果保存到变量或字段 deepseek_base_url。
        deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com").strip(),
        # 教学注释｜原第 127 行：计算右侧表达式，并把结果保存到变量或字段 deepseek_model。
        deepseek_model=os.getenv("DEEPSEEK_MODEL", "deepseek-v4-flash").strip(),
        # 教学注释｜原第 128 行：计算右侧表达式，并把结果保存到变量或字段 embedding_model。
        embedding_model=os.getenv("EMBED_MODEL", "BAAI/bge-small-zh-v1.5").strip(),
        # 教学注释｜原第 129 行：计算右侧表达式，并把结果保存到变量或字段 top_k。
        top_k=_env_int("TOP_K", 6),
        # 教学注释｜原第 130 行：计算右侧表达式，并把结果保存到变量或字段 chunk_size。
        chunk_size=_env_int("CHUNK_SIZE", 450),
        # 教学注释｜原第 131 行：计算右侧表达式，并把结果保存到变量或字段 chunk_overlap。
        chunk_overlap=_env_int("CHUNK_OVERLAP", 80),
        # 教学注释｜原第 132 行：计算右侧表达式，并把结果保存到变量或字段 vector_weight。
        vector_weight=_env_float("VECTOR_WEIGHT", 0.75),
        # 教学注释｜原第 133 行：计算右侧表达式，并把结果保存到变量或字段 max_file_mb。
        max_file_mb=_env_int("MAX_FILE_MB", 100),
        # 教学注释｜原第 134 行：计算右侧表达式，并把结果保存到变量或字段 max_search_rounds。
        max_search_rounds=_env_int("MAX_SEARCH_ROUNDS", 2),
        # 教学注释｜原第 135 行：计算右侧表达式，并把结果保存到变量或字段 ocr_enabled。
        ocr_enabled=_env_bool("OCR_ENABLED", True),
        # 教学注释｜原第 136 行：计算右侧表达式，并把结果保存到变量或字段 ocr_max_pdf_pages。
        ocr_max_pdf_pages=_env_int("OCR_MAX_PDF_PAGES", 200),
    # 教学注释｜原第 137 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    )
    # 教学注释｜原第 138 行：这是 rag_core/settings.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    settings.validate()
    # 教学注释｜原第 139 行：结束当前函数，并把右侧结果返回给调用者。
    return settings
