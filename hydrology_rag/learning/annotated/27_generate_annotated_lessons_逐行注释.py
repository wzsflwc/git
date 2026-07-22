# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：tools/generate_annotated_lessons.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""根据正式源码生成逐行注释教学副本。

# 教学注释｜原第 3 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
正式源码保持整洁；教学副本输出到 learning/annotated，不参与程序运行。
# 教学注释｜原第 4 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""

# 教学注释｜原第 6 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 8 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import re
# 教学注释｜原第 9 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from pathlib import Path

# 教学注释｜原第 11 行：定义模块级常量；全大写是约定，表示运行中不应随意修改。
PROJECT_DIR = Path(__file__).resolve().parents[1]
# 教学注释｜原第 12 行：定义模块级常量；全大写是约定，表示运行中不应随意修改。
OUTPUT_DIR = PROJECT_DIR / "learning" / "annotated"

# 教学注释｜原第 14 行：定义模块级常量；全大写是约定，表示运行中不应随意修改。
LESSON_FILES = (
    # 教学注释｜原第 15 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("01_main_逐行注释.py", "main.py"),
    # 教学注释｜原第 16 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("02_models_逐行注释.py", "rag_core/models.py"),
    # 教学注释｜原第 17 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("03_errors_逐行注释.py", "rag_core/errors.py"),
    # 教学注释｜原第 18 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("04_settings_逐行注释.py", "rag_core/settings.py"),
    # 教学注释｜原第 19 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("05_chunking_逐行注释.py", "rag_core/chunking.py"),
    # 教学注释｜原第 20 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("06_ocr_逐行注释.py", "rag_core/ocr.py"),
    # 教学注释｜原第 21 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("07_loaders_逐行注释.py", "rag_core/loaders.py"),
    # 教学注释｜原第 22 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("08_embedding_逐行注释.py", "rag_core/embedding.py"),
    # 教学注释｜原第 23 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("09_storage_逐行注释.py", "rag_core/storage.py"),
    # 教学注释｜原第 24 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("10_indexer_逐行注释.py", "rag_core/indexer.py"),
    # 教学注释｜原第 25 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("11_retriever_逐行注释.py", "rag_core/retriever.py"),
    # 教学注释｜原第 26 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("12_generator_逐行注释.py", "rag_core/generator.py"),
    # 教学注释｜原第 27 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("13_knowledge_base_逐行注释.py", "rag_core/knowledge_base.py"),
    # 教学注释｜原第 28 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("14_service_逐行注释.py", "rag_core/service.py"),
    # 教学注释｜原第 29 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("15_cli_逐行注释.py", "rag_core/cli.py"),
    # 教学注释｜原第 30 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("16_app_逐行注释.py", "app.py"),
    # 教学注释｜原第 31 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("17_flow_page_逐行注释.py", "pages/1_流程全景.py"),
    # 教学注释｜原第 32 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("18_package_init_逐行注释.py", "rag_core/__init__.py"),
    # 教学注释｜原第 33 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("19_conftest_逐行注释.py", "tests/conftest.py"),
    # 教学注释｜原第 34 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("20_test_chunking_逐行注释.py", "tests/test_chunking.py"),
    # 教学注释｜原第 35 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("21_test_loaders_逐行注释.py", "tests/test_loaders.py"),
    # 教学注释｜原第 36 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("22_test_image_loading_逐行注释.py", "tests/test_image_loading.py"),
    # 教学注释｜原第 37 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("23_test_indexer_逐行注释.py", "tests/test_indexer.py"),
    # 教学注释｜原第 38 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("24_test_retriever_逐行注释.py", "tests/test_retriever.py"),
    # 教学注释｜原第 39 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("25_test_knowledge_base_逐行注释.py", "tests/test_knowledge_base.py"),
    # 教学注释｜原第 40 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    ("26_test_service_逐行注释.py", "tests/test_service.py"),
    # 教学注释｜原第 41 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    (
        # 教学注释｜原第 42 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        "27_generate_annotated_lessons_逐行注释.py",
        # 教学注释｜原第 43 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        "tools/generate_annotated_lessons.py",
    # 教学注释｜原第 44 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    ),
# 教学注释｜原第 45 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
)


