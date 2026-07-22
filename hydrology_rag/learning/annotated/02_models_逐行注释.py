# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：rag_core/models.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""跨模块传递的数据模型。

# 教学注释｜原第 3 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
dataclass 比随意的 dict 更安全：字段名称、类型和默认值集中定义。
# 教学注释｜原第 4 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""

# 教学注释｜原第 6 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 8 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from dataclasses import asdict, dataclass
# 教学注释｜原第 9 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from pathlib import Path
# 教学注释｜原第 10 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from typing import Any


# 教学注释｜原第 13 行：使用 dataclass 装饰器自动生成初始化等样板代码，并限制数据对象被随意修改。
@dataclass(frozen=True, slots=True)
# 教学注释｜原第 14 行：定义名为 DocumentPart 的类，把相关数据和行为组织成可实例化的对象。
class DocumentPart:
    # 教学注释｜原第 15 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """文档加载器提取出的一个带定位信息的内容单元。"""

    # 教学注释｜原第 17 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    locator: str
    # 教学注释｜原第 18 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    text: str
    # 教学注释｜原第 19 行：计算右侧表达式，并把结果保存到变量或字段 content_kind: str。
    content_kind: str = "text"
    # 教学注释｜原第 20 行：计算右侧表达式，并把结果保存到变量或字段 media_path: str。
    media_path: str = ""
    # 教学注释｜原第 21 行：计算右侧表达式，并把结果保存到变量或字段 media_page: int | None。
    media_page: int | None = None


# 教学注释｜原第 24 行：使用 dataclass 装饰器自动生成初始化等样板代码，并限制数据对象被随意修改。
@dataclass(frozen=True, slots=True)
# 教学注释｜原第 25 行：定义名为 LoadResult 的类，把相关数据和行为组织成可实例化的对象。
class LoadResult:
    # 教学注释｜原第 26 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """单个文件的解析结果及解析过程中产生的非致命警告。"""

    # 教学注释｜原第 28 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    parts: tuple[DocumentPart, ...]
    # 教学注释｜原第 29 行：计算右侧表达式，并把结果保存到变量或字段 warnings: tuple[str, ...]。
    warnings: tuple[str, ...] = ()


