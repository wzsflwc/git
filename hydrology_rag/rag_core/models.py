"""跨模块传递的数据模型。

dataclass 比随意的 dict 更安全：字段名称、类型和默认值集中定义。
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True, slots=True)
class DocumentPart:
    """文档加载器提取出的一个带定位信息的内容单元。"""

    locator: str
    text: str
    content_kind: str = "text"
    media_path: str = ""
    media_page: int | None = None


@dataclass(frozen=True, slots=True)
class LoadResult:
    """单个文件的解析结果及解析过程中产生的非致命警告。"""

    parts: tuple[DocumentPart, ...]
    warnings: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class Chunk:
    """进入索引的最小文本片段及其来源元数据。"""

    id: str
    source: str
    source_path: str
    source_hash: str
    file_type: str
    locator: str
    text: str
    content_kind: str = "text"
    media_path: str = ""
    media_page: int | None = None

    def to_dict(self) -> dict[str, Any]:
        """转换为可写入 JSON 的普通字典。"""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Chunk:
        """从索引字典恢复对象，并兼容旧索引缺失的可选字段。"""
        return cls(
            id=str(data["id"]),
            source=str(data["source"]),
            source_path=str(data["source_path"]),
            source_hash=str(data.get("source_hash", "")),
            file_type=str(data.get("file_type", Path(data["source"]).suffix.lstrip("."))),
            locator=str(data.get("locator", "未标注")),
            text=str(data["text"]),
            content_kind=str(data.get("content_kind", "text")),
            media_path=str(data.get("media_path", "")),
            media_page=(int(data["media_page"]) if data.get("media_page") is not None else None),
        )


@dataclass(frozen=True, slots=True)
class SearchResult:
    """一个完成排序的检索结果及各路得分。"""

    rank: int
    score: float
    vector_score: float
    keyword_score: float
    chunk: Chunk

    def to_dict(self) -> dict[str, Any]:
        """转换为供界面展示或接口返回的嵌套字典。"""
        return {
            "rank": self.rank,
            "score": self.score,
            "vector_score": self.vector_score,
            "keyword_score": self.keyword_score,
            "chunk": self.chunk.to_dict(),
        }


@dataclass(frozen=True, slots=True)
class BuildSummary:
    """一次增量建库任务的数量统计。"""

    file_count: int
    chunk_count: int
    rebuilt_files: int
    reused_files: int
    warning_count: int


@dataclass(frozen=True, slots=True)
class RetrievalDecision:
    """大模型对当前证据是否足够的判断。"""

    sufficient: bool
    reason: str
    next_query: str = ""


@dataclass(frozen=True, slots=True)
class RetrievalRound:
    """一次检索及证据充分性判断的可追踪记录。"""

    number: int
    query: str
    result_count: int
    sufficient: bool
    reason: str

    def to_dict(self) -> dict[str, Any]:
        """转换为可序列化的普通字典。"""
        return asdict(self)


@dataclass(frozen=True, slots=True)
class AnswerResult:
    """最终答案、引用来源和多轮检索轨迹的组合结果。"""

    answer: str
    sources: tuple[SearchResult, ...]
    rounds: tuple[RetrievalRound, ...]
    knowledge_base_sufficient: bool
