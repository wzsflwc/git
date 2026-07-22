"""跨模块传递的数据模型。

dataclass 比随意的 dict 更安全：字段名称、类型和默认值集中定义。
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True, slots=True)
class DocumentPart:
    locator: str
    text: str
    content_kind: str = "text"
    media_path: str = ""
    media_page: int | None = None


@dataclass(frozen=True, slots=True)
class LoadResult:
    parts: tuple[DocumentPart, ...]
    warnings: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class Chunk:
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
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Chunk:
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
    rank: int
    score: float
    vector_score: float
    keyword_score: float
    chunk: Chunk

    def to_dict(self) -> dict[str, Any]:
        return {
            "rank": self.rank,
            "score": self.score,
            "vector_score": self.vector_score,
            "keyword_score": self.keyword_score,
            "chunk": self.chunk.to_dict(),
        }


@dataclass(frozen=True, slots=True)
class BuildSummary:
    file_count: int
    chunk_count: int
    rebuilt_files: int
    reused_files: int
    warning_count: int


@dataclass(frozen=True, slots=True)
class RetrievalDecision:
    sufficient: bool
    reason: str
    next_query: str = ""


@dataclass(frozen=True, slots=True)
class RetrievalRound:
    number: int
    query: str
    result_count: int
    sufficient: bool
    reason: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class AnswerResult:
    answer: str
    sources: tuple[SearchResult, ...]
    rounds: tuple[RetrievalRound, ...]
    knowledge_base_sufficient: bool
