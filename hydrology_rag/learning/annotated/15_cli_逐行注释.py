# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：rag_core/cli.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""命令行表现层：解析用户命令，调用核心用例，不实现业务算法。"""

# 教学注释｜原第 3 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 5 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import argparse
# 教学注释｜原第 6 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import json
# 教学注释｜原第 7 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import logging
# 教学注释｜原第 8 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import sys
# 教学注释｜原第 9 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from collections import Counter

# 教学注释｜原第 11 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .errors import RAGError
# 教学注释｜原第 12 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .indexer import build_index
# 教学注释｜原第 13 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .models import SearchResult
# 教学注释｜原第 14 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .retriever import HybridRetriever
# 教学注释｜原第 15 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .service import RAGService
# 教学注释｜原第 16 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .settings import Settings, load_settings
# 教学注释｜原第 17 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from .storage import load_index


# 教学注释｜原第 20 行：定义函数 configure_logging；缩进代码构成函数体，只有调用时才执行。
def configure_logging(verbose: bool = False) -> None:
    # 教学注释｜原第 21 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """根据 verbose 开关配置统一的命令行日志格式。"""
    # 教学注释｜原第 22 行：这是 rag_core/cli.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    logging.basicConfig(
        # 教学注释｜原第 23 行：计算右侧表达式，并把结果保存到变量或字段 level。
        level=logging.DEBUG if verbose else logging.INFO,
        # 教学注释｜原第 24 行：计算右侧表达式，并把结果保存到变量或字段 format。
        format="%(levelname)s | %(message)s",
    # 教学注释｜原第 25 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    )


# 教学注释｜原第 28 行：定义函数 configure_output_encoding；缩进代码构成函数体，只有调用时才执行。
def configure_output_encoding() -> None:
    # 教学注释｜原第 29 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """统一 Windows 终端和日志输出编码，减少中文乱码。"""
    # 教学注释｜原第 30 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for stream in (sys.stdout, sys.stderr):
        # 教学注释｜原第 31 行：计算右侧表达式，并把结果保存到变量或字段 reconfigure。
        reconfigure = getattr(stream, "reconfigure", None)
        # 教学注释｜原第 32 行：条件判断；表达式为真时执行下面缩进代码块。
        if reconfigure is not None:
            # 教学注释｜原第 33 行：计算右侧表达式，并把结果保存到变量或字段 reconfigure(encoding。
            reconfigure(encoding="utf-8", errors="replace")