# 教学注释｜原第 32 行：使用 dataclass 装饰器自动生成初始化等样板代码，并限制数据对象被随意修改。
@dataclass(frozen=True, slots=True)
# 教学注释｜原第 33 行：定义名为 Chunk 的类，把相关数据和行为组织成可实例化的对象。
class Chunk:
    # 教学注释｜原第 34 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """进入索引的最小文本片段及其来源元数据。"""

    # 教学注释｜原第 36 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    id: str
    # 教学注释｜原第 37 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    source: str
    # 教学注释｜原第 38 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    source_path: str
    # 教学注释｜原第 39 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    source_hash: str
    # 教学注释｜原第 40 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    file_type: str
    # 教学注释｜原第 41 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    locator: str
    # 教学注释｜原第 42 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    text: str
    # 教学注释｜原第 43 行：计算右侧表达式，并把结果保存到变量或字段 content_kind: str。
    content_kind: str = "text"
    # 教学注释｜原第 44 行：计算右侧表达式，并把结果保存到变量或字段 media_path: str。
    media_path: str = ""
    # 教学注释｜原第 45 行：计算右侧表达式，并把结果保存到变量或字段 media_page: int | None。
    media_page: int | None = None

    # 教学注释｜原第 47 行：定义函数 to_dict；缩进代码构成函数体，只有调用时才执行。
    def to_dict(self) -> dict[str, Any]:
        # 教学注释｜原第 48 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """转换为可写入 JSON 的普通字典。"""
        # 教学注释｜原第 49 行：结束当前函数，并把右侧结果返回给调用者。
        return asdict(self)

    # 教学注释｜原第 51 行：把下一方法声明为类方法；第一个参数是类 cls，而不是实例 self。
    @classmethod
    # 教学注释｜原第 52 行：定义函数 from_dict；缩进代码构成函数体，只有调用时才执行。
    def from_dict(cls, data: dict[str, Any]) -> Chunk:
        # 教学注释｜原第 53 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """从索引字典恢复对象，并兼容旧索引缺失的可选字段。"""
        # 教学注释｜原第 54 行：结束当前函数，并把右侧结果返回给调用者。
        return cls(
            # 教学注释｜原第 55 行：计算右侧表达式，并把结果保存到变量或字段 id。
            id=str(data["id"]),
            # 教学注释｜原第 56 行：计算右侧表达式，并把结果保存到变量或字段 source。
            source=str(data["source"]),
            # 教学注释｜原第 57 行：计算右侧表达式，并把结果保存到变量或字段 source_path。
            source_path=str(data["source_path"]),
            # 教学注释｜原第 58 行：给变量 source_hash 赋值：根据文件内容计算出的 SHA-256 指纹。
            source_hash=str(data.get("source_hash", "")),
            # 教学注释｜原第 59 行：计算右侧表达式，并把结果保存到变量或字段 file_type。
            file_type=str(data.get("file_type", Path(data["source"]).suffix.lstrip("."))),
            # 教学注释｜原第 60 行：给变量 locator 赋值：页码、章节、幻灯片或工作表等来源位置。
            locator=str(data.get("locator", "未标注")),
            # 教学注释｜原第 61 行：给变量 text 赋值：当前处理的文本字符串。
            text=str(data["text"]),
            # 教学注释｜原第 62 行：计算右侧表达式，并把结果保存到变量或字段 content_kind。
            content_kind=str(data.get("content_kind", "text")),
            # 教学注释｜原第 63 行：计算右侧表达式，并把结果保存到变量或字段 media_path。
            media_path=str(data.get("media_path", "")),
            # 教学注释｜原第 64 行：计算右侧表达式，并把结果保存到变量或字段 media_page。
            media_page=(int(data["media_page"]) if data.get("media_page") is not None else None),
        # 教学注释｜原第 65 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )


# 教学注释｜原第 68 行：使用 dataclass 装饰器自动生成初始化等样板代码，并限制数据对象被随意修改。
@dataclass(frozen=True, slots=True)
# 教学注释｜原第 69 行：定义名为 SearchResult 的类，把相关数据和行为组织成可实例化的对象。
class SearchResult:
    # 教学注释｜原第 70 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """一个完成排序的检索结果及各路得分。"""

    # 教学注释｜原第 72 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    rank: int
    # 教学注释｜原第 73 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    score: float
    # 教学注释｜原第 74 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    vector_score: float
    # 教学注释｜原第 75 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    keyword_score: float
    # 教学注释｜原第 76 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    chunk: Chunk

    # 教学注释｜原第 78 行：定义函数 to_dict；缩进代码构成函数体，只有调用时才执行。
    def to_dict(self) -> dict[str, Any]:
        # 教学注释｜原第 79 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """转换为供界面展示或接口返回的嵌套字典。"""
        # 教学注释｜原第 80 行：结束当前函数，并把右侧结果返回给调用者。
        return {
            # 教学注释｜原第 81 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
            "rank": self.rank,
            # 教学注释｜原第 82 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
            "score": self.score,
            # 教学注释｜原第 83 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
            "vector_score": self.vector_score,
            # 教学注释｜原第 84 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
            "keyword_score": self.keyword_score,
            # 教学注释｜原第 85 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
            "chunk": self.chunk.to_dict(),
        # 教学注释｜原第 86 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        }


# 教学注释｜原第 89 行：使用 dataclass 装饰器自动生成初始化等样板代码，并限制数据对象被随意修改。
@dataclass(frozen=True, slots=True)
# 教学注释｜原第 90 行：定义名为 BuildSummary 的类，把相关数据和行为组织成可实例化的对象。
class BuildSummary:
    # 教学注释｜原第 91 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """一次增量建库任务的数量统计。"""

    # 教学注释｜原第 93 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    file_count: int
    # 教学注释｜原第 94 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    chunk_count: int
    # 教学注释｜原第 95 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    rebuilt_files: int
    # 教学注释｜原第 96 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    reused_files: int
    # 教学注释｜原第 97 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    warning_count: int


# 教学注释｜原第 100 行：使用 dataclass 装饰器自动生成初始化等样板代码，并限制数据对象被随意修改。
@dataclass(frozen=True, slots=True)
# 教学注释｜原第 101 行：定义名为 RetrievalDecision 的类，把相关数据和行为组织成可实例化的对象。
class RetrievalDecision:
    # 教学注释｜原第 102 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """大模型对当前证据是否足够的判断。"""

    # 教学注释｜原第 104 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    sufficient: bool
    # 教学注释｜原第 105 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    reason: str
    # 教学注释｜原第 106 行：计算右侧表达式，并把结果保存到变量或字段 next_query: str。
    next_query: str = ""


# 教学注释｜原第 109 行：使用 dataclass 装饰器自动生成初始化等样板代码，并限制数据对象被随意修改。
@dataclass(frozen=True, slots=True)
# 教学注释｜原第 110 行：定义名为 RetrievalRound 的类，把相关数据和行为组织成可实例化的对象。
class RetrievalRound:
    # 教学注释｜原第 111 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """一次检索及证据充分性判断的可追踪记录。"""

    # 教学注释｜原第 113 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    number: int
    # 教学注释｜原第 114 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    query: str
    # 教学注释｜原第 115 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    result_count: int
    # 教学注释｜原第 116 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    sufficient: bool
    # 教学注释｜原第 117 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    reason: str

    # 教学注释｜原第 119 行：定义函数 to_dict；缩进代码构成函数体，只有调用时才执行。
    def to_dict(self) -> dict[str, Any]:
        # 教学注释｜原第 120 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """转换为可序列化的普通字典。"""
        # 教学注释｜原第 121 行：结束当前函数，并把右侧结果返回给调用者。
        return asdict(self)


# 教学注释｜原第 124 行：使用 dataclass 装饰器自动生成初始化等样板代码，并限制数据对象被随意修改。
@dataclass(frozen=True, slots=True)
# 教学注释｜原第 125 行：定义名为 AnswerResult 的类，把相关数据和行为组织成可实例化的对象。
class AnswerResult:
    # 教学注释｜原第 126 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """最终答案、引用来源和多轮检索轨迹的组合结果。"""

    # 教学注释｜原第 128 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    answer: str
    # 教学注释｜原第 129 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    sources: tuple[SearchResult, ...]
    # 教学注释｜原第 130 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    rounds: tuple[RetrievalRound, ...]
    # 教学注释｜原第 131 行：这是 rag_core/models.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    knowledge_base_sufficient: bool
