# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：tests/test_loaders.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from pathlib import Path

# 教学注释｜原第 3 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from rag_core.loaders import load_document


# 教学注释｜原第 6 行：定义函数 test_markdown_is_split_by_heading；缩进代码构成函数体，只有调用时才执行。
def test_markdown_is_split_by_heading(tmp_path: Path) -> None:
    # 教学注释｜原第 7 行：给变量 path 赋值：当前处理的文件路径对象。
    path = tmp_path / "sample.md"
    # 教学注释｜原第 8 行：计算右侧表达式，并把结果保存到变量或字段 path.write_text("# 第一章\n正文一\n## 第二节\n正文二", encoding。
    path.write_text("# 第一章\n正文一\n## 第二节\n正文二", encoding="utf-8")
    # 教学注释｜原第 9 行：计算右侧表达式，并把结果保存到变量或字段 result。
    result = load_document(path)
    # 教学注释｜原第 10 行：测试断言：条件必须成立，否则该测试立即失败。
    assert len(result.parts) == 2
    # 教学注释｜原第 11 行：测试断言：条件必须成立，否则该测试立即失败。
    assert "第一章" in result.parts[0].locator
    # 教学注释｜原第 12 行：测试断言：条件必须成立，否则该测试立即失败。
    assert "第二节" in result.parts[1].locator


# 教学注释｜原第 15 行：定义函数 test_csv_keeps_row_location；缩进代码构成函数体，只有调用时才执行。
def test_csv_keeps_row_location(tmp_path: Path) -> None:
    # 教学注释｜原第 16 行：给变量 path 赋值：当前处理的文件路径对象。
    path = tmp_path / "sample.csv"
    # 教学注释｜原第 17 行：计算右侧表达式，并把结果保存到变量或字段 path.write_text("name,value\nrainfall,10\nrunoff,6", encoding。
    path.write_text("name,value\nrainfall,10\nrunoff,6", encoding="utf-8")
    # 教学注释｜原第 18 行：计算右侧表达式，并把结果保存到变量或字段 result。
    result = load_document(path)
    # 教学注释｜原第 19 行：测试断言：条件必须成立，否则该测试立即失败。
    assert result.parts
    # 教学注释｜原第 20 行：测试断言：条件必须成立，否则该测试立即失败。
    assert "第 1" in result.parts[0].locator
    # 教学注释｜原第 21 行：测试断言：条件必须成立，否则该测试立即失败。
    assert "rainfall" in result.parts[0].text
