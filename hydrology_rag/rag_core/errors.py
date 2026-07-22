"""项目自定义异常。

调用方可以捕获这些异常，而不必猜测底层库会抛出哪一种错误。
"""


class RAGError(Exception):
    """项目内可预期错误的基类。"""


class ConfigurationError(RAGError):
    """配置缺失或配置值不合法。"""


class DocumentLoadError(RAGError):
    """文档无法读取或解析。"""


class IndexErrorBase(RAGError):
    """索引缺失、损坏或版本不兼容。"""


class GenerationError(RAGError):
    """调用大语言模型生成答案失败。"""
