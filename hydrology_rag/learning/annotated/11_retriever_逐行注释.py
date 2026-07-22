# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：rag_core/retriever.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""检索层：向量语义和关键词混合排序。"""

# 教学注释｜原第 3 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 5 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import re

# 教学注释｜原第 7 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import numpy as np

# 教学注释｜原第 9 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .embedding import Embedder, SentenceTransformerEmbedder
# 教学注释｜原第 10 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .errors import IndexErrorBase
# 教学注释｜原第 11 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .models import Chunk, SearchResult
# 教学注释｜原第 12 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .settings import Settings
# 教学注释｜原第 13 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .storage import load_index

# 教学注释｜原第 15 行：定义模块级常量；全大写是约定，表示运行中不应随意修改。
QUERY_PREFIX = "为这个句子生成表示以用于检索相关文章："
# 教学注释｜原第 16 行：定义模块级常量；全大写是约定，表示运行中不应随意修改。
ASCII_WORD_RE = re.compile(r"[a-zA-Z0-9_\.%-]+")
# 教学注释｜原第 17 行：定义模块级常量；全大写是约定，表示运行中不应随意修改。
CJK_RE = re.compile(r"[\u3400-\u9fff]+")


# 教学注释｜原第 20 行：定义函数 keyword_tokens；缩进代码构成函数体，只有调用时才执行。
def keyword_tokens(text: str) -> set[str]:
    # 教学注释｜原第 21 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """提取英文词、完整中文序列及中文二元词作为关键词集合。"""
    # 教学注释｜原第 22 行：计算右侧表达式，并把结果保存到变量或字段 lowered。
    lowered = text.lower()
    # 教学注释｜原第 23 行：计算右侧表达式，并把结果保存到变量或字段 tokens。
    tokens = set(ASCII_WORD_RE.findall(lowered))
    # 教学注释｜原第 24 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for sequence in CJK_RE.findall(lowered):
        # 教学注释｜原第 25 行：条件判断；表达式为真时执行下面缩进代码块。
        if len(sequence) == 1:
            # 教学注释｜原第 26 行：这是 rag_core/retriever.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            tokens.add(sequence)
        # 教学注释｜原第 27 行：前面所有条件都不成立时执行这一分支。
        else:
            # 教学注释｜原第 28 行：这是 rag_core/retriever.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            tokens.add(sequence)
            # 教学注释｜原第 29 行：这是 rag_core/retriever.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            tokens.update(sequence[index : index + 2] for index in range(len(sequence) - 1))
    # 教学注释｜原第 30 行：结束当前函数，并把右侧结果返回给调用者。
    return tokens


# 教学注释｜原第 33 行：定义函数 minmax；缩进代码构成函数体，只有调用时才执行。
def minmax(values: np.ndarray) -> np.ndarray:
    # 教学注释｜原第 34 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """把一维得分缩放到 0～1；常量数组直接归零。"""
    # 教学注释｜原第 35 行：计算右侧表达式，并把结果保存到变量或字段 minimum。
    minimum = float(values.min())
    # 教学注释｜原第 36 行：计算右侧表达式，并把结果保存到变量或字段 maximum。
    maximum = float(values.max())
    # 教学注释｜原第 37 行：条件判断；表达式为真时执行下面缩进代码块。
    if maximum - minimum < 1e-8:
        # 教学注释｜原第 38 行：结束当前函数，并把右侧结果返回给调用者。
        return np.zeros_like(values, dtype=np.float32)
    # 教学注释｜原第 39 行：结束当前函数，并把右侧结果返回给调用者。
    return ((values - minimum) / (maximum - minimum)).astype(np.float32)


