# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：tests/test_service.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 3 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from dataclasses import dataclass

# 教学注释｜原第 5 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from rag_core.models import Chunk, RetrievalDecision, SearchResult
# 教学注释｜原第 6 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from rag_core.service import RAGService


# 教学注释｜原第 9 行：定义函数 make_result；缩进代码构成函数体，只有调用时才执行。
def make_result(chunk_id: str, rank: int = 1) -> SearchResult:
    # 教学注释｜原第 10 行：结束当前函数，并把右侧结果返回给调用者。
    return SearchResult(
        # 教学注释｜原第 11 行：计算右侧表达式，并把结果保存到变量或字段 rank。
        rank=rank,
        # 教学注释｜原第 12 行：计算右侧表达式，并把结果保存到变量或字段 score。
        score=1.0,
        # 教学注释｜原第 13 行：计算右侧表达式，并把结果保存到变量或字段 vector_score。
        vector_score=0.9,
        # 教学注释｜原第 14 行：计算右侧表达式，并把结果保存到变量或字段 keyword_score。
        keyword_score=0.8,
        # 教学注释｜原第 15 行：计算右侧表达式，并把结果保存到变量或字段 chunk。
        chunk=Chunk(
            # 教学注释｜原第 16 行：计算右侧表达式，并把结果保存到变量或字段 id。
            id=chunk_id,
            # 教学注释｜原第 17 行：计算右侧表达式，并把结果保存到变量或字段 source。
            source=f"{chunk_id}.txt",
            # 教学注释｜原第 18 行：计算右侧表达式，并把结果保存到变量或字段 source_path。
            source_path=f"/{chunk_id}.txt",
            # 教学注释｜原第 19 行：给变量 source_hash 赋值：根据文件内容计算出的 SHA-256 指纹。
            source_hash="hash",
            # 教学注释｜原第 20 行：计算右侧表达式，并把结果保存到变量或字段 file_type。
            file_type="txt",
            # 教学注释｜原第 21 行：给变量 locator 赋值：页码、章节、幻灯片或工作表等来源位置。
            locator="全文",
            # 教学注释｜原第 22 行：给变量 text 赋值：当前处理的文本字符串。
            text=f"片段 {chunk_id}",
        # 教学注释｜原第 23 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        ),
    # 教学注释｜原第 24 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    )


# 教学注释｜原第 27 行：使用 dataclass 装饰器自动生成初始化等样板代码，并限制数据对象被随意修改。
@dataclass
# 教学注释｜原第 28 行：定义名为 FakeSettings 的类，把相关数据和行为组织成可实例化的对象。
class FakeSettings:
    # 教学注释｜原第 29 行：计算右侧表达式，并把结果保存到变量或字段 top_k: int。
    top_k: int = 2
    # 教学注释｜原第 30 行：计算右侧表达式，并把结果保存到变量或字段 max_search_rounds: int。
    max_search_rounds: int = 2


# 教学注释｜原第 33 行：定义名为 FakeRetriever 的类，把相关数据和行为组织成可实例化的对象。
class FakeRetriever:
    # 教学注释｜原第 34 行：给变量 settings 赋值：配置对象，集中保存路径、模型名和检索参数。
    settings = FakeSettings()
    # 教学注释｜原第 35 行：计算右侧表达式，并把结果保存到变量或字段 sources: list[dict]。
    sources: list[dict] = []
    # 教学注释｜原第 36 行：给变量 chunks 赋值：用于收集知识库文本块的列表。
    chunks: list[Chunk] = []

    # 教学注释｜原第 38 行：定义函数 __init__；缩进代码构成函数体，只有调用时才执行。
    def __init__(self) -> None:
        # 教学注释｜原第 39 行：把右侧值保存为当前对象的实例属性，供其他方法继续使用。
        self.queries: list[str] = []

    # 教学注释｜原第 41 行：把下一方法包装成只读属性，调用时不需要写圆括号。
    @property
    # 教学注释｜原第 42 行：定义函数 stats；缩进代码构成函数体，只有调用时才执行。
    def stats(self) -> dict:
        # 教学注释｜原第 43 行：结束当前函数，并把右侧结果返回给调用者。
        return {"source_count": 0, "chunk_count": 0, "embedding_model": "fake"}

    # 教学注释｜原第 45 行：定义函数 search；缩进代码构成函数体，只有调用时才执行。
    def search(self, query: str, top_k: int | None = None) -> list[SearchResult]:
        # 教学注释｜原第 46 行：调用 list.append，把一个新元素追加到列表末尾。
        self.queries.append(query)
        # 教学注释｜原第 47 行：结束当前函数，并把右侧结果返回给调用者。
        return [make_result("first" if len(self.queries) == 1 else "second")]


# 教学注释｜原第 50 行：定义名为 FakeGenerator 的类，把相关数据和行为组织成可实例化的对象。
class FakeGenerator:
    # 教学注释｜原第 51 行：定义函数 __init__；缩进代码构成函数体，只有调用时才执行。
    def __init__(self) -> None:
        # 教学注释｜原第 52 行：把右侧值保存为当前对象的实例属性，供其他方法继续使用。
        self.decisions = [
            # 教学注释｜原第 53 行：这是 tests/test_service.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            RetrievalDecision(False, "缺少关键条件", "改写后的查询"),
            # 教学注释｜原第 54 行：这是 tests/test_service.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            RetrievalDecision(True, "证据已经覆盖", ""),
        # 教学注释｜原第 55 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        ]

    # 教学注释｜原第 57 行：定义函数 assess_retrieval；缩进代码构成函数体，只有调用时才执行。
    def assess_retrieval(self, question, results, history=None):
        # 教学注释｜原第 58 行：结束当前函数，并把右侧结果返回给调用者。
        return self.decisions.pop(0)

    # 教学注释｜原第 60 行：定义函数 answer；缩进代码构成函数体，只有调用时才执行。
    def answer(self, question, results, *, knowledge_base_sufficient, history=None):
        # 教学注释｜原第 61 行：测试断言：条件必须成立，否则该测试立即失败。
        assert knowledge_base_sufficient is True
        # 教学注释｜原第 62 行：结束当前函数，并把右侧结果返回给调用者。
        return "完成"


# 教学注释｜原第 65 行：定义函数 test_service_runs_second_search_when_first_round_is_insufficient；缩进代码构成函数体，只有调用时才执行。
def test_service_runs_second_search_when_first_round_is_insufficient() -> None:
    # 教学注释｜原第 66 行：计算右侧表达式，并把结果保存到变量或字段 retriever。
    retriever = FakeRetriever()
    # 教学注释｜原第 67 行：计算右侧表达式，并把结果保存到变量或字段 service。
    service = RAGService(retriever, FakeGenerator())  # type: ignore[arg-type]

    # 教学注释｜原第 69 行：计算右侧表达式，并把结果保存到变量或字段 result。
    result = service.answer_with_trace("原问题")

    # 教学注释｜原第 71 行：测试断言：条件必须成立，否则该测试立即失败。
    assert retriever.queries == ["原问题", "改写后的查询"]
    # 教学注释｜原第 72 行：测试断言：条件必须成立，否则该测试立即失败。
    assert len(result.rounds) == 2
    # 教学注释｜原第 73 行：测试断言：条件必须成立，否则该测试立即失败。
    assert {source.chunk.id for source in result.sources} == {"first", "second"}
    # 教学注释｜原第 74 行：测试断言：条件必须成立，否则该测试立即失败。
    assert result.knowledge_base_sufficient is True
