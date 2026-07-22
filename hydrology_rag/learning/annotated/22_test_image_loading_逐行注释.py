# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：tests/test_image_loading.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""图片 OCR 加载结果与原始媒体引用测试。"""

# 教学注释｜原第 3 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 5 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from pathlib import Path

# 教学注释｜原第 7 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from rag_core.loaders import load_document
# 教学注释｜原第 8 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from rag_core.ocr import OCRResult


# 教学注释｜原第 11 行：定义函数 test_image_ocr_keeps_original_media_reference；缩进代码构成函数体，只有调用时才执行。
def test_image_ocr_keeps_original_media_reference(monkeypatch, tmp_path: Path) -> None:
    # 教学注释｜原第 12 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """OCR 文本进入索引时仍应保留可供界面预览的原图路径。"""
    # 教学注释｜原第 13 行：给变量 path 赋值：当前处理的文件路径对象。
    path = tmp_path / "diagram.png"
    # 教学注释｜原第 14 行：这是 tests/test_image_loading.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    path.write_bytes(b"fake-image")
    # 教学注释｜原第 15 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
    # 用固定 OCR 结果隔离真实模型和图片解码依赖。
    # 教学注释｜原第 16 行：这是 tests/test_image_loading.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    monkeypatch.setattr(
        # 教学注释｜原第 17 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        "rag_core.loaders.ocr_image",
        # 教学注释｜原第 18 行：计算右侧表达式，并把结果保存到变量或字段 lambda _: OCRResult(text。
        lambda _: OCRResult(text="降雨 产流 汇流", line_count=3, average_score=0.96),
    # 教学注释｜原第 19 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    )

    # 教学注释｜原第 21 行：计算右侧表达式，并把结果保存到变量或字段 result。
    result = load_document(path)

    # 教学注释｜原第 23 行：测试断言：条件必须成立，否则该测试立即失败。
    assert result.parts[0].content_kind == "image_ocr"
    # 教学注释｜原第 24 行：测试断言：条件必须成立，否则该测试立即失败。
    assert result.parts[0].media_path == str(path.resolve())
    # 教学注释｜原第 25 行：测试断言：条件必须成立，否则该测试立即失败。
    assert "降雨" in result.parts[0].text