# 教学注释｜原第 36 行：定义函数 print_results；缩进代码构成函数体，只有调用时才执行。
def print_results(results: list[SearchResult], show_text: bool = False) -> None:
    # 教学注释｜原第 37 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """打印检索评分、来源位置以及可选的文本预览。"""
    # 教学注释｜原第 38 行：进行命令行输入或输出，只属于 CLI 表现层。
    print("\n检索来源：")
    # 教学注释｜原第 39 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for item in results:
        # 教学注释｜原第 40 行：计算右侧表达式，并把结果保存到变量或字段 chunk。
        chunk = item.chunk
        # 教学注释｜原第 41 行：进行命令行输入或输出，只属于 CLI 表现层。
        print(
            # 教学注释｜原第 42 行：计算右侧表达式，并把结果保存到变量或字段 f"  [资料{item.rank}] 综合。
            f"  [资料{item.rank}] 综合={item.score:.4f} "
            # 教学注释｜原第 43 行：计算右侧表达式，并把结果保存到变量或字段 f"向量。
            f"向量={item.vector_score:.4f} 关键词={item.keyword_score:.4f}\n"
            # 教学注释｜原第 44 行：这是 f-string，会把花括号中的变量值插入最终字符串。
            f"    {chunk.source} | {chunk.locator}"
        # 教学注释｜原第 45 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
        # 教学注释｜原第 46 行：条件判断；表达式为真时执行下面缩进代码块。
        if show_text:
            # 教学注释｜原第 47 行：计算右侧表达式，并把结果保存到变量或字段 preview。
            preview = chunk.text.replace("\n", " ")[:300]
            # 教学注释｜原第 48 行：进行命令行输入或输出，只属于 CLI 表现层。
            print(f"    {preview}……")


# 教学注释｜原第 51 行：定义函数 command_build；缩进代码构成函数体，只有调用时才执行。
def command_build(settings: Settings) -> None:
    # 教学注释｜原第 52 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """执行建库命令并输出增量构建摘要。"""
    # 教学注释｜原第 53 行：计算右侧表达式，并把结果保存到变量或字段 summary。
    summary = build_index(settings)
    # 教学注释｜原第 54 行：进行命令行输入或输出，只属于 CLI 表现层。
    print("\n索引建立完成")
    # 教学注释｜原第 55 行：进行命令行输入或输出，只属于 CLI 表现层。
    print(f"  成功文件：{summary.file_count}")
    # 教学注释｜原第 56 行：进行命令行输入或输出，只属于 CLI 表现层。
    print(f"  文本片段：{summary.chunk_count}")
    # 教学注释｜原第 57 行：进行命令行输入或输出，只属于 CLI 表现层。
    print(f"  重新构建：{summary.rebuilt_files}")
    # 教学注释｜原第 58 行：进行命令行输入或输出，只属于 CLI 表现层。
    print(f"  复用文件：{summary.reused_files}")
    # 教学注释｜原第 59 行：进行命令行输入或输出，只属于 CLI 表现层。
    print(f"  提醒数量：{summary.warning_count}")
    # 教学注释｜原第 60 行：进行命令行输入或输出，只属于 CLI 表现层。
    print(f"  构建报告：{settings.build_report_file}")


# 教学注释｜原第 63 行：定义函数 command_inspect；缩进代码构成函数体，只有调用时才执行。
def command_inspect(settings: Settings, show: int) -> None:
    # 教学注释｜原第 64 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """读取索引元数据，不加载向量模型即可查看知识库内容。"""
    # 教学注释｜原第 65 行：计算右侧表达式，并把结果保存到变量或字段 payload, _。
    payload, _ = load_index(settings)
    # 教学注释｜原第 66 行：给变量 chunks 赋值：用于收集知识库文本块的列表。
    chunks = payload["chunks"]
    # 教学注释｜原第 67 行：计算右侧表达式，并把结果保存到变量或字段 by_type。
    by_type = Counter(item.get("file_type", "未知") for item in chunks)
    # 教学注释｜原第 68 行：进行命令行输入或输出，只属于 CLI 表现层。
    print("知识库概况")
    # 教学注释｜原第 69 行：进行命令行输入或输出，只属于 CLI 表现层。
    print(f"  建库时间：{payload.get('created_at', '未知')}")
    # 教学注释｜原第 70 行：进行命令行输入或输出，只属于 CLI 表现层。
    print(f"  文件数量：{len(payload.get('sources', []))}")
    # 教学注释｜原第 71 行：进行命令行输入或输出，只属于 CLI 表现层。
    print(f"  片段数量：{len(chunks)}")
    # 教学注释｜原第 72 行：进行命令行输入或输出，只属于 CLI 表现层。
    print(f"  格式分布：{dict(by_type)}")
    # 教学注释｜原第 73 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for source in payload.get("sources", []):
        # 教学注释｜原第 74 行：进行命令行输入或输出，只属于 CLI 表现层。
        print(f"  - {source['path']}（{source['chunk_count']} 个片段）")

    # 教学注释｜原第 76 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for index, chunk in enumerate(chunks[: max(0, show)], start=1):
        # 教学注释｜原第 77 行：计算右侧表达式，并把结果保存到变量或字段 preview。
        preview = chunk["text"].replace("\n", " ")[:240]
        # 教学注释｜原第 78 行：进行命令行输入或输出，只属于 CLI 表现层。
        print(f"\n[{index}] {chunk['source']} | {chunk.get('locator', '未标注')}")
        # 教学注释｜原第 79 行：进行命令行输入或输出，只属于 CLI 表现层。
        print(f"    {preview}……")

    # 教学注释｜原第 81 行：条件判断；表达式为真时执行下面缩进代码块。
    if settings.build_report_file.exists():
        # 教学注释｜原第 82 行：计算右侧表达式，并把结果保存到变量或字段 report。
        report = json.loads(settings.build_report_file.read_text(encoding="utf-8"))
        # 教学注释｜原第 83 行：给变量 warnings 赋值：用于收集不阻断流程的提醒信息。
        warnings = report.get("warnings", [])
        # 教学注释｜原第 84 行：进行命令行输入或输出，只属于 CLI 表现层。
        print(f"\n构建提醒：{len(warnings)} 条")
        # 教学注释｜原第 85 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
        for warning in warnings[:20]:
            # 教学注释｜原第 86 行：进行命令行输入或输出，只属于 CLI 表现层。
            print(f"  - {warning}")


# 教学注释｜原第 89 行：定义函数 interactive_search；缩进代码构成函数体，只有调用时才执行。
def interactive_search(settings: Settings) -> None:
    # 教学注释｜原第 90 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """启动只做本地检索的交互循环。"""
    # 教学注释｜原第 91 行：计算右侧表达式，并把结果保存到变量或字段 retriever。
    retriever = HybridRetriever(settings)
    # 教学注释｜原第 92 行：进行命令行输入或输出，只属于 CLI 表现层。
    print("本地检索模式已启动，不调用 DeepSeek。输入 exit 退出。")
    # 教学注释｜原第 93 行：while 循环：只要条件为真就重复执行下面代码。
    while True:
        # 教学注释｜原第 94 行：给变量 question 赋值：用户输入的问题字符串。
        question = input("\n请输入问题：").strip()
        # 教学注释｜原第 95 行：条件判断；表达式为真时执行下面缩进代码块。
        if question.lower() in {"exit", "quit"}:
            # 教学注释｜原第 96 行：结束当前函数，并把右侧结果返回给调用者。
            return
        # 教学注释｜原第 97 行：条件判断；表达式为真时执行下面缩进代码块。
        if question:
            # 教学注释｜原第 98 行：计算右侧表达式，并把结果保存到变量或字段 print_results(retriever.search(question), show_text。
            print_results(retriever.search(question), show_text=True)


# 教学注释｜原第 101 行：定义函数 interactive_chat；缩进代码构成函数体，只有调用时才执行。
def interactive_chat(settings: Settings) -> None:
    # 教学注释｜原第 102 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """启动检索并调用 DeepSeek 回答的交互循环。"""
    # 教学注释｜原第 103 行：计算右侧表达式，并把结果保存到变量或字段 service。
    service = RAGService.create(settings)
    # 教学注释｜原第 104 行：进行命令行输入或输出，只属于 CLI 表现层。
    print("RAG 问答模式已启动。输入 exit 退出。")
    # 教学注释｜原第 105 行：while 循环：只要条件为真就重复执行下面代码。
    while True:
        # 教学注释｜原第 106 行：给变量 question 赋值：用户输入的问题字符串。
        question = input("\n请输入问题：").strip()
        # 教学注释｜原第 107 行：条件判断；表达式为真时执行下面缩进代码块。
        if question.lower() in {"exit", "quit"}:
            # 教学注释｜原第 108 行：结束当前函数，并把右侧结果返回给调用者。
            return
        # 教学注释｜原第 109 行：条件判断；表达式为真时执行下面缩进代码块。
        if not question:
            # 教学注释｜原第 110 行：跳过本轮循环的剩余语句，直接处理下一个元素。
            continue
        # 教学注释｜原第 111 行：计算右侧表达式，并把结果保存到变量或字段 answer, results。
        answer, results = service.answer(question)
        # 教学注释｜原第 112 行：进行命令行输入或输出，只属于 CLI 表现层。
        print(f"\n{answer}")
        # 教学注释｜原第 113 行：这是 rag_core/cli.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        print_results(results)


# 教学注释｜原第 116 行：定义函数 build_parser；缩进代码构成函数体，只有调用时才执行。
def build_parser() -> argparse.ArgumentParser:
    # 教学注释｜原第 117 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """定义 build、inspect、search 和 chat 子命令。"""
    # 教学注释｜原第 118 行：计算右侧表达式，并把结果保存到变量或字段 parser。
    parser = argparse.ArgumentParser(description="水务多格式知识库 RAG")
    # 教学注释｜原第 119 行：计算右侧表达式，并把结果保存到变量或字段 parser.add_argument("--verbose", action。
    parser.add_argument("--verbose", action="store_true", help="显示详细日志")
    # 教学注释｜原第 120 行：计算右侧表达式，并把结果保存到变量或字段 subparsers。
    subparsers = parser.add_subparsers(dest="command", required=True)

    # 教学注释｜原第 122 行：计算右侧表达式，并把结果保存到变量或字段 subparsers.add_parser("build", help。
    subparsers.add_parser("build", help="建立或增量更新知识库")
    # 教学注释｜原第 123 行：计算右侧表达式，并把结果保存到变量或字段 inspect_parser。
    inspect_parser = subparsers.add_parser("inspect", help="查看索引内容，不加载模型")
    # 教学注释｜原第 124 行：计算右侧表达式，并把结果保存到变量或字段 inspect_parser.add_argument("--show", type。
    inspect_parser.add_argument("--show", type=int, default=3, help="展示几个文本片段")
    # 教学注释｜原第 125 行：计算右侧表达式，并把结果保存到变量或字段 subparsers.add_parser("search", help。
    subparsers.add_parser("search", help="本地检索，不调用 DeepSeek")
    # 教学注释｜原第 126 行：计算右侧表达式，并把结果保存到变量或字段 subparsers.add_parser("chat", help。
    subparsers.add_parser("chat", help="检索并调用 DeepSeek 回答")
    # 教学注释｜原第 127 行：结束当前函数，并把右侧结果返回给调用者。
    return parser


# 教学注释｜原第 130 行：定义函数 main；缩进代码构成函数体，只有调用时才执行。
def main() -> None:
    # 教学注释｜原第 131 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """解析命令行参数并把子命令分派到对应处理函数。"""
    # 教学注释｜原第 132 行：这是 rag_core/cli.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    configure_output_encoding()
    # 教学注释｜原第 133 行：计算右侧表达式，并把结果保存到变量或字段 parser。
    parser = build_parser()
    # 教学注释｜原第 134 行：计算右侧表达式，并把结果保存到变量或字段 args。
    args = parser.parse_args()
    # 教学注释｜原第 135 行：这是 rag_core/cli.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    configure_logging(args.verbose)
    # 教学注释｜原第 136 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 137 行：给变量 settings 赋值：配置对象，集中保存路径、模型名和检索参数。
        settings = load_settings()
        # 教学注释｜原第 138 行：条件判断；表达式为真时执行下面缩进代码块。
        if args.command == "build":
            # 教学注释｜原第 139 行：这是 rag_core/cli.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            command_build(settings)
        # 教学注释｜原第 140 行：前面的条件不成立时继续判断这一条件。
        elif args.command == "inspect":
            # 教学注释｜原第 141 行：这是 rag_core/cli.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            command_inspect(settings, args.show)
        # 教学注释｜原第 142 行：前面的条件不成立时继续判断这一条件。
        elif args.command == "search":
            # 教学注释｜原第 143 行：这是 rag_core/cli.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            interactive_search(settings)
        # 教学注释｜原第 144 行：前面的条件不成立时继续判断这一条件。
        elif args.command == "chat":
            # 教学注释｜原第 145 行：这是 rag_core/cli.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            interactive_chat(settings)
    # 教学注释｜原第 146 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except (RAGError, FileNotFoundError, RuntimeError) as error:
        # 教学注释｜原第 147 行：计算右侧表达式，并把结果保存到变量或字段 parser.exit(status。
        parser.exit(status=1, message=f"运行失败：{type(error).__name__}: {error}\n")