# 教学注释｜原第 48 行：定义模块级常量；全大写是约定，表示运行中不应随意修改。
NAME_EXPLANATIONS = {
    # 教学注释｜原第 49 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    "settings": "配置对象，集中保存路径、模型名和检索参数",
    # 教学注释｜原第 50 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    "path": "当前处理的文件路径对象",
    # 教学注释｜原第 51 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    "text": "当前处理的文本字符串",
    # 教学注释｜原第 52 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    "parts": "用于收集文档逻辑部分的列表或元组",
    # 教学注释｜原第 53 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    "chunks": "用于收集知识库文本块的列表",
    # 教学注释｜原第 54 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    "warnings": "用于收集不阻断流程的提醒信息",
    # 教学注释｜原第 55 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    "results": "检索得到的结构化结果列表",
    # 教学注释｜原第 56 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    "embeddings": "知识库中所有文本块的向量矩阵",
    # 教学注释｜原第 57 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    "question": "用户输入的问题字符串",
    # 教学注释｜原第 58 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    "response": "外部模型或函数返回的响应对象",
    # 教学注释｜原第 59 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    "client": "调用外部 API 的客户端对象",
    # 教学注释｜原第 60 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    "payload": "准备保存或刚读取出的 JSON 主体数据",
    # 教学注释｜原第 61 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    "source_hash": "根据文件内容计算出的 SHA-256 指纹",
    # 教学注释｜原第 62 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    "locator": "页码、章节、幻灯片或工作表等来源位置",
    # 教学注释｜原第 63 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
    "logger": "当前模块使用的标准日志记录器",
# 教学注释｜原第 64 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
}


# 教学注释｜原第 67 行：定义函数 _function_name；缩进代码构成函数体，只有调用时才执行。
def _function_name(stripped: str) -> str:
    # 教学注释｜原第 68 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """从 def 或 async def 行中提取函数名。"""
    # 教学注释｜原第 69 行：使用结构化模式匹配，根据值的形状选择处理分支。
    match = re.match(r"(?:async\s+)?def\s+([A-Za-z_][A-Za-z0-9_]*)", stripped)
    # 教学注释｜原第 70 行：结束当前函数，并把右侧结果返回给调用者。
    return match.group(1) if match else "当前函数"


