"""配置对象：把环境变量转换为有类型、可校验的 Python 数据。"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

from .errors import ConfigurationError


@dataclass(frozen=True, slots=True)
class Settings:
    """集中保存路径、模型、检索、切块和 OCR 等运行参数。"""

    project_dir: Path
    raw_dir: Path
    index_dir: Path
    chunks_file: Path
    embeddings_file: Path
    build_report_file: Path
    source_dirs: tuple[Path, ...]
    deepseek_api_key: str
    deepseek_base_url: str
    deepseek_model: str
    embedding_model: str
    top_k: int
    chunk_size: int
    chunk_overlap: int
    vector_weight: float
    max_file_mb: int
    max_search_rounds: int = 2
    ocr_enabled: bool = True
    ocr_max_pdf_pages: int = 200
    index_version: int = 3

    def validate(self) -> None:
        """校验所有具有范围约束的配置值。"""
        if self.chunk_size < 200:
            raise ConfigurationError("CHUNK_SIZE 不能小于 200。")
        if not 0 <= self.chunk_overlap < self.chunk_size:
            raise ConfigurationError("CHUNK_OVERLAP 必须大于等于 0 且小于 CHUNK_SIZE。")
        if not 0 <= self.vector_weight <= 1:
            raise ConfigurationError("VECTOR_WEIGHT 必须在 0 到 1 之间。")
        if self.top_k < 1:
            raise ConfigurationError("TOP_K 必须大于等于 1。")
        if self.max_file_mb < 1:
            raise ConfigurationError("MAX_FILE_MB 必须大于等于 1。")
        if not 1 <= self.max_search_rounds <= 3:
            raise ConfigurationError("MAX_SEARCH_ROUNDS 必须在 1 到 3 之间。")
        if self.ocr_max_pdf_pages < 1:
            raise ConfigurationError("OCR_MAX_PDF_PAGES 必须大于等于 1。")

    def ensure_directories(self) -> None:
        """创建运行必需的原始资料目录和索引目录。"""
        self.raw_dir.mkdir(parents=True, exist_ok=True)
        self.index_dir.mkdir(parents=True, exist_ok=True)

    def require_api_key(self) -> str:
        """返回有效的 DeepSeek Key；缺失时给出可操作的配置错误。"""
        key = self.deepseek_api_key.strip()
        if not key or key.startswith("请填写"):
            raise ConfigurationError("未检测到有效 DEEPSEEK_API_KEY。请在本机 .env 中填写新 Key。")
        return key


def _env_int(name: str, default: int) -> int:
    """读取整型环境变量，并把格式错误转换为项目配置异常。"""
    value = os.getenv(name, str(default))
    try:
        return int(value)
    except ValueError as error:
        raise ConfigurationError(f"{name} 必须是整数，当前值为 {value!r}。") from error


def _env_float(name: str, default: float) -> float:
    """读取浮点型环境变量，并提供统一的错误信息。"""
    value = os.getenv(name, str(default))
    try:
        return float(value)
    except ValueError as error:
        raise ConfigurationError(f"{name} 必须是数字，当前值为 {value!r}。") from error


def _env_bool(name: str, default: bool) -> bool:
    """读取常见真假字符串形式的布尔环境变量。"""
    value = os.getenv(name, "true" if default else "false").strip().lower()
    if value in {"1", "true", "yes", "on"}:
        return True
    if value in {"0", "false", "no", "off"}:
        return False
    raise ConfigurationError(f"{name} 必须是 true/false，当前值为 {value!r}。")


def load_settings(project_dir: Path | None = None) -> Settings:
    """加载项目 .env 与系统环境变量，构造并校验设置对象。"""
    root = project_dir or Path(__file__).resolve().parents[1]
    load_dotenv(root / ".env")

    raw_dir = root / "data" / "raw"
    index_dir = root / "data" / "index"
    # SOURCE_DIRS 支持用分号配置多个目录，同时兼容旧版单目录变量。
    configured_dirs = os.getenv("SOURCE_DIRS", "").strip()
    if configured_dirs:
        external_dirs = tuple(
            Path(item.strip()) for item in configured_dirs.split(";") if item.strip()
        )
    elif single_dir := os.getenv("SOURCE_DIR", "").strip():
        external_dirs = (Path(single_dir),)
    else:
        external_dirs = (Path(r"D:\水务数据"),)
    # 保序去重，并始终把应用上传目录纳入扫描范围。
    source_dirs = tuple(dict.fromkeys((*external_dirs, raw_dir)))

    settings = Settings(
        project_dir=root,
        raw_dir=raw_dir,
        index_dir=index_dir,
        chunks_file=index_dir / "chunks.json",
        embeddings_file=index_dir / "embeddings.npy",
        build_report_file=index_dir / "build_report.json",
        source_dirs=source_dirs,
        deepseek_api_key=os.getenv("DEEPSEEK_API_KEY", "").strip(),
        deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com").strip(),
        deepseek_model=os.getenv("DEEPSEEK_MODEL", "deepseek-v4-flash").strip(),
        embedding_model=os.getenv("EMBED_MODEL", "BAAI/bge-small-zh-v1.5").strip(),
        top_k=_env_int("TOP_K", 6),
        chunk_size=_env_int("CHUNK_SIZE", 450),
        chunk_overlap=_env_int("CHUNK_OVERLAP", 80),
        vector_weight=_env_float("VECTOR_WEIGHT", 0.75),
        max_file_mb=_env_int("MAX_FILE_MB", 100),
        max_search_rounds=_env_int("MAX_SEARCH_ROUNDS", 2),
        ocr_enabled=_env_bool("OCR_ENABLED", True),
        ocr_max_pdf_pages=_env_int("OCR_MAX_PDF_PAGES", 200),
    )
    settings.validate()
    return settings
