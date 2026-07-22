# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：rag_core/embedding.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""Embedding 抽象与默认实现。"""

# 教学注释｜原第 3 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 5 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from collections.abc import Sequence
# 教学注释｜原第 6 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from typing import Protocol

# 教学注释｜原第 8 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import numpy as np


# 教学注释｜原第 11 行：定义名为 Embedder 的类，把相关数据和行为组织成可实例化的对象。
class Embedder(Protocol):
    # 教学注释｜原第 12 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """任何满足 encode 接口的对象都可以替换默认向量模型。"""

    # 教学注释｜原第 14 行：定义函数 encode；缩进代码构成函数体，只有调用时才执行。
    def encode(self, texts: Sequence[str]) -> np.ndarray:
        # 教学注释｜原第 15 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """把一批文本编码为二维浮点向量数组。"""
        # 教学注释｜原第 16 行：这是 rag_core/embedding.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        ...


# 教学注释｜原第 19 行：定义名为 SentenceTransformerEmbedder 的类，把相关数据和行为组织成可实例化的对象。
class SentenceTransformerEmbedder:
    # 教学注释｜原第 20 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """基于 Sentence Transformers 的默认文本向量编码器。"""

    # 教学注释｜原第 22 行：定义函数 __init__；缩进代码构成函数体，只有调用时才执行。
    def __init__(self, model_name: str) -> None:
        # 教学注释｜原第 23 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """延迟导入并加载指定名称的本地向量模型。"""
        # 教学注释｜原第 24 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
        try:
            # 教学注释｜原第 25 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
            from sentence_transformers import SentenceTransformer
        # 教学注释｜原第 26 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
        except ImportError as error:
            # 教学注释｜原第 27 行：主动抛出异常，阻止无效状态继续向后运行。
            raise RuntimeError("缺少 sentence-transformers，请先运行 pip install -e .") from error
        # 教学注释｜原第 28 行：把右侧值保存为当前对象的实例属性，供其他方法继续使用。
        self._model = SentenceTransformer(model_name)

    # 教学注释｜原第 30 行：定义函数 encode；缩进代码构成函数体，只有调用时才执行。
    def encode(self, texts: Sequence[str]) -> np.ndarray:
        # 教学注释｜原第 31 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """批量生成经过归一化、适合余弦相似度计算的向量。"""
        # 教学注释｜原第 32 行：结束当前函数，并把右侧结果返回给调用者。
        return self._model.encode(
            # 教学注释｜原第 33 行：这是 rag_core/embedding.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            list(texts),
            # 教学注释｜原第 34 行：计算右侧表达式，并把结果保存到变量或字段 batch_size。
            batch_size=32,
            # 教学注释｜原第 35 行：计算右侧表达式，并把结果保存到变量或字段 show_progress_bar。
            show_progress_bar=len(texts) > 1,
            # 教学注释｜原第 36 行：计算右侧表达式，并把结果保存到变量或字段 normalize_embeddings。
            normalize_embeddings=True,
            # 教学注释｜原第 37 行：计算右侧表达式，并把结果保存到变量或字段 convert_to_numpy。
            convert_to_numpy=True,
        # 教学注释｜原第 38 行：结束前面开始的字典、列表、元组或函数调用。
        ).astype(np.float32)