# 教学注释｜原第 73 行：定义函数 explain_line；缩进代码构成函数体，只有调用时才执行。
def explain_line(line: str, relative_path: str) -> str:
    # 教学注释｜原第 74 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """为一行 Python 源码生成紧邻它上方的教学说明。"""
    # 教学注释｜原第 75 行：计算右侧表达式，并把结果保存到变量或字段 stripped。
    stripped = line.strip()
    # 教学注释｜原第 76 行：计算右侧表达式，并把结果保存到变量或字段 indent。
    indent = len(line) - len(line.lstrip())

    # 教学注释｜原第 78 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("from __future__ import annotations"):
        # 教学注释｜原第 79 行：结束当前函数，并把右侧结果返回给调用者。
        return "推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。"
    # 教学注释｜原第 80 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("from ") and " import " in stripped:
        # 教学注释｜原第 81 行：结束当前函数，并把右侧结果返回给调用者。
        return "从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。"
    # 教学注释｜原第 82 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("import "):
        # 教学注释｜原第 83 行：结束当前函数，并把右侧结果返回给调用者。
        return "导入一个模块，后续通过模块名访问其函数、类或常量。"
    # 教学注释｜原第 84 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("@dataclass"):
        # 教学注释｜原第 85 行：结束当前函数，并把右侧结果返回给调用者。
        return "使用 dataclass 装饰器自动生成初始化等样板代码，并限制数据对象被随意修改。"
    # 教学注释｜原第 86 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("@classmethod"):
        # 教学注释｜原第 87 行：结束当前函数，并把右侧结果返回给调用者。
        return "把下一方法声明为类方法；第一个参数是类 cls，而不是实例 self。"
    # 教学注释｜原第 88 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("@property"):
        # 教学注释｜原第 89 行：结束当前函数，并把右侧结果返回给调用者。
        return "把下一方法包装成只读属性，调用时不需要写圆括号。"
    # 教学注释｜原第 90 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("@st.cache_resource"):
        # 教学注释｜原第 91 行：结束当前函数，并把右侧结果返回给调用者。
        return "缓存昂贵且可复用的资源，例如向量模型和 RAGService，避免每次页面重跑都加载。"
    # 教学注释｜原第 92 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("@pytest.fixture"):
        # 教学注释｜原第 93 行：结束当前函数，并把右侧结果返回给调用者。
        return "声明 pytest fixture，为多个测试提供可重复使用的临时准备数据。"
    # 教学注释｜原第 94 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("@"):
        # 教学注释｜原第 95 行：结束当前函数，并把右侧结果返回给调用者。
        return "这是装饰器，在不修改函数主体的前提下为下一对象增加行为。"
    # 教学注释｜原第 96 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("class "):
        # 教学注释｜原第 97 行：计算右侧表达式，并把结果保存到变量或字段 name。
        name = stripped.split()[1].split("(")[0].rstrip(":")
        # 教学注释｜原第 98 行：结束当前函数，并把右侧结果返回给调用者。
        return f"定义名为 {name} 的类，把相关数据和行为组织成可实例化的对象。"
    # 教学注释｜原第 99 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith(("def ", "async def ")):
        # 教学注释｜原第 100 行：结束当前函数，并把右侧结果返回给调用者。
        return f"定义函数 {_function_name(stripped)}；缩进代码构成函数体，只有调用时才执行。"
    # 教学注释｜原第 101 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("if __name__ =="):
        # 教学注释｜原第 102 行：结束当前函数，并把右侧结果返回给调用者。
        return "主入口保护：只有直接运行本文件时才执行下面代码，被 import 时不会自动启动。"
    # 教学注释｜原第 103 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("if "):
        # 教学注释｜原第 104 行：结束当前函数，并把右侧结果返回给调用者。
        return "条件判断；表达式为真时执行下面缩进代码块。"
    # 教学注释｜原第 105 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("elif "):
        # 教学注释｜原第 106 行：结束当前函数，并把右侧结果返回给调用者。
        return "前面的条件不成立时继续判断这一条件。"
    # 教学注释｜原第 107 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped == "else:":
        # 教学注释｜原第 108 行：结束当前函数，并把右侧结果返回给调用者。
        return "前面所有条件都不成立时执行这一分支。"
    # 教学注释｜原第 109 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped == "try:":
        # 教学注释｜原第 110 行：结束当前函数，并把右侧结果返回给调用者。
        return "开始可能失败的操作，异常会交给后面的 except 分支处理。"
    # 教学注释｜原第 111 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("except "):
        # 教学注释｜原第 112 行：结束当前函数，并把右侧结果返回给调用者。
        return "捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。"
    # 教学注释｜原第 113 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped == "finally:":
        # 教学注释｜原第 114 行：结束当前函数，并把右侧结果返回给调用者。
        return "无论前面成功还是失败都会执行，通常用于释放资源。"
    # 教学注释｜原第 115 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("for "):
        # 教学注释｜原第 116 行：结束当前函数，并把右侧结果返回给调用者。
        return "for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。"
    # 教学注释｜原第 117 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("while "):
        # 教学注释｜原第 118 行：结束当前函数，并把右侧结果返回给调用者。
        return "while 循环：只要条件为真就重复执行下面代码。"
    # 教学注释｜原第 119 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("with "):
        # 教学注释｜原第 120 行：结束当前函数，并把右侧结果返回给调用者。
        return "进入上下文管理器；离开代码块时自动关闭文件或释放资源。"
    # 教学注释｜原第 121 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("return ") or stripped == "return":
        # 教学注释｜原第 122 行：结束当前函数，并把右侧结果返回给调用者。
        return "结束当前函数，并把右侧结果返回给调用者。"
    # 教学注释｜原第 123 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("yield "):
        # 教学注释｜原第 124 行：结束当前函数，并把右侧结果返回给调用者。
        return "逐个产生结果并暂停函数，下一次迭代时从这里继续。"
    # 教学注释｜原第 125 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("raise "):
        # 教学注释｜原第 126 行：结束当前函数，并把右侧结果返回给调用者。
        return "主动抛出异常，阻止无效状态继续向后运行。"
    # 教学注释｜原第 127 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("assert "):
        # 教学注释｜原第 128 行：结束当前函数，并把右侧结果返回给调用者。
        return "测试断言：条件必须成立，否则该测试立即失败。"
    # 教学注释｜原第 129 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped == "continue":
        # 教学注释｜原第 130 行：结束当前函数，并把右侧结果返回给调用者。
        return "跳过本轮循环的剩余语句，直接处理下一个元素。"
    # 教学注释｜原第 131 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped == "break":
        # 教学注释｜原第 132 行：结束当前函数，并把右侧结果返回给调用者。
        return "立即结束当前循环。"
    # 教学注释｜原第 133 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped == "pass":
        # 教学注释｜原第 134 行：结束当前函数，并把右侧结果返回给调用者。
        return "空语句，占据语法位置但不执行任何操作。"
    # 教学注释｜原第 135 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("logger."):
        # 教学注释｜原第 136 行：结束当前函数，并把右侧结果返回给调用者。
        return "通过标准 logging 记录运行信息，由命令入口决定最终显示格式和级别。"
    # 教学注释｜原第 137 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("st.") or " st." in stripped:
        # 教学注释｜原第 138 行：结束当前函数，并把右侧结果返回给调用者。
        return "调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。"
    # 教学注释｜原第 139 行：条件判断；表达式为真时执行下面缩进代码块。
    if ".append(" in stripped:
        # 教学注释｜原第 140 行：结束当前函数，并把右侧结果返回给调用者。
        return "调用 list.append，把一个新元素追加到列表末尾。"
    # 教学注释｜原第 141 行：条件判断；表达式为真时执行下面缩进代码块。
    if ".extend(" in stripped:
        # 教学注释｜原第 142 行：结束当前函数，并把右侧结果返回给调用者。
        return "调用 list.extend，把一组元素逐个追加到现有列表。"
    # 教学注释｜原第 143 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith("#"):
        # 教学注释｜原第 144 行：结束当前函数，并把右侧结果返回给调用者。
        return "这是正式源码已有的说明性注释，Python 执行时会忽略。"
    # 教学注释｜原第 145 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith(('"""', "'''")):
        # 教学注释｜原第 146 行：结束当前函数，并把右侧结果返回给调用者。
        return "开始或结束文档字符串，用于解释模块、类或函数的目的。"
    # 教学注释｜原第 147 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped in {"(", ")", "[", "]", "{", "}", "},", "),", "],"}:
        # 教学注释｜原第 148 行：结束当前函数，并把右侧结果返回给调用者。
        return "这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。"
    # 教学注释｜原第 149 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith(("case ", "match ")):
        # 教学注释｜原第 150 行：结束当前函数，并把右侧结果返回给调用者。
        return "使用结构化模式匹配，根据值的形状选择处理分支。"
    # 教学注释｜原第 151 行：条件判断；表达式为真时执行下面缩进代码块。
    if "=" in stripped and not stripped.startswith(("==", ">=", "<=", "!=")):
        # 教学注释｜原第 152 行：计算右侧表达式，并把结果保存到变量或字段 left。
        left = stripped.split("=", 1)[0].strip().rstrip(":")
        # 教学注释｜原第 153 行：计算右侧表达式，并把结果保存到变量或字段 simple_name。
        simple_name = left.split(".")[-1].split(":")[0].strip()
        # 教学注释｜原第 154 行：条件判断；表达式为真时执行下面缩进代码块。
        if left.startswith("self."):
            # 教学注释｜原第 155 行：结束当前函数，并把右侧结果返回给调用者。
            return "把右侧值保存为当前对象的实例属性，供其他方法继续使用。"
        # 教学注释｜原第 156 行：条件判断；表达式为真时执行下面缩进代码块。
        if simple_name in NAME_EXPLANATIONS:
            # 教学注释｜原第 157 行：结束当前函数，并把右侧结果返回给调用者。
            return f"给变量 {simple_name} 赋值：{NAME_EXPLANATIONS[simple_name]}。"
        # 教学注释｜原第 158 行：条件判断；表达式为真时执行下面缩进代码块。
        if simple_name.isupper():
            # 教学注释｜原第 159 行：结束当前函数，并把右侧结果返回给调用者。
            return "定义模块级常量；全大写是约定，表示运行中不应随意修改。"
        # 教学注释｜原第 160 行：结束当前函数，并把右侧结果返回给调用者。
        return f"计算右侧表达式，并把结果保存到变量或字段 {left}。"
    # 教学注释｜原第 161 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith(('f"', "f'")):
        # 教学注释｜原第 162 行：结束当前函数，并把右侧结果返回给调用者。
        return "这是 f-string，会把花括号中的变量值插入最终字符串。"
    # 教学注释｜原第 163 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith(('"', "'")) and ":" in stripped:
        # 教学注释｜原第 164 行：结束当前函数，并把右侧结果返回给调用者。
        return "这是字典中的一个键值项，用固定字段名保存结构化数据。"
    # 教学注释｜原第 165 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith(('"', "'")):
        # 教学注释｜原第 166 行：结束当前函数，并把右侧结果返回给调用者。
        return "这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。"
    # 教学注释｜原第 167 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith(("self.", "super().")):
        # 教学注释｜原第 168 行：结束当前函数，并把右侧结果返回给调用者。
        return "调用当前对象或父类提供的方法/属性。"
    # 教学注释｜原第 169 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith(("print(", "input(")):
        # 教学注释｜原第 170 行：结束当前函数，并把右侧结果返回给调用者。
        return "进行命令行输入或输出，只属于 CLI 表现层。"
    # 教学注释｜原第 171 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.endswith(":"):
        # 教学注释｜原第 172 行：结束当前函数，并把右侧结果返回给调用者。
        return "这一行开启一个新的缩进代码块，下一行必须比它多缩进。"
    # 教学注释｜原第 173 行：条件判断；表达式为真时执行下面缩进代码块。
    if stripped.startswith(("}", "]", ")")):
        # 教学注释｜原第 174 行：结束当前函数，并把右侧结果返回给调用者。
        return "结束前面开始的字典、列表、元组或函数调用。"
    # 教学注释｜原第 175 行：结束当前函数，并把右侧结果返回给调用者。
    return (
        # 教学注释｜原第 176 行：这是 f-string，会把花括号中的变量值插入最终字符串。
        f"这是 {relative_path} 中当前语句的一部分；结合缩进（{indent} 个空格）"
        # 教学注释｜原第 177 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        "判断它所属的函数、条件或数据结构。"
    # 教学注释｜原第 178 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    )


# 教学注释｜原第 181 行：定义函数 annotate_file；缩进代码构成函数体，只有调用时才执行。
def annotate_file(source: Path, target: Path, relative_path: str) -> None:
    # 教学注释｜原第 182 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """为源码的每个非空行生成同缩进的教学注释副本。"""
    # 教学注释｜原第 183 行：计算右侧表达式，并把结果保存到变量或字段 source_lines。
    source_lines = source.read_text(encoding="utf-8").splitlines()
    # 教学注释｜原第 184 行：计算右侧表达式，并把结果保存到变量或字段 output。
    output = [
        # 教学注释｜原第 185 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        "# 本文件是自动生成的教学副本，不参与正式程序运行。",
        # 教学注释｜原第 186 行：这是 f-string，会把花括号中的变量值插入最终字符串。
        f"# 正式源码：{relative_path}",
        # 教学注释｜原第 187 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        "# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。",
        # 教学注释｜原第 188 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        "",
    # 教学注释｜原第 189 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    ]
    # 教学注释｜原第 190 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for line_number, line in enumerate(source_lines, start=1):
        # 教学注释｜原第 191 行：条件判断；表达式为真时执行下面缩进代码块。
        if not line.strip():
            # 教学注释｜原第 192 行：调用 list.append，把一个新元素追加到列表末尾。
            output.append("")
            # 教学注释｜原第 193 行：跳过本轮循环的剩余语句，直接处理下一个元素。
            continue
        # 教学注释｜原第 194 行：计算右侧表达式，并把结果保存到变量或字段 indentation。
        indentation = line[: len(line) - len(line.lstrip())]
        # 教学注释｜原第 195 行：计算右侧表达式，并把结果保存到变量或字段 explanation。
        explanation = explain_line(line, relative_path)
        # 教学注释｜原第 196 行：调用 list.append，把一个新元素追加到列表末尾。
        output.append(f"{indentation}# 教学注释｜原第 {line_number} 行：{explanation}")
        # 教学注释｜原第 197 行：调用 list.append，把一个新元素追加到列表末尾。
        output.append(line)
    # 教学注释｜原第 198 行：计算右侧表达式，并把结果保存到变量或字段 target.write_text("\n".join(output) + "\n", encoding。
    target.write_text("\n".join(output) + "\n", encoding="utf-8")


# 教学注释｜原第 201 行：定义函数 main；缩进代码构成函数体，只有调用时才执行。
def main() -> None:
    # 教学注释｜原第 202 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """清理过期副本并按清单重新生成全部教学文件。"""
    # 教学注释｜原第 203 行：计算右侧表达式，并把结果保存到变量或字段 OUTPUT_DIR.mkdir(parents。
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    # 教学注释｜原第 204 行：计算右侧表达式，并把结果保存到变量或字段 expected_names。
    expected_names = {output_name for output_name, _ in LESSON_FILES}
    # 教学注释｜原第 205 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for old_lesson in OUTPUT_DIR.glob("*.py"):
        # 教学注释｜原第 206 行：条件判断；表达式为真时执行下面缩进代码块。
        if old_lesson.name not in expected_names:
            # 教学注释｜原第 207 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            old_lesson.unlink()
    # 教学注释｜原第 208 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for output_name, relative_path in LESSON_FILES:
        # 教学注释｜原第 209 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        annotate_file(
            # 教学注释｜原第 210 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            PROJECT_DIR / relative_path,
            # 教学注释｜原第 211 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            OUTPUT_DIR / output_name,
            # 教学注释｜原第 212 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            relative_path,
        # 教学注释｜原第 213 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
        # 教学注释｜原第 214 行：进行命令行输入或输出，只属于 CLI 表现层。
        print(f"已生成：{output_name}")


# 教学注释｜原第 217 行：主入口保护：只有直接运行本文件时才执行下面代码，被 import 时不会自动启动。
if __name__ == "__main__":
    # 教学注释｜原第 218 行：这是 tools/generate_annotated_lessons.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    main()
