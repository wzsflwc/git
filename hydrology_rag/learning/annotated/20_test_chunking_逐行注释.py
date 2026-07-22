# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：tests/test_chunking.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""纯文本切块算法的边界与重叠行为测试。"""

# 教学注释｜原第 3 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import pytest

# 教学注释｜原第 5 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from rag_core.chunking import split_long_text


# 教学注释｜原第 8 行：定义函数 test_empty_text_returns_empty_list；缩进代码构成函数体，只有调用时才执行。
def test_empty_text_returns_empty_list() -> None:
    # 教学注释｜原第 9 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """空白输入不应产生无意义片段。"""
    # 教学注释｜原第 10 行：测试断言：条件必须成立，否则该测试立即失败。
    assert split_long_text("   ", chunk_size=200, overlap=20) == []


# 教学注释｜原第 13 行：定义函数 test_long_text_is_split_and_overlapped；缩进代码构成函数体，只有调用时才执行。
def test_long_text_is_split_and_overlapped() -> None:
    # 教学注释｜原第 14 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """长文本应优先沿自然断句点切分且不超过目标长度。"""
    # 教学注释｜原第 15 行：给变量 text 赋值：当前处理的文本字符串。
    text = "甲" * 150 + "。" + "乙" * 150 + "。" + "丙" * 150
    # 教学注释｜原第 16 行：给变量 chunks 赋值：用于收集知识库文本块的列表。
    chunks = split_long_text(text, chunk_size=200, overlap=30)
    # 教学注释｜原第 17 行：测试断言：条件必须成立，否则该测试立即失败。
    assert len(chunks) >= 3
    # 教学注释｜原第 18 行：测试断言：条件必须成立，否则该测试立即失败。
    assert all(0 < len(chunk) <= 200 for chunk in chunks)


# 教学注释｜原第 21 行：定义函数 test_invalid_overlap_is_rejected；缩进代码构成函数体，只有调用时才执行。
def test_invalid_overlap_is_rejected() -> None:
    # 教学注释｜原第 22 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """重叠长度达到片段长度时应立即拒绝参数。"""
    # 教学注释｜原第 23 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
    with pytest.raises(ValueError):
        # 教学注释｜原第 24 行：计算右侧表达式，并把结果保存到变量或字段 split_long_text("内容", chunk_size。
        split_long_text("内容", chunk_size=100, overlap=100)
