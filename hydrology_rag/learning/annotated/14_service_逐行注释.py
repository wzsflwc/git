# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：rag_core/service.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""应用服务层：编排检索循环、证据合并与最终回答。"""

# 教学注释｜原第 3 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 5 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from collections.abc import Sequence

# 教学注释｜原第 7 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .generator import DeepSeekGenerator
# 教学注释｜原第 8 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .models import AnswerResult, RetrievalRound, SearchResult
# 教学注释｜原第 9 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .retriever import HybridRetriever
# 教学注释｜原第 10 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .settings import Settings


# 教学注释｜原第 13 行：定义名为 RAGService 的类，把相关数据和行为组织成可实例化的对象。
class RAGService:
    # 教学注释｜原第 14 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """对界面与命令行暴露的 RAG 应用服务门面。"""

    # 教学注释｜原第 16 行：定义函数 __init__；缩进代码构成函数体，只有调用时才执行。
    def __init__(
        # 教学注释｜原第 17 行：这是 rag_core/service.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        self,
        # 教学注释｜原第 18 行：这是 rag_core/service.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        retriever: HybridRetriever,
        # 教学注释｜原第 19 行：这是 rag_core/service.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        generator: DeepSeekGenerator,
    # 教学注释｜原第 20 行：这一行开启一个新的缩进代码块，下一行必须比它多缩进。
    ) -> None:
        # 教学注释｜原第 21 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """注入检索器和生成器，便于测试时替换为轻量假对象。"""
        # 教学注释｜原第 22 行：把右侧值保存为当前对象的实例属性，供其他方法继续使用。
        self.retriever = retriever
        # 教学注释｜原第 23 行：把右侧值保存为当前对象的实例属性，供其他方法继续使用。
        self.generator = generator

    # 教学注释｜原第 25 行：把下一方法声明为类方法；第一个参数是类 cls，而不是实例 self。
    @classmethod
    # 教学注释｜原第 26 行：定义函数 create；缩进代码构成函数体，只有调用时才执行。
    def create(cls, settings: Settings) -> RAGService:
        # 教学注释｜原第 27 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """根据设置创建默认检索器与 DeepSeek 生成器。"""
        # 教学注释｜原第 28 行：结束当前函数，并把右侧结果返回给调用者。
        return cls(
            # 教学注释｜原第 29 行：计算右侧表达式，并把结果保存到变量或字段 retriever。
            retriever=HybridRetriever(settings),
            # 教学注释｜原第 30 行：计算右侧表达式，并把结果保存到变量或字段 generator。
            generator=DeepSeekGenerator(settings),
        # 教学注释｜原第 31 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )

    # 教学注释｜原第 33 行：把下一方法包装成只读属性，调用时不需要写圆括号。
    @property
    # 教学注释｜原第 34 行：定义函数 stats；缩进代码构成函数体，只有调用时才执行。
    def stats(self) -> dict[str, int | str]:
        # 教学注释｜原第 35 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """透传当前知识库的概要统计。"""
        # 教学注释｜原第 36 行：结束当前函数，并把右侧结果返回给调用者。
        return self.retriever.stats

    # 教学注释｜原第 38 行：把下一方法包装成只读属性，调用时不需要写圆括号。
    @property
    # 教学注释｜原第 39 行：定义函数 sources；缩进代码构成函数体，只有调用时才执行。
    def sources(self) -> list[dict]:
        # 教学注释｜原第 40 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """返回索引记录的来源文件元数据。"""
        # 教学注释｜原第 41 行：结束当前函数，并把右侧结果返回给调用者。
        return self.retriever.sources

    # 教学注释｜原第 43 行：把下一方法包装成只读属性，调用时不需要写圆括号。
    @property
    # 教学注释｜原第 44 行：定义函数 chunks；缩进代码构成函数体，只有调用时才执行。
    def chunks(self) -> list:
        # 教学注释｜原第 45 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """返回索引中的全部片段对象。"""
        # 教学注释｜原第 46 行：结束当前函数，并把右侧结果返回给调用者。
        return self.retriever.chunks

    # 教学注释｜原第 48 行：定义函数 search；缩进代码构成函数体，只有调用时才执行。
    def search(self, question: str, top_k: int | None = None) -> list[SearchResult]:
        # 教学注释｜原第 49 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """执行一次不调用大模型的本地检索。"""
        # 教学注释｜原第 50 行：结束当前函数，并把右侧结果返回给调用者。
        return self.retriever.search(question, top_k)

    # 教学注释｜原第 52 行：这是装饰器，在不修改函数主体的前提下为下一对象增加行为。
    @staticmethod
    # 教学注释｜原第 53 行：定义函数 _merge_results；缩进代码构成函数体，只有调用时才执行。
    def _merge_results(
        # 教学注释｜原第 54 行：这是 rag_core/service.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        accumulated: dict[str, SearchResult],
        # 教学注释｜原第 55 行：这是 rag_core/service.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        incoming: Sequence[SearchResult],
    # 教学注释｜原第 56 行：这一行开启一个新的缩进代码块，下一行必须比它多缩进。
    ) -> None:
        # 教学注释｜原第 57 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """按片段编号合并结果，同一片段只保留最高分版本。"""
        # 教学注释｜原第 58 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
        for result in incoming:
            # 教学注释｜原第 59 行：计算右侧表达式，并把结果保存到变量或字段 previous。
            previous = accumulated.get(result.chunk.id)
            # 教学注释｜原第 60 行：条件判断；表达式为真时执行下面缩进代码块。
            if previous is None or result.score > previous.score:
                # 教学注释｜原第 61 行：计算右侧表达式，并把结果保存到变量或字段 accumulated[result.chunk.id]。
                accumulated[result.chunk.id] = result

    # 教学注释｜原第 63 行：这是装饰器，在不修改函数主体的前提下为下一对象增加行为。
    @staticmethod
    # 教学注释｜原第 64 行：定义函数 _rank_results；缩进代码构成函数体，只有调用时才执行。
    def _rank_results(results: Sequence[SearchResult], limit: int) -> list[SearchResult]:
        # 教学注释｜原第 65 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """按综合得分截断结果，并重新生成连续引用排名。"""
        # 教学注释｜原第 66 行：计算右侧表达式，并把结果保存到变量或字段 ordered。
        ordered = sorted(results, key=lambda item: item.score, reverse=True)[:limit]
        # 教学注释｜原第 67 行：结束当前函数，并把右侧结果返回给调用者。
        return [
            # 教学注释｜原第 68 行：这是 rag_core/service.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            SearchResult(
                # 教学注释｜原第 69 行：计算右侧表达式，并把结果保存到变量或字段 rank。
                rank=rank,
                # 教学注释｜原第 70 行：计算右侧表达式，并把结果保存到变量或字段 score。
                score=item.score,
                # 教学注释｜原第 71 行：计算右侧表达式，并把结果保存到变量或字段 vector_score。
                vector_score=item.vector_score,
                # 教学注释｜原第 72 行：计算右侧表达式，并把结果保存到变量或字段 keyword_score。
                keyword_score=item.keyword_score,
                # 教学注释｜原第 73 行：计算右侧表达式，并把结果保存到变量或字段 chunk。
                chunk=item.chunk,
            # 教学注释｜原第 74 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
            # 教学注释｜原第 75 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
            for rank, item in enumerate(ordered, start=1)
        # 教学注释｜原第 76 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        ]

    # 教学注释｜原第 78 行：定义函数 answer_with_trace；缩进代码构成函数体，只有调用时才执行。
    def answer_with_trace(
        # 教学注释｜原第 79 行：这是 rag_core/service.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        self,
        # 教学注释｜原第 80 行：这是 rag_core/service.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        question: str,
        # 教学注释｜原第 81 行：计算右侧表达式，并把结果保存到变量或字段 top_k: int | None。
        top_k: int | None = None,
        # 教学注释｜原第 82 行：计算右侧表达式，并把结果保存到变量或字段 history: Sequence[dict[str, str]] | None。
        history: Sequence[dict[str, str]] | None = None,
    # 教学注释｜原第 83 行：这一行开启一个新的缩进代码块，下一行必须比它多缩进。
    ) -> AnswerResult:
        # 教学注释｜原第 84 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """运行至多配置轮数的检索—判断循环，并返回完整轨迹。"""
        # 教学注释｜原第 85 行：计算右侧表达式，并把结果保存到变量或字段 wanted。
        wanted = top_k or self.retriever.settings.top_k
        # 教学注释｜原第 86 行：计算右侧表达式，并把结果保存到变量或字段 query。
        query = question.strip()
        # 教学注释｜原第 87 行：计算右侧表达式，并把结果保存到变量或字段 accumulated: dict[str, SearchResult]。
        accumulated: dict[str, SearchResult] = {}
        # 教学注释｜原第 88 行：计算右侧表达式，并把结果保存到变量或字段 rounds: list[RetrievalRound]。
        rounds: list[RetrievalRound] = []
        # 教学注释｜原第 89 行：计算右侧表达式，并把结果保存到变量或字段 sufficient。
        sufficient = False

        # 教学注释｜原第 91 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
        # 每轮都合并旧证据，避免改写查询后丢失第一轮的有效片段。
        # 教学注释｜原第 92 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
        for round_number in range(1, self.retriever.settings.max_search_rounds + 1):
            # 教学注释｜原第 93 行：计算右侧表达式，并把结果保存到变量或字段 current。
            current = self.search(query, wanted)
            # 教学注释｜原第 94 行：调用当前对象或父类提供的方法/属性。
            self._merge_results(accumulated, current)
            # 教学注释｜原第 95 行：计算右侧表达式，并把结果保存到变量或字段 candidates。
            candidates = self._rank_results(list(accumulated.values()), wanted * 2)
            # 教学注释｜原第 96 行：计算右侧表达式，并把结果保存到变量或字段 decision。
            decision = self.generator.assess_retrieval(question, candidates, history)
            # 教学注释｜原第 97 行：调用 list.append，把一个新元素追加到列表末尾。
            rounds.append(
                # 教学注释｜原第 98 行：这是 rag_core/service.py 中当前语句的一部分；结合缩进（16 个空格）判断它所属的函数、条件或数据结构。
                RetrievalRound(
                    # 教学注释｜原第 99 行：计算右侧表达式，并把结果保存到变量或字段 number。
                    number=round_number,
                    # 教学注释｜原第 100 行：计算右侧表达式，并把结果保存到变量或字段 query。
                    query=query,
                    # 教学注释｜原第 101 行：计算右侧表达式，并把结果保存到变量或字段 result_count。
                    result_count=len(current),
                    # 教学注释｜原第 102 行：计算右侧表达式，并把结果保存到变量或字段 sufficient。
                    sufficient=decision.sufficient,
                    # 教学注释｜原第 103 行：计算右侧表达式，并把结果保存到变量或字段 reason。
                    reason=decision.reason,
                # 教学注释｜原第 104 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
                )
            # 教学注释｜原第 105 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
            # 教学注释｜原第 106 行：计算右侧表达式，并把结果保存到变量或字段 sufficient。
            sufficient = decision.sufficient
            # 教学注释｜原第 107 行：条件判断；表达式为真时执行下面缩进代码块。
            if sufficient or round_number >= self.retriever.settings.max_search_rounds:
                # 教学注释｜原第 108 行：立即结束当前循环。
                break
            # 教学注释｜原第 109 行：计算右侧表达式，并把结果保存到变量或字段 query。
            query = decision.next_query or question

        # 教学注释｜原第 111 行：计算右侧表达式，并把结果保存到变量或字段 sources。
        sources = self._rank_results(list(accumulated.values()), wanted * 2)
        # 教学注释｜原第 112 行：计算右侧表达式，并把结果保存到变量或字段 answer。
        answer = self.generator.answer(
            # 教学注释｜原第 113 行：这是 rag_core/service.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            question,
            # 教学注释｜原第 114 行：这是 rag_core/service.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            sources,
            # 教学注释｜原第 115 行：计算右侧表达式，并把结果保存到变量或字段 knowledge_base_sufficient。
            knowledge_base_sufficient=sufficient,
            # 教学注释｜原第 116 行：计算右侧表达式，并把结果保存到变量或字段 history。
            history=history,
        # 教学注释｜原第 117 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
        # 教学注释｜原第 118 行：结束当前函数，并把右侧结果返回给调用者。
        return AnswerResult(
            # 教学注释｜原第 119 行：计算右侧表达式，并把结果保存到变量或字段 answer。
            answer=answer,
            # 教学注释｜原第 120 行：计算右侧表达式，并把结果保存到变量或字段 sources。
            sources=tuple(sources),
            # 教学注释｜原第 121 行：计算右侧表达式，并把结果保存到变量或字段 rounds。
            rounds=tuple(rounds),
            # 教学注释｜原第 122 行：计算右侧表达式，并把结果保存到变量或字段 knowledge_base_sufficient。
            knowledge_base_sufficient=sufficient,
        # 教学注释｜原第 123 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )

    # 教学注释｜原第 125 行：定义函数 answer；缩进代码构成函数体，只有调用时才执行。
    def answer(
        # 教学注释｜原第 126 行：这是 rag_core/service.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        self,
        # 教学注释｜原第 127 行：这是 rag_core/service.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        question: str,
        # 教学注释｜原第 128 行：计算右侧表达式，并把结果保存到变量或字段 top_k: int | None。
        top_k: int | None = None,
    # 教学注释｜原第 129 行：这一行开启一个新的缩进代码块，下一行必须比它多缩进。
    ) -> tuple[str, list[SearchResult]]:
        # 教学注释｜原第 130 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """兼容简单调用方，仅返回答案文本和引用结果。"""
        # 教学注释｜原第 131 行：计算右侧表达式，并把结果保存到变量或字段 result。
        result = self.answer_with_trace(question, top_k)
        # 教学注释｜原第 132 行：结束当前函数，并把右侧结果返回给调用者。
        return result.answer, list(result.sources)
