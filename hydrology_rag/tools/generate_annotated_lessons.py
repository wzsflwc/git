"""根据正式源码生成逐行注释教学副本。

正式源码保持整洁；教学副本输出到 learning/annotated，不参与程序运行。
"""

from __future__ import annotations

import re
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_DIR / "learning" / "annotated"

LESSON_FILES = (
    ("01_main_逐行注释.py", "main.py"),
    ("02_models_逐行注释.py", "rag_core/models.py"),
    ("03_errors_逐行注释.py", "rag_core/errors.py"),
    ("04_settings_逐行注释.py", "rag_core/settings.py"),
    ("05_chunking_逐行注释.py", "rag_core/chunking.py"),
    ("06_ocr_逐行注释.py", "rag_core/ocr.py"),
    ("07_loaders_逐行注释.py", "rag_core/loaders.py"),
    ("08_embedding_逐行注释.py", "rag_core/embedding.py"),
    ("09_storage_逐行注释.py", "rag_core/storage.py"),
    ("10_indexer_逐行注释.py", "rag_core/indexer.py"),
    ("11_retriever_逐行注释.py", "rag_core/retriever.py"),
    ("12_generator_逐行注释.py", "rag_core/generator.py"),
    ("13_knowledge_base_逐行注释.py", "rag_core/knowledge_base.py"),
    ("14_service_逐行注释.py", "rag_core/service.py"),
    ("15_cli_逐行注释.py", "rag_core/cli.py"),
    ("16_app_逐行注释.py", "app.py"),
    ("17_flow_page_逐行注释.py", "pages/1_流程全景.py"),
    ("18_package_init_逐行注释.py", "rag_core/__init__.py"),
    ("19_conftest_逐行注释.py", "tests/conftest.py"),
    ("20_test_chunking_逐行注释.py", "tests/test_chunking.py"),
    ("21_test_loaders_逐行注释.py", "tests/test_loaders.py"),
    ("22_test_image_loading_逐行注释.py", "tests/test_image_loading.py"),
    ("23_test_indexer_逐行注释.py", "tests/test_indexer.py"),
    ("24_test_retriever_逐行注释.py", "tests/test_retriever.py"),
    ("25_test_knowledge_base_逐行注释.py", "tests/test_knowledge_base.py"),
    ("26_test_service_逐行注释.py", "tests/test_service.py"),
    (
        "27_generate_annotated_lessons_逐行注释.py",
        "tools/generate_annotated_lessons.py",
    ),
)


NAME_EXPLANATIONS = {
    "settings": "配置对象，集中保存路径、模型名和检索参数",
    "path": "当前处理的文件路径对象",
    "text": "当前处理的文本字符串",
    "parts": "用于收集文档逻辑部分的列表或元组",
    "chunks": "用于收集知识库文本块的列表",
    "warnings": "用于收集不阻断流程的提醒信息",
    "results": "检索得到的结构化结果列表",
    "embeddings": "知识库中所有文本块的向量矩阵",
    "question": "用户输入的问题字符串",
    "response": "外部模型或函数返回的响应对象",
    "client": "调用外部 API 的客户端对象",
    "payload": "准备保存或刚读取出的 JSON 主体数据",
    "source_hash": "根据文件内容计算出的 SHA-256 指纹",
    "locator": "页码、章节、幻灯片或工作表等来源位置",
    "logger": "当前模块使用的标准日志记录器",
}


def _function_name(stripped: str) -> str:
    """从 def 或 async def 行中提取函数名。"""
    match = re.match(r"(?:async\s+)?def\s+([A-Za-z_][A-Za-z0-9_]*)", stripped)
    return match.group(1) if match else "当前函数"


