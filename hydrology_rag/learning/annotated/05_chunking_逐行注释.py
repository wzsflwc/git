# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：rag_core/chunking.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""纯文本切块算法。

# 教学注释｜原第 3 行：这是 rag_core/chunking.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
这是纯函数模块：没有网络、文件和模型依赖，最容易单元测试。
# 教学注释｜原第 4 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""

# 教学注释｜原第 6 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 8 行：定义模块级常量；全大写是约定，表示运行中不应随意修改。
BREAK_MARKS = ("\n\n", "。", "！", "？", "；", "\n", ". ", "; ")


# 教学注释｜原第 11 行：定义函数 split_long_text；缩进代码构成函数体，只有调用时才执行。
def split_long_text(text: str, chunk_size: int, overlap: int) -> list[str]:
    # 教学注释｜原第 12 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """按目标长度切分文本，并让相邻片段保留指定长度的重叠内容。"""
    # 教学注释｜原第 13 行：条件判断；表达式为真时执行下面缩进代码块。
    if chunk_size < 1:
        # 教学注释｜原第 14 行：主动抛出异常，阻止无效状态继续向后运行。
        raise ValueError("chunk_size 必须大于 0。")
    # 教学注释｜原第 15 行：条件判断；表达式为真时执行下面缩进代码块。
    if not 0 <= overlap < chunk_size:
        # 教学注释｜原第 16 行：主动抛出异常，阻止无效状态继续向后运行。
        raise ValueError("overlap 必须大于等于 0 且小于 chunk_size。")

    # 教学注释｜原第 18 行：给变量 text 赋值：当前处理的文本字符串。
    text = text.strip()
    # 教学注释｜原第 19 行：条件判断；表达式为真时执行下面缩进代码块。
    if not text:
        # 教学注释｜原第 20 行：结束当前函数，并把右侧结果返回给调用者。
        return []

    # 教学注释｜原第 22 行：给变量 chunks 赋值：用于收集知识库文本块的列表。
    chunks: list[str] = []
    # 教学注释｜原第 23 行：计算右侧表达式，并把结果保存到变量或字段 start。
    start = 0
    # 教学注释｜原第 24 行：while 循环：只要条件为真就重复执行下面代码。
    while start < len(text):
        # 教学注释｜原第 25 行：计算右侧表达式，并把结果保存到变量或字段 proposed_end。
        proposed_end = min(start + chunk_size, len(text))
        # 教学注释｜原第 26 行：计算右侧表达式，并把结果保存到变量或字段 end。
        end = proposed_end

        # 教学注释｜原第 28 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
        # 未到文本末尾时，优先在窗口后 40% 内寻找自然断句点。
        # 教学注释｜原第 29 行：条件判断；表达式为真时执行下面缩进代码块。
        if proposed_end < len(text):
            # 教学注释｜原第 30 行：计算右侧表达式，并把结果保存到变量或字段 window。
            window = text[start:proposed_end]
            # 教学注释｜原第 31 行：计算右侧表达式，并把结果保存到变量或字段 candidates。
            candidates = []
            # 教学注释｜原第 32 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
            for mark in BREAK_MARKS:
                # 教学注释｜原第 33 行：计算右侧表达式，并把结果保存到变量或字段 position。
                position = window.rfind(mark)
                # 教学注释｜原第 34 行：条件判断；表达式为真时执行下面缩进代码块。
                if position >= 0:
                    # 教学注释｜原第 35 行：调用 list.append，把一个新元素追加到列表末尾。
                    candidates.append(position + len(mark))
            # 教学注释｜原第 36 行：条件判断；表达式为真时执行下面缩进代码块。
            if candidates and max(candidates) >= int(chunk_size * 0.6):
                # 教学注释｜原第 37 行：计算右侧表达式，并把结果保存到变量或字段 end。
                end = start + max(candidates)

        # 教学注释｜原第 39 行：计算右侧表达式，并把结果保存到变量或字段 piece。
        piece = text[start:end].strip()
        # 教学注释｜原第 40 行：条件判断；表达式为真时执行下面缩进代码块。
        if piece:
            # 教学注释｜原第 41 行：调用 list.append，把一个新元素追加到列表末尾。
            chunks.append(piece)
        # 教学注释｜原第 42 行：条件判断；表达式为真时执行下面缩进代码块。
        if end >= len(text):
            # 教学注释｜原第 43 行：立即结束当前循环。
            break
        # 教学注释｜原第 44 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
        # 至少前进一个字符，避免极端参数或断句位置造成死循环。
        # 教学注释｜原第 45 行：计算右侧表达式，并把结果保存到变量或字段 start。
        start = max(end - overlap, start + 1)
    # 教学注释｜原第 46 行：结束当前函数，并把右侧结果返回给调用者。
    return chunks
