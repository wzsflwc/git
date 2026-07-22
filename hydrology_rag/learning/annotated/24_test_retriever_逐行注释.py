# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：tests/test_retriever.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""混合检索器端到端相关性测试。"""

# 教学注释｜原第 3 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 5 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from collections.abc import Sequence

# 教学注释｜原第 7 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import numpy as np

# 教学注释｜原第 9 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from rag_core.indexer import build_index
# 教学注释｜原第 10 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from rag_core.retriever import HybridRetriever
# 教学注释｜原第 11 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from rag_core.settings import Settings


# 教学注释｜原第 14 行：定义名为 FakeEmbedder 的类，把相关数据和行为组织成可实例化的对象。
class FakeEmbedder:
    # 教学注释｜原第 15 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """通过关键词生成确定向量的检索测试替身。"""

    # 教学注释｜原第 17 行：定义函数 encode；缩进代码构成函数体，只有调用时才执行。
    def encode(self, texts: Sequence[str]) -> np.ndarray:
        # 教学注释｜原第 18 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """返回可区分“降雨”和“蒸发”的归一化向量。"""
        # 教学注释｜原第 19 行：计算右侧表达式，并把结果保存到变量或字段 vectors。
        vectors = []
        # 教学注释｜原第 20 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
        for text in texts:
            # 教学注释｜原第 21 行：计算右侧表达式，并把结果保存到变量或字段 vector。
            vector = np.array(
                # 教学注释｜原第 22 行：这是 tests/test_retriever.py 中当前语句的一部分；结合缩进（16 个空格）判断它所属的函数、条件或数据结构。
                [float("降雨" in text), float("蒸发" in text), 0.1],
                # 教学注释｜原第 23 行：计算右侧表达式，并把结果保存到变量或字段 dtype。
                dtype=np.float32,
            # 教学注释｜原第 24 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
            # 教学注释｜原第 25 行：计算右侧表达式，并把结果保存到变量或字段 vector /。
            vector /= np.linalg.norm(vector)
            # 教学注释｜原第 26 行：调用 list.append，把一个新元素追加到列表末尾。
            vectors.append(vector)
        # 教学注释｜原第 27 行：结束当前函数，并把右侧结果返回给调用者。
        return np.vstack(vectors)


# 教学注释｜原第 30 行：定义函数 test_retriever_returns_relevant_document；缩进代码构成函数体，只有调用时才执行。
def test_retriever_returns_relevant_document(settings: Settings) -> None:
    # 教学注释｜原第 31 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """查询降雨时应把降雨资料排在蒸发资料之前。"""
    # 教学注释｜原第 32 行：计算右侧表达式，并把结果保存到变量或字段 (settings.raw_dir / "rain.txt").write_text("降雨会形成地表径流。", encoding。
    (settings.raw_dir / "rain.txt").write_text("降雨会形成地表径流。", encoding="utf-8")
    # 教学注释｜原第 33 行：计算右侧表达式，并把结果保存到变量或字段 (settings.raw_dir / "evaporation.txt").write_text("蒸发是水分损失过程。", encoding。
    (settings.raw_dir / "evaporation.txt").write_text("蒸发是水分损失过程。", encoding="utf-8")
    # 教学注释｜原第 34 行：计算右侧表达式，并把结果保存到变量或字段 embedder。
    embedder = FakeEmbedder()
    # 教学注释｜原第 35 行：计算右侧表达式，并把结果保存到变量或字段 build_index(settings, embedder。
    build_index(settings, embedder=embedder)

    # 教学注释｜原第 37 行：计算右侧表达式，并把结果保存到变量或字段 retriever。
    retriever = HybridRetriever(settings, embedder=embedder)
    # 教学注释｜原第 38 行：给变量 results 赋值：检索得到的结构化结果列表。
    results = retriever.search("降雨怎样形成径流", top_k=1)

    # 教学注释｜原第 40 行：测试断言：条件必须成立，否则该测试立即失败。
    assert len(results) == 1
    # 教学注释｜原第 41 行：测试断言：条件必须成立，否则该测试立即失败。
    assert results[0].chunk.source == "rain.txt"
