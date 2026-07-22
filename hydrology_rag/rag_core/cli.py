"""命令行表现层：解析用户命令，调用核心用例，不实现业务算法。"""

from __future__ import annotations

import argparse
import json
import logging
import sys
from collections import Counter

from .errors import RAGError
from .indexer import build_index
from .models import SearchResult
from .retriever import HybridRetriever
from .service import RAGService
from .settings import Settings, load_settings
from .storage import load_index


def configure_logging(verbose: bool = False) -> None:
    """根据 verbose 开关配置统一的命令行日志格式。"""
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.INFO,
        format="%(levelname)s | %(message)s",
    )


def configure_output_encoding() -> None:
    """统一 Windows 终端和日志输出编码，减少中文乱码。"""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            reconfigure(encoding="utf-8", errors="replace")


def print_results(results: list[SearchResult], show_text: bool = False) -> None:
    """打印检索评分、来源位置以及可选的文本预览。"""
    print("\n检索来源：")
    for item in results:
        chunk = item.chunk
        print(
            f"  [资料{item.rank}] 综合={item.score:.4f} "
            f"向量={item.vector_score:.4f} 关键词={item.keyword_score:.4f}\n"
            f"    {chunk.source} | {chunk.locator}"
        )
        if show_text:
            preview = chunk.text.replace("\n", " ")[:300]
            print(f"    {preview}……")


def command_build(settings: Settings) -> None:
    """执行建库命令并输出增量构建摘要。"""
    summary = build_index(settings)
    print("\n索引建立完成")
    print(f"  成功文件：{summary.file_count}")
    print(f"  文本片段：{summary.chunk_count}")
    print(f"  重新构建：{summary.rebuilt_files}")
    print(f"  复用文件：{summary.reused_files}")
    print(f"  提醒数量：{summary.warning_count}")
    print(f"  构建报告：{settings.build_report_file}")


def command_inspect(settings: Settings, show: int) -> None:
    """读取索引元数据，不加载向量模型即可查看知识库内容。"""
    payload, _ = load_index(settings)
    chunks = payload["chunks"]
    by_type = Counter(item.get("file_type", "未知") for item in chunks)
    print("知识库概况")
    print(f"  建库时间：{payload.get('created_at', '未知')}")
    print(f"  文件数量：{len(payload.get('sources', []))}")
    print(f"  片段数量：{len(chunks)}")
    print(f"  格式分布：{dict(by_type)}")
    for source in payload.get("sources", []):
        print(f"  - {source['path']}（{source['chunk_count']} 个片段）")

    for index, chunk in enumerate(chunks[: max(0, show)], start=1):
        preview = chunk["text"].replace("\n", " ")[:240]
        print(f"\n[{index}] {chunk['source']} | {chunk.get('locator', '未标注')}")
        print(f"    {preview}……")

    if settings.build_report_file.exists():
        report = json.loads(settings.build_report_file.read_text(encoding="utf-8"))
        warnings = report.get("warnings", [])
        print(f"\n构建提醒：{len(warnings)} 条")
        for warning in warnings[:20]:
            print(f"  - {warning}")


def interactive_search(settings: Settings) -> None:
    """启动只做本地检索的交互循环。"""
    retriever = HybridRetriever(settings)
    print("本地检索模式已启动，不调用 DeepSeek。输入 exit 退出。")
    while True:
        question = input("\n请输入问题：").strip()
        if question.lower() in {"exit", "quit"}:
            return
        if question:
            print_results(retriever.search(question), show_text=True)


def interactive_chat(settings: Settings) -> None:
    """启动检索并调用 DeepSeek 回答的交互循环。"""
    service = RAGService.create(settings)
    print("RAG 问答模式已启动。输入 exit 退出。")
    while True:
        question = input("\n请输入问题：").strip()
        if question.lower() in {"exit", "quit"}:
            return
        if not question:
            continue
        answer, results = service.answer(question)
        print(f"\n{answer}")
        print_results(results)


def build_parser() -> argparse.ArgumentParser:
    """定义 build、inspect、search 和 chat 子命令。"""
    parser = argparse.ArgumentParser(description="水务多格式知识库 RAG")
    parser.add_argument("--verbose", action="store_true", help="显示详细日志")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("build", help="建立或增量更新知识库")
    inspect_parser = subparsers.add_parser("inspect", help="查看索引内容，不加载模型")
    inspect_parser.add_argument("--show", type=int, default=3, help="展示几个文本片段")
    subparsers.add_parser("search", help="本地检索，不调用 DeepSeek")
    subparsers.add_parser("chat", help="检索并调用 DeepSeek 回答")
    return parser


def main() -> None:
    """解析命令行参数并把子命令分派到对应处理函数。"""
    configure_output_encoding()
    parser = build_parser()
    args = parser.parse_args()
    configure_logging(args.verbose)
    try:
        settings = load_settings()
        if args.command == "build":
            command_build(settings)
        elif args.command == "inspect":
            command_inspect(settings, args.show)
        elif args.command == "search":
            interactive_search(settings)
        elif args.command == "chat":
            interactive_chat(settings)
    except (RAGError, FileNotFoundError, RuntimeError) as error:
        parser.exit(status=1, message=f"运行失败：{type(error).__name__}: {error}\n")