def explain_line(line: str, relative_path: str) -> str:
    """为一行 Python 源码生成紧邻它上方的教学说明。"""
    stripped = line.strip()
    indent = len(line) - len(line.lstrip())

    if stripped.startswith("from __future__ import annotations"):
        return "推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。"
    if stripped.startswith("from ") and " import " in stripped:
        return "从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。"
    if stripped.startswith("import "):
        return "导入一个模块，后续通过模块名访问其函数、类或常量。"
    if stripped.startswith("@dataclass"):
        return "使用 dataclass 装饰器自动生成初始化等样板代码，并限制数据对象被随意修改。"
    if stripped.startswith("@classmethod"):
        return "把下一方法声明为类方法；第一个参数是类 cls，而不是实例 self。"
    if stripped.startswith("@property"):
        return "把下一方法包装成只读属性，调用时不需要写圆括号。"
    if stripped.startswith("@st.cache_resource"):
        return "缓存昂贵且可复用的资源，例如向量模型和 RAGService，避免每次页面重跑都加载。"
    if stripped.startswith("@pytest.fixture"):
        return "声明 pytest fixture，为多个测试提供可重复使用的临时准备数据。"
    if stripped.startswith("@"):
        return "这是装饰器，在不修改函数主体的前提下为下一对象增加行为。"
    if stripped.startswith("class "):
        name = stripped.split()[1].split("(")[0].rstrip(":")
        return f"定义名为 {name} 的类，把相关数据和行为组织成可实例化的对象。"
    if stripped.startswith(("def ", "async def ")):
        return f"定义函数 {_function_name(stripped)}；缩进代码构成函数体，只有调用时才执行。"
    if stripped.startswith("if __name__ =="):
        return "主入口保护：只有直接运行本文件时才执行下面代码，被 import 时不会自动启动。"
    if stripped.startswith("if "):
        return "条件判断；表达式为真时执行下面缩进代码块。"
    if stripped.startswith("elif "):
        return "前面的条件不成立时继续判断这一条件。"
    if stripped == "else:":
        return "前面所有条件都不成立时执行这一分支。"
    if stripped == "try:":
        return "开始可能失败的操作，异常会交给后面的 except 分支处理。"
    if stripped.startswith("except "):
        return "捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。"
    if stripped == "finally:":
        return "无论前面成功还是失败都会执行，通常用于释放资源。"
    if stripped.startswith("for "):
        return "for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。"
    if stripped.startswith("while "):
        return "while 循环：只要条件为真就重复执行下面代码。"
    if stripped.startswith("with "):
        return "进入上下文管理器；离开代码块时自动关闭文件或释放资源。"
    if stripped.startswith("return ") or stripped == "return":
        return "结束当前函数，并把右侧结果返回给调用者。"
    if stripped.startswith("yield "):
        return "逐个产生结果并暂停函数，下一次迭代时从这里继续。"
    if stripped.startswith("raise "):
        return "主动抛出异常，阻止无效状态继续向后运行。"
    if stripped.startswith("assert "):
        return "测试断言：条件必须成立，否则该测试立即失败。"
    if stripped == "continue":
        return "跳过本轮循环的剩余语句，直接处理下一个元素。"
    if stripped == "break":
        return "立即结束当前循环。"
    if stripped == "pass":
        return "空语句，占据语法位置但不执行任何操作。"
    if stripped.startswith("logger."):
        return "通过标准 logging 记录运行信息，由命令入口决定最终显示格式和级别。"
    if stripped.startswith("st.") or " st." in stripped:
        return "调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。"
    if ".append(" in stripped:
        return "调用 list.append，把一个新元素追加到列表末尾。"
    if ".extend(" in stripped:
        return "调用 list.extend，把一组元素逐个追加到现有列表。"
    if stripped.startswith("#"):
        return "这是正式源码已有的说明性注释，Python 执行时会忽略。"
    if stripped.startswith(('"""', "'''")):
        return "开始或结束文档字符串，用于解释模块、类或函数的目的。"
    if stripped in {"(", ")", "[", "]", "{", "}", "},", "),", "],"}:
        return "这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。"
    if stripped.startswith(("case ", "match ")):
        return "使用结构化模式匹配，根据值的形状选择处理分支。"
    if "=" in stripped and not stripped.startswith(("==", ">=", "<=", "!=")):
        left = stripped.split("=", 1)[0].strip().rstrip(":")
        simple_name = left.split(".")[-1].split(":")[0].strip()
        if left.startswith("self."):
            return "把右侧值保存为当前对象的实例属性，供其他方法继续使用。"
        if simple_name in NAME_EXPLANATIONS:
            return f"给变量 {simple_name} 赋值：{NAME_EXPLANATIONS[simple_name]}。"
        if simple_name.isupper():
            return "定义模块级常量；全大写是约定，表示运行中不应随意修改。"
        return f"计算右侧表达式，并把结果保存到变量或字段 {left}。"
    if stripped.startswith(('f"', "f'")):
        return "这是 f-string，会把花括号中的变量值插入最终字符串。"
    if stripped.startswith(('"', "'")) and ":" in stripped:
        return "这是字典中的一个键值项，用固定字段名保存结构化数据。"
    if stripped.startswith(('"', "'")):
        return "这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。"
    if stripped.startswith(("self.", "super().")):
        return "调用当前对象或父类提供的方法/属性。"
    if stripped.startswith(("print(", "input(")):
        return "进行命令行输入或输出，只属于 CLI 表现层。"
    if stripped.endswith(":"):
        return "这一行开启一个新的缩进代码块，下一行必须比它多缩进。"
    if stripped.startswith(("}", "]", ")")):
        return "结束前面开始的字典、列表、元组或函数调用。"
    return (
        f"这是 {relative_path} 中当前语句的一部分；结合缩进（{indent} 个空格）"
        "判断它所属的函数、条件或数据结构。"
    )


def annotate_file(source: Path, target: Path, relative_path: str) -> None:
    """为源码的每个非空行生成同缩进的教学注释副本。"""
    source_lines = source.read_text(encoding="utf-8").splitlines()
    output = [
        "# 本文件是自动生成的教学副本，不参与正式程序运行。",
        f"# 正式源码：{relative_path}",
        "# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。",
        "",
    ]
    for line_number, line in enumerate(source_lines, start=1):
        if not line.strip():
            output.append("")
            continue
        indentation = line[: len(line) - len(line.lstrip())]
        explanation = explain_line(line, relative_path)
        output.append(f"{indentation}# 教学注释｜原第 {line_number} 行：{explanation}")
        output.append(line)
    target.write_text("\n".join(output) + "\n", encoding="utf-8")


def main() -> None:
    """清理过期副本并按清单重新生成全部教学文件。"""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    expected_names = {output_name for output_name, _ in LESSON_FILES}
    for old_lesson in OUTPUT_DIR.glob("*.py"):
        if old_lesson.name not in expected_names:
            old_lesson.unlink()
    for output_name, relative_path in LESSON_FILES:
        annotate_file(
            PROJECT_DIR / relative_path,
            OUTPUT_DIR / output_name,
            relative_path,
        )
        print(f"已生成：{output_name}")


if __name__ == "__main__":
    main()