# 教学注释｜原第 42 行：定义名为 HybridRetriever 的类，把相关数据和行为组织成可实例化的对象。
class HybridRetriever:
    # 教学注释｜原第 43 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """融合语义向量与关键词命中率的本地检索器。"""

    # 教学注释｜原第 45 行：定义函数 __init__；缩进代码构成函数体，只有调用时才执行。
    def __init__(self, settings: Settings, embedder: Embedder | None = None) -> None:
        # 教学注释｜原第 46 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """加载现有索引，并预计算每个片段的关键词集合。"""
        # 教学注释｜原第 47 行：计算右侧表达式，并把结果保存到变量或字段 payload, self._embeddings。
        payload, self._embeddings = load_index(settings)
        # 教学注释｜原第 48 行：条件判断；表达式为真时执行下面缩进代码块。
        if payload.get("embedding_model") != settings.embedding_model:
            # 教学注释｜原第 49 行：主动抛出异常，阻止无效状态继续向后运行。
            raise IndexErrorBase("当前向量模型与建库时不同，请重新建立索引。")
        # 教学注释｜原第 50 行：把右侧值保存为当前对象的实例属性，供其他方法继续使用。
        self.settings = settings
        # 教学注释｜原第 51 行：把右侧值保存为当前对象的实例属性，供其他方法继续使用。
        self.chunks = [Chunk.from_dict(item) for item in payload["chunks"]]
        # 教学注释｜原第 52 行：把右侧值保存为当前对象的实例属性，供其他方法继续使用。
        self.sources = list(payload.get("sources", []))
        # 教学注释｜原第 53 行：把右侧值保存为当前对象的实例属性，供其他方法继续使用。
        self._embedder = embedder or SentenceTransformerEmbedder(settings.embedding_model)
        # 教学注释｜原第 54 行：把右侧值保存为当前对象的实例属性，供其他方法继续使用。
        self._keyword_sets = [keyword_tokens(chunk.text) for chunk in self.chunks]

    # 教学注释｜原第 56 行：把下一方法包装成只读属性，调用时不需要写圆括号。
    @property
    # 教学注释｜原第 57 行：定义函数 stats；缩进代码构成函数体，只有调用时才执行。
    def stats(self) -> dict[str, int | str]:
        # 教学注释｜原第 58 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """返回知识库来源数、片段数和向量模型名称。"""
        # 教学注释｜原第 59 行：结束当前函数，并把右侧结果返回给调用者。
        return {
            # 教学注释｜原第 60 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
            "source_count": len(self.sources),
            # 教学注释｜原第 61 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
            "chunk_count": len(self.chunks),
            # 教学注释｜原第 62 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
            "embedding_model": self.settings.embedding_model,
        # 教学注释｜原第 63 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        }

    # 教学注释｜原第 65 行：定义函数 search；缩进代码构成函数体，只有调用时才执行。
    def search(self, question: str, top_k: int | None = None) -> list[SearchResult]:
        # 教学注释｜原第 66 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """检索问题并返回兼顾相关性与来源多样性的排序结果。"""
        # 教学注释｜原第 67 行：给变量 question 赋值：用户输入的问题字符串。
        question = question.strip()
        # 教学注释｜原第 68 行：条件判断；表达式为真时执行下面缩进代码块。
        if not question:
            # 教学注释｜原第 69 行：结束当前函数，并把右侧结果返回给调用者。
            return []

        # 教学注释｜原第 71 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
        # BGE 检索模型用查询前缀区分“问题”和普通文档文本。
        # 教学注释｜原第 72 行：计算右侧表达式，并把结果保存到变量或字段 query_vector。
        query_vector = self._embedder.encode([QUERY_PREFIX + question])[0]
        # 教学注释｜原第 73 行：计算右侧表达式，并把结果保存到变量或字段 raw_vector。
        raw_vector = self._embeddings @ query_vector.astype(np.float32)
        # 教学注释｜原第 74 行：计算右侧表达式，并把结果保存到变量或字段 query_keywords。
        query_keywords = keyword_tokens(question)
        # 教学注释｜原第 75 行：计算右侧表达式，并把结果保存到变量或字段 raw_keyword。
        raw_keyword = np.array(
            # 教学注释｜原第 76 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            [
                # 教学注释｜原第 77 行：这是 rag_core/retriever.py 中当前语句的一部分；结合缩进（16 个空格）判断它所属的函数、条件或数据结构。
                len(query_keywords & chunk_tokens) / max(1, len(query_keywords))
                # 教学注释｜原第 78 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
                for chunk_tokens in self._keyword_sets
            # 教学注释｜原第 79 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            ],
            # 教学注释｜原第 80 行：计算右侧表达式，并把结果保存到变量或字段 dtype。
            dtype=np.float32,
        # 教学注释｜原第 81 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
        # 教学注释｜原第 82 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
        # 两路分数先归一化再按配置权重融合，避免量纲差异主导排序。
        # 教学注释｜原第 83 行：计算右侧表达式，并把结果保存到变量或字段 final。
        final = self.settings.vector_weight * minmax(raw_vector) + (
            # 教学注释｜原第 84 行：这是 rag_core/retriever.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            1 - self.settings.vector_weight
        # 教学注释｜原第 85 行：结束前面开始的字典、列表、元组或函数调用。
        ) * minmax(raw_keyword)

        # 教学注释｜原第 87 行：计算右侧表达式，并把结果保存到变量或字段 wanted。
        wanted = min(max(1, top_k or self.settings.top_k), len(final))
        # 教学注释｜原第 88 行：计算右侧表达式，并把结果保存到变量或字段 pool_size。
        pool_size = min(max(wanted * 4, wanted), len(final))
        # 教学注释｜原第 89 行：计算右侧表达式，并把结果保存到变量或字段 pool。
        pool = np.argpartition(final, -pool_size)[-pool_size:]
        # 教学注释｜原第 90 行：计算右侧表达式，并把结果保存到变量或字段 ordered。
        ordered = pool[np.argsort(final[pool])[::-1]]

        # 教学注释｜原第 92 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
        # 第一遍限制同一文件定位最多出现两次，减少结果被单一段落占满。
        # 教学注释｜原第 93 行：计算右侧表达式，并把结果保存到变量或字段 selected: list[int]。
        selected: list[int] = []
        # 教学注释｜原第 94 行：计算右侧表达式，并把结果保存到变量或字段 locator_counts: dict[tuple[str, str], int]。
        locator_counts: dict[tuple[str, str], int] = {}
        # 教学注释｜原第 95 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
        for value in ordered:
            # 教学注释｜原第 96 行：计算右侧表达式，并把结果保存到变量或字段 index。
            index = int(value)
            # 教学注释｜原第 97 行：计算右侧表达式，并把结果保存到变量或字段 chunk。
            chunk = self.chunks[index]
            # 教学注释｜原第 98 行：计算右侧表达式，并把结果保存到变量或字段 key。
            key = (chunk.source_path, chunk.locator)
            # 教学注释｜原第 99 行：条件判断；表达式为真时执行下面缩进代码块。
            if locator_counts.get(key, 0) >= 2:
                # 教学注释｜原第 100 行：跳过本轮循环的剩余语句，直接处理下一个元素。
                continue
            # 教学注释｜原第 101 行：计算右侧表达式，并把结果保存到变量或字段 locator_counts[key]。
            locator_counts[key] = locator_counts.get(key, 0) + 1
            # 教学注释｜原第 102 行：调用 list.append，把一个新元素追加到列表末尾。
            selected.append(index)
            # 教学注释｜原第 103 行：条件判断；表达式为真时执行下面缩进代码块。
            if len(selected) == wanted:
                # 教学注释｜原第 104 行：立即结束当前循环。
                break

        # 教学注释｜原第 106 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
        # 若多样性约束导致数量不足，再用剩余高分结果补齐。
        # 教学注释｜原第 107 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
        for value in ordered:
            # 教学注释｜原第 108 行：计算右侧表达式，并把结果保存到变量或字段 index。
            index = int(value)
            # 教学注释｜原第 109 行：条件判断；表达式为真时执行下面缩进代码块。
            if len(selected) == wanted:
                # 教学注释｜原第 110 行：立即结束当前循环。
                break
            # 教学注释｜原第 111 行：条件判断；表达式为真时执行下面缩进代码块。
            if index not in selected:
                # 教学注释｜原第 112 行：调用 list.append，把一个新元素追加到列表末尾。
                selected.append(index)

        # 教学注释｜原第 114 行：结束当前函数，并把右侧结果返回给调用者。
        return [
            # 教学注释｜原第 115 行：这是 rag_core/retriever.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            SearchResult(
                # 教学注释｜原第 116 行：计算右侧表达式，并把结果保存到变量或字段 rank。
                rank=rank,
                # 教学注释｜原第 117 行：计算右侧表达式，并把结果保存到变量或字段 score。
                score=float(final[index]),
                # 教学注释｜原第 118 行：计算右侧表达式，并把结果保存到变量或字段 vector_score。
                vector_score=float(raw_vector[index]),
                # 教学注释｜原第 119 行：计算右侧表达式，并把结果保存到变量或字段 keyword_score。
                keyword_score=float(raw_keyword[index]),
                # 教学注释｜原第 120 行：计算右侧表达式，并把结果保存到变量或字段 chunk。
                chunk=self.chunks[index],
            # 教学注释｜原第 121 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
            # 教学注释｜原第 122 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
            for rank, index in enumerate(selected, start=1)
        # 教学注释｜原第 123 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        ]
