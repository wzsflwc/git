# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：app.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""Streamlit 主页面：对话、知识库管理、证据与原文对照。"""

# 教学注释｜原第 3 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 5 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import os
# 教学注释｜原第 6 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from pathlib import Path

# 教学注释｜原第 8 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import streamlit as st

# 教学注释｜原第 10 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from rag_core.indexer import build_index
# 教学注释｜原第 11 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from rag_core.knowledge_base import save_uploaded_files, supported_upload_types
# 教学注释｜原第 12 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from rag_core.loaders import IMAGE_EXTENSIONS, load_document, read_text
# 教学注释｜原第 13 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from rag_core.service import RAGService
# 教学注释｜原第 14 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from rag_core.settings import load_settings

# 教学注释｜原第 16 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
# 页面配置必须在其他 Streamlit 命令之前执行。
# 教学注释｜原第 17 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
st.set_page_config(
    # 教学注释｜原第 18 行：计算右侧表达式，并把结果保存到变量或字段 page_title。
    page_title="澄源 · 水务知识库",
    # 教学注释｜原第 19 行：计算右侧表达式，并把结果保存到变量或字段 page_icon。
    page_icon="💧",
    # 教学注释｜原第 20 行：计算右侧表达式，并把结果保存到变量或字段 layout。
    layout="wide",
    # 教学注释｜原第 21 行：计算右侧表达式，并把结果保存到变量或字段 initial_sidebar_state。
    initial_sidebar_state="expanded",
# 教学注释｜原第 22 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
)

# 教学注释｜原第 24 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
# 这组样式只负责品牌色和信息层级，不承载业务交互。
# 教学注释｜原第 25 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
st.markdown(
    # 教学注释｜原第 26 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """
# 教学注释｜原第 27 行：这是 app.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
<style>
    # 教学注释｜原第 28 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    :root { --ink:#15302d; --muted:#607773; --line:#dce9e6; --brand:#087f73; --wash:#f4faf8; }
    # 教学注释｜原第 29 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    .stApp { background: linear-gradient(180deg, #f8fcfb 0%, #ffffff 28%); color: var(--ink); }
    # 教学注释｜原第 30 行：计算右侧表达式，并把结果保存到变量或字段 [data-testid。
    [data-testid="stHeader"] { background: transparent; }
    # 教学注释｜原第 31 行：计算右侧表达式，并把结果保存到变量或字段 [data-testid。
    [data-testid="stSidebarNav"] { display: none; }
    # 教学注释｜原第 32 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    .block-container { max-width: 1760px; padding-top: 1.25rem; padding-bottom: 3rem; }
    # 教学注释｜原第 33 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    h1, h2, h3 { letter-spacing: -0.02em; }
    # 教学注释｜原第 34 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    .hero { padding: 1.15rem 1.35rem; border: 1px solid var(--line); border-radius: 18px;
            # 教学注释｜原第 35 行：这是 app.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            background: linear-gradient(125deg, #ffffff 0%, #eef9f6 100%); margin-bottom: .8rem; }
    # 教学注释｜原第 36 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    .eyebrow { color: var(--brand); font-size: .78rem; font-weight: 700; letter-spacing: .11em; text-transform: uppercase; }
    # 教学注释｜原第 37 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    .hero h1 { margin: .25rem 0 .2rem; font-size: 2rem; }
    # 教学注释｜原第 38 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    .hero p { color: var(--muted); margin: 0; }
    # 教学注释｜原第 39 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    .panel-title { font-size: 1.02rem; font-weight: 720; margin-bottom: .2rem; }
    # 教学注释｜原第 40 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    .hint-card { border: 1px solid #cfe6e1; background: #f3fbf9; border-radius: 13px; padding: .8rem .9rem; color: #365c56; font-size: .88rem; }
    # 教学注释｜原第 41 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    .source-meta { color: var(--muted); font-size: .82rem; }
    # 教学注释｜原第 42 行：计算右侧表达式，并把结果保存到变量或字段 [data-testid。
    [data-testid="stChatMessage"] { border: 1px solid #e2ecea; border-radius: 16px; padding: .25rem .65rem; background: rgba(255,255,255,.9); }
    # 教学注释｜原第 43 行：计算右侧表达式，并把结果保存到变量或字段 [data-testid。
    [data-testid="stExpander"] { border-color: #dce9e6; border-radius: 12px; background: #fff; }
    # 教学注释｜原第 44 行：计算右侧表达式，并把结果保存到变量或字段 [data-testid。
    [data-testid="stFileUploaderDropzone"] { background: #f5fbf9; border-color: #a8d3cb; }
    # 教学注释｜原第 45 行：计算右侧表达式，并把结果保存到变量或字段 div[data-testid。
    div[data-testid="stMetric"] { border: 1px solid var(--line); border-radius: 12px; padding: .45rem .65rem; background: #fff; }
    # 教学注释｜原第 46 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    .kb-shell { border-left: 1px solid var(--line); padding-left: .4rem; }
    # 教学注释｜原第 47 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    .status-ok { color:#087f73; font-weight:650; }
    # 教学注释｜原第 48 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    .status-gap { color:#ad6417; font-weight:650; }
# 教学注释｜原第 49 行：这是 app.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
</style>
# 教学注释｜原第 50 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
""",
    # 教学注释｜原第 51 行：计算右侧表达式，并把结果保存到变量或字段 unsafe_allow_html。
    unsafe_allow_html=True,
# 教学注释｜原第 52 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
)

# 教学注释｜原第 54 行：给变量 settings 赋值：配置对象，集中保存路径、模型名和检索参数。
settings = load_settings()


# 教学注释｜原第 57 行：定义函数 index_stamp；缩进代码构成函数体，只有调用时才执行。
def index_stamp() -> tuple[int, int]:
    # 教学注释｜原第 58 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """返回索引文件时间戳，用作服务缓存的失效标记。"""
    # 教学注释｜原第 59 行：计算右侧表达式，并把结果保存到变量或字段 chunks_stamp。
    chunks_stamp = settings.chunks_file.stat().st_mtime_ns if settings.chunks_file.exists() else 0
    # 教学注释｜原第 60 行：计算右侧表达式，并把结果保存到变量或字段 vectors_stamp。
    vectors_stamp = (
        # 教学注释｜原第 61 行：这是 app.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        settings.embeddings_file.stat().st_mtime_ns if settings.embeddings_file.exists() else 0
    # 教学注释｜原第 62 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    )
    # 教学注释｜原第 63 行：结束当前函数，并把右侧结果返回给调用者。
    return chunks_stamp, vectors_stamp


# 教学注释｜原第 66 行：缓存昂贵且可复用的资源，例如向量模型和 RAGService，避免每次页面重跑都加载。
@st.cache_resource(show_spinner="正在加载本地向量模型与知识库……")
# 教学注释｜原第 67 行：定义函数 load_service；缩进代码构成函数体，只有调用时才执行。
def load_service(_stamp: tuple[int, int]) -> RAGService:
    # 教学注释｜原第 68 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """加载并缓存向量模型与 RAG 服务；时间戳变化时自动重建。"""
    # 教学注释｜原第 69 行：结束当前函数，并把右侧结果返回给调用者。
    return RAGService.create(settings)


# 教学注释｜原第 72 行：这是装饰器，在不修改函数主体的前提下为下一对象增加行为。
@st.cache_data(show_spinner=False)
# 教学注释｜原第 73 行：定义函数 pdf_page_png；缩进代码构成函数体，只有调用时才执行。
def pdf_page_png(path_text: str, page_number: int, modified_ns: int) -> bytes:
    # 教学注释｜原第 74 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """把指定 PDF 页渲染为供网页预览的 PNG 字节。"""
    # 教学注释｜原第 75 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
    # modified_ns 只参与 Streamlit 缓存键，不参与渲染计算。
    # 教学注释｜原第 76 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    del modified_ns
    # 教学注释｜原第 77 行：导入一个模块，后续通过模块名访问其函数、类或常量。
    import pymupdf

    # 教学注释｜原第 79 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
    with pymupdf.open(path_text) as document:
        # 教学注释｜原第 80 行：计算右侧表达式，并把结果保存到变量或字段 page。
        page = document.load_page(max(0, page_number - 1))
        # 教学注释｜原第 81 行：结束当前函数，并把右侧结果返回给调用者。
        return page.get_pixmap(dpi=135, alpha=False).tobytes("png")


# 教学注释｜原第 84 行：这是装饰器，在不修改函数主体的前提下为下一对象增加行为。
@st.cache_data(show_spinner=False)
# 教学注释｜原第 85 行：定义函数 extracted_preview；缩进代码构成函数体，只有调用时才执行。
def extracted_preview(path_text: str, modified_ns: int) -> str:
    # 教学注释｜原第 86 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """提取非 PDF 文件的可读文本并缓存预览结果。"""
    # 教学注释｜原第 87 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
    # 文件修改时间变化后，Streamlit 会自动生成新的缓存条目。
    # 教学注释｜原第 88 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    del modified_ns
    # 教学注释｜原第 89 行：给变量 path 赋值：当前处理的文件路径对象。
    path = Path(path_text)
    # 教学注释｜原第 90 行：条件判断；表达式为真时执行下面缩进代码块。
    if path.suffix.lower() in {".md", ".markdown", ".txt", ".csv", ".tsv", ".html", ".htm"}:
        # 教学注释｜原第 91 行：结束当前函数，并把右侧结果返回给调用者。
        return read_text(path)
    # 教学注释｜原第 92 行：计算右侧表达式，并把结果保存到变量或字段 result。
    result = load_document(path, ocr_enabled=False)
    # 教学注释｜原第 93 行：结束当前函数，并把右侧结果返回给调用者。
    return "\n\n".join(f"## {part.locator}\n{part.text}" for part in result.parts)


# 教学注释｜原第 96 行：定义函数 source_label；缩进代码构成函数体，只有调用时才执行。
def source_label(path_text: str) -> str:
    # 教学注释｜原第 97 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """把完整文件路径格式化为简洁的下拉选项标签。"""
    # 教学注释｜原第 98 行：给变量 path 赋值：当前处理的文件路径对象。
    path = Path(path_text)
    # 教学注释｜原第 99 行：结束当前函数，并把右侧结果返回给调用者。
    return f"{path.name}  ·  {path.suffix.lower().lstrip('.').upper() or 'FILE'}"


# 教学注释｜原第 102 行：定义函数 chunk_from_dict；缩进代码构成函数体，只有调用时才执行。
def chunk_from_dict(payload: dict) -> dict:
    # 教学注释｜原第 103 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """兼容“裸片段”和“检索结果内嵌片段”两种字典结构。"""
    # 教学注释｜原第 104 行：结束当前函数，并把右侧结果返回给调用者。
    return payload.get("chunk", payload)


# 教学注释｜原第 107 行：定义函数 show_search_trace；缩进代码构成函数体，只有调用时才执行。
def show_search_trace(rounds: list[dict], sufficient: bool) -> None:
    # 教学注释｜原第 108 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """展示每轮查询、判断理由和最终证据充分性。"""
    # 教学注释｜原第 109 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
    with st.expander(f"检索过程 · {len(rounds)} 轮", expanded=False):
        # 教学注释｜原第 110 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
        for item in rounds:
            # 教学注释｜原第 111 行：计算右侧表达式，并把结果保存到变量或字段 marker。
            marker = "✓ 已足够" if item["sufficient"] else "↻ 需要补充"
            # 教学注释｜原第 112 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
            st.markdown(f"**第 {item['number']} 轮 · {marker}**")
            # 教学注释｜原第 113 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
            st.caption(f"检索式：{item['query']}")
            # 教学注释｜原第 114 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
            st.write(item["reason"])
        # 教学注释｜原第 115 行：计算右侧表达式，并把结果保存到变量或字段 css_class。
        css_class = "status-ok" if sufficient else "status-gap"
        # 教学注释｜原第 116 行：计算右侧表达式，并把结果保存到变量或字段 conclusion。
        conclusion = "知识库证据足以回答" if sufficient else "知识库仍不完整，答案已区分模型补充"
        # 教学注释｜原第 117 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        st.markdown(f'<span class="{css_class}">{conclusion}</span>', unsafe_allow_html=True)


# 教学注释｜原第 120 行：定义函数 show_sources；缩进代码构成函数体，只有调用时才执行。
def show_sources(sources: list[dict], message_index: int) -> None:
    # 教学注释｜原第 121 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """渲染答案引用片段，并允许用户将片段送到右侧原文区。"""
    # 教学注释｜原第 122 行：条件判断；表达式为真时执行下面缩进代码块。
    if not sources:
        # 教学注释｜原第 123 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        st.caption("本次没有命中知识库片段。")
        # 教学注释｜原第 124 行：结束当前函数，并把右侧结果返回给调用者。
        return
    # 教学注释｜原第 125 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    st.caption(f"参考片段 · {len(sources)} 条，可展开原文或送到右侧对照")
    # 教学注释｜原第 126 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for source in sources:
        # 教学注释｜原第 127 行：计算右侧表达式，并把结果保存到变量或字段 chunk。
        chunk = chunk_from_dict(source)
        # 教学注释｜原第 128 行：计算右侧表达式，并把结果保存到变量或字段 rank。
        rank = source["rank"]
        # 教学注释｜原第 129 行：计算右侧表达式，并把结果保存到变量或字段 kind。
        kind = "🖼️" if chunk.get("content_kind", "text") != "text" else "📄"
        # 教学注释｜原第 130 行：计算右侧表达式，并把结果保存到变量或字段 title。
        title = f"{kind} 资料{rank} · {chunk['source']} · {chunk['locator']}"
        # 教学注释｜原第 131 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
        with st.expander(title, expanded=False):
            # 教学注释｜原第 132 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
            st.markdown(
                # 教学注释｜原第 133 行：计算右侧表达式，并把结果保存到变量或字段 f"<span class。
                f"<span class='source-meta'>综合 {source['score']:.3f} · "
                # 教学注释｜原第 134 行：这是 f-string，会把花括号中的变量值插入最终字符串。
                f"向量 {source['vector_score']:.3f} · 关键词 {source['keyword_score']:.3f}</span>",
                # 教学注释｜原第 135 行：计算右侧表达式，并把结果保存到变量或字段 unsafe_allow_html。
                unsafe_allow_html=True,
            # 教学注释｜原第 136 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
            # 教学注释｜原第 137 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
            st.code(chunk["text"], language="markdown", wrap_lines=True)
            # 教学注释｜原第 138 行：条件判断；表达式为真时执行下面缩进代码块。
            if st.button(
                # 教学注释｜原第 139 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
                "在右侧打开片段与原文",
                # 教学注释｜原第 140 行：计算右侧表达式，并把结果保存到变量或字段 key。
                key=f"open-source-{message_index}-{rank}-{chunk['id']}",
                # 教学注释｜原第 141 行：计算右侧表达式，并把结果保存到变量或字段 width。
                width="stretch",
            # 教学注释｜原第 142 行：这一行开启一个新的缩进代码块，下一行必须比它多缩进。
            ):
                # 教学注释｜原第 143 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
                st.session_state.selected_source_path = chunk["source_path"]
                # 教学注释｜原第 144 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
                st.session_state.selected_chunk_id = chunk["id"]


# 教学注释｜原第 147 行：定义函数 open_with_desktop；缩进代码构成函数体，只有调用时才执行。
def open_with_desktop(path: Path) -> None:
    # 教学注释｜原第 148 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """使用 Windows 文件关联的默认桌面程序打开原文件。"""
    # 教学注释｜原第 149 行：条件判断；表达式为真时执行下面缩进代码块。
    if os.name != "nt":
        # 教学注释｜原第 150 行：主动抛出异常，阻止无效状态继续向后运行。
        raise RuntimeError("当前系统不支持调用 Windows 默认程序。")
    # 教学注释｜原第 151 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    os.startfile(path)  # type: ignore[attr-defined]


# 教学注释｜原第 154 行：定义函数 show_original；缩进代码构成函数体，只有调用时才执行。
def show_original(path: Path, selected_chunk: object | None) -> None:
    # 教学注释｜原第 155 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """根据文件类型渲染图片、PDF 页或提取后的文本预览。"""
    # 教学注释｜原第 156 行：条件判断；表达式为真时执行下面缩进代码块。
    if not path.exists():
        # 教学注释｜原第 157 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        st.warning("原文件已被移动或删除，索引中的片段仍可查看。")
        # 教学注释｜原第 158 行：结束当前函数，并把右侧结果返回给调用者。
        return

    # 教学注释｜原第 160 行：计算右侧表达式，并把结果保存到变量或字段 suffix。
    suffix = path.suffix.lower()
    # 教学注释｜原第 161 行：计算右侧表达式，并把结果保存到变量或字段 media_page。
    media_page = getattr(selected_chunk, "media_page", None) if selected_chunk else None
    # 教学注释｜原第 162 行：条件判断；表达式为真时执行下面缩进代码块。
    if suffix in IMAGE_EXTENSIONS:
        # 教学注释｜原第 163 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        st.image(str(path), caption=path.name, width="stretch")
    # 教学注释｜原第 164 行：前面的条件不成立时继续判断这一条件。
    elif suffix == ".pdf":
        # 教学注释｜原第 165 行：计算右侧表达式，并把结果保存到变量或字段 page_number。
        page_number = media_page or 1
        # 教学注释｜原第 166 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
        try:
            # 教学注释｜原第 167 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
            st.image(
                # 教学注释｜原第 168 行：这是 app.py 中当前语句的一部分；结合缩进（16 个空格）判断它所属的函数、条件或数据结构。
                pdf_page_png(str(path), page_number, path.stat().st_mtime_ns),
                # 教学注释｜原第 169 行：计算右侧表达式，并把结果保存到变量或字段 caption。
                caption=f"{path.name} · 第 {page_number} 页",
                # 教学注释｜原第 170 行：计算右侧表达式，并把结果保存到变量或字段 width。
                width="stretch",
            # 教学注释｜原第 171 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
        # 教学注释｜原第 172 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
        except Exception as error:
            # 教学注释｜原第 173 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
            st.warning(f"PDF 页面预览失败：{error}")
    # 教学注释｜原第 174 行：前面所有条件都不成立时执行这一分支。
    else:
        # 教学注释｜原第 175 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
        try:
            # 教学注释｜原第 176 行：计算右侧表达式，并把结果保存到变量或字段 preview。
            preview = extracted_preview(str(path), path.stat().st_mtime_ns)
            # 教学注释｜原第 177 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
            st.text_area(
                # 教学注释｜原第 178 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
                "提取后的原文",
                # 教学注释｜原第 179 行：计算右侧表达式，并把结果保存到变量或字段 value。
                value=preview[:80_000],
                # 教学注释｜原第 180 行：计算右侧表达式，并把结果保存到变量或字段 height。
                height=430,
                # 教学注释｜原第 181 行：计算右侧表达式，并把结果保存到变量或字段 disabled。
                disabled=True,
                # 教学注释｜原第 182 行：计算右侧表达式，并把结果保存到变量或字段 label_visibility。
                label_visibility="collapsed",
            # 教学注释｜原第 183 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            )
            # 教学注释｜原第 184 行：条件判断；表达式为真时执行下面缩进代码块。
            if len(preview) > 80_000:
                # 教学注释｜原第 185 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
                st.caption("网页预览显示前 80,000 字符；可用下方按钮打开完整原文件。")
        # 教学注释｜原第 186 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
        except Exception as error:
            # 教学注释｜原第 187 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
            st.warning(f"原文预览失败：{error}")

    # 教学注释｜原第 189 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    st.code(str(path), language=None, wrap_lines=True)
    # 教学注释｜原第 190 行：条件判断；表达式为真时执行下面缩进代码块。
    if st.button("用本机默认程序打开原文件", width="stretch", key=f"desktop-{path}"):
        # 教学注释｜原第 191 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
        try:
            # 教学注释｜原第 192 行：这是 app.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            open_with_desktop(path)
            # 教学注释｜原第 193 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
            st.toast("已请求本机默认程序打开文件")
        # 教学注释｜原第 194 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
        except Exception as error:
            # 教学注释｜原第 195 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
            st.error(f"无法打开：{error}")


# 教学注释｜原第 198 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
# 索引或模型加载失败时直接终止本次页面执行，避免后续访问空服务。
# 教学注释｜原第 199 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
try:
    # 教学注释｜原第 200 行：计算右侧表达式，并把结果保存到变量或字段 service。
    service = load_service(index_stamp())
# 教学注释｜原第 201 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
except Exception as error:
    # 教学注释｜原第 202 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    st.error(f"知识库加载失败：{error}")
    # 教学注释｜原第 203 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    st.info("请关闭网页后重新双击“启动知识库问答.bat”，启动器会自动建库。")
    # 教学注释｜原第 204 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    st.stop()

# 教学注释｜原第 206 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
# 集中初始化当前浏览器会话的状态，避免组件重跑时丢失对话与选中项。
# 教学注释｜原第 207 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
st.session_state.setdefault("messages", [])
# 教学注释｜原第 208 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
st.session_state.setdefault(
    # 教学注释｜原第 209 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
    "selected_source_path", service.sources[0]["path"] if service.sources else ""
# 教学注释｜原第 210 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
)
# 教学注释｜原第 211 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
st.session_state.setdefault("selected_chunk_id", "")
# 教学注释｜原第 212 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
st.session_state.setdefault("panel_width", "中")

# 教学注释｜原第 214 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
# 侧栏只放全局导航、模型信息和对话级操作。
# 教学注释｜原第 215 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
with st.sidebar:
    # 教学注释｜原第 216 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    st.markdown("### 💧 澄源")
    # 教学注释｜原第 217 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    st.caption("可追溯的水务知识问答")
    # 教学注释｜原第 218 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 219 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        st.page_link("app.py", label="智能问答", icon="💬")
        # 教学注释｜原第 220 行：条件判断；表达式为真时执行下面缩进代码块。
        if Path("pages/1_流程全景.py").exists():
            # 教学注释｜原第 221 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
            st.page_link("pages/1_流程全景.py", label="流程全景", icon="🗺️")
    # 教学注释｜原第 222 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except KeyError:
        # 教学注释｜原第 223 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        st.caption("页面导航将在完整应用启动后显示。")
    # 教学注释｜原第 224 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    st.divider()
    # 教学注释｜原第 225 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    st.caption(f"回答模型 · {settings.deepseek_model}")
    # 教学注释｜原第 226 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    st.caption(f"向量模型 · {settings.embedding_model}")
    # 教学注释｜原第 227 行：条件判断；表达式为真时执行下面缩进代码块。
    if st.button("清空当前对话", width="stretch"):
        # 教学注释｜原第 228 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        st.session_state.messages = []
        # 教学注释｜原第 229 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        st.rerun()

# 教学注释｜原第 231 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
# 顶部区域同时提供页面说明与右侧证据面板宽度控制。
# 教学注释｜原第 232 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
hero_left, hero_right = st.columns([4, 1.25], vertical_alignment="center")
# 教学注释｜原第 233 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
with hero_left:
    # 教学注释｜原第 234 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    st.markdown(
        # 教学注释｜原第 235 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """
        # 教学注释｜原第 236 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
        <div class="hero">
          # 教学注释｜原第 237 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
          <div class="eyebrow">Evidence-first RAG Workspace</div>
          # 教学注释｜原第 238 行：这是 app.py 中当前语句的一部分；结合缩进（10 个空格）判断它所属的函数、条件或数据结构。
          <h1>水务知识库问答</h1>
          # 教学注释｜原第 239 行：这是 app.py 中当前语句的一部分；结合缩进（10 个空格）判断它所属的函数、条件或数据结构。
          <p>回答、检索判断、引用片段与原文件在同一个工作台里完成。</p>
        # 教学注释｜原第 240 行：这是 app.py 中当前语句的一部分；结合缩进（8 个空格）判断它所属的函数、条件或数据结构。
        </div>
        # 教学注释｜原第 241 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """,
        # 教学注释｜原第 242 行：计算右侧表达式，并把结果保存到变量或字段 unsafe_allow_html。
        unsafe_allow_html=True,
    # 教学注释｜原第 243 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    )
# 教学注释｜原第 244 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
with hero_right:
    # 教学注释｜原第 245 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    st.segmented_control(
        # 教学注释｜原第 246 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
        "右侧知识库宽度",
        # 教学注释｜原第 247 行：计算右侧表达式，并把结果保存到变量或字段 options。
        options=["窄", "中", "宽"],
        # 教学注释｜原第 248 行：计算右侧表达式，并把结果保存到变量或字段 key。
        key="panel_width",
        # 教学注释｜原第 249 行：计算右侧表达式，并把结果保存到变量或字段 selection_mode。
        selection_mode="single",
    # 教学注释｜原第 250 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    )

# 教学注释｜原第 252 行：计算右侧表达式，并把结果保存到变量或字段 ratios。
ratios = {"窄": [3.15, 1], "中": [2.2, 1], "宽": [1.45, 1]}
# 教学注释｜原第 253 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
chat_column, knowledge_column = st.columns(ratios[st.session_state.panel_width], gap="large")

# 教学注释｜原第 255 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
with chat_column:
    # 教学注释｜原第 256 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    st.markdown('<div class="panel-title">智能问答</div>', unsafe_allow_html=True)
    # 教学注释｜原第 257 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    st.caption("系统会先检索，再判断证据是否足够；不足时自动改写查询并再检索一轮。")

    # 教学注释｜原第 259 行：条件判断；表达式为真时执行下面缩进代码块。
    if not st.session_state.messages:
        # 教学注释｜原第 260 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        st.markdown(
            # 教学注释｜原第 261 行：计算右侧表达式，并把结果保存到变量或字段 '<div class。
            '<div class="hint-card">可以问：水循环有哪些基本环节？如何区分产流机制？'
            # 教学注释｜原第 262 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
            "也可以追问上一轮回答。每条答案下方都能展开实际参考片段。</div>",
            # 教学注释｜原第 263 行：计算右侧表达式，并把结果保存到变量或字段 unsafe_allow_html。
            unsafe_allow_html=True,
        # 教学注释｜原第 264 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )

    # 教学注释｜原第 266 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
    # 每次 Streamlit 重跑都根据会话状态重放完整对话。
    # 教学注释｜原第 267 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
    for message_index, message in enumerate(st.session_state.messages):
        # 教学注释｜原第 268 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
        with st.chat_message(message["role"]):
            # 教学注释｜原第 269 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
            st.markdown(message["content"])
            # 教学注释｜原第 270 行：条件判断；表达式为真时执行下面缩进代码块。
            if message["role"] == "assistant":
                # 教学注释｜原第 271 行：这是 app.py 中当前语句的一部分；结合缩进（16 个空格）判断它所属的函数、条件或数据结构。
                show_search_trace(
                    # 教学注释｜原第 272 行：这是 app.py 中当前语句的一部分；结合缩进（20 个空格）判断它所属的函数、条件或数据结构。
                    message.get("rounds", []),
                    # 教学注释｜原第 273 行：这是 app.py 中当前语句的一部分；结合缩进（20 个空格）判断它所属的函数、条件或数据结构。
                    message.get("knowledge_base_sufficient", False),
                # 教学注释｜原第 274 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
                )
                # 教学注释｜原第 275 行：这是 app.py 中当前语句的一部分；结合缩进（16 个空格）判断它所属的函数、条件或数据结构。
                show_sources(message.get("sources", []), message_index)

    # 教学注释｜原第 277 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    question = st.chat_input("输入问题，按 Enter 发送")
    # 教学注释｜原第 278 行：条件判断；表达式为真时执行下面缩进代码块。
    if question:
        # 教学注释｜原第 279 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
        # 只传最近六条历史，既支持追问又限制模型上下文长度。
        # 教学注释｜原第 280 行：计算右侧表达式，并把结果保存到变量或字段 previous_history。
        previous_history = [
            # 教学注释｜原第 281 行：这是 app.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            {"role": item["role"], "content": item["content"]}
            # 教学注释｜原第 282 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
            for item in st.session_state.messages[-6:]
        # 教学注释｜原第 283 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        ]
        # 教学注释｜原第 284 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        st.session_state.messages.append({"role": "user", "content": question})
        # 教学注释｜原第 285 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
        with st.chat_message("user"):
            # 教学注释｜原第 286 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
            st.markdown(question)
        # 教学注释｜原第 287 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
        with st.chat_message("assistant"):
            # 教学注释｜原第 288 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
            try:
                # 教学注释｜原第 289 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
                with st.status("正在检索并判断证据是否充分……", expanded=True) as status:
                    # 教学注释｜原第 290 行：计算右侧表达式，并把结果保存到变量或字段 result。
                    result = service.answer_with_trace(question, history=previous_history)
                    # 教学注释｜原第 291 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
                    for item in result.rounds:
                        # 教学注释｜原第 292 行：计算右侧表达式，并把结果保存到变量或字段 action。
                        action = "停止检索" if item.sufficient else "继续补充检索"
                        # 教学注释｜原第 293 行：这是 app.py 中当前语句的一部分；结合缩进（24 个空格）判断它所属的函数、条件或数据结构。
                        status.write(f"第 {item.number} 轮：{item.reason}（{action}）")
                    # 教学注释｜原第 294 行：计算右侧表达式，并把结果保存到变量或字段 status.update(label。
                    status.update(label="回答已生成", state="complete", expanded=False)
                # 教学注释｜原第 295 行：计算右侧表达式，并把结果保存到变量或字段 answer。
                answer = result.answer
                # 教学注释｜原第 296 行：计算右侧表达式，并把结果保存到变量或字段 sources。
                sources = [item.to_dict() for item in result.sources]
                # 教学注释｜原第 297 行：计算右侧表达式，并把结果保存到变量或字段 rounds。
                rounds = [item.to_dict() for item in result.rounds]
                # 教学注释｜原第 298 行：计算右侧表达式，并把结果保存到变量或字段 sufficient。
                sufficient = result.knowledge_base_sufficient
                # 教学注释｜原第 299 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
                st.markdown(answer)
                # 教学注释｜原第 300 行：这是 app.py 中当前语句的一部分；结合缩进（16 个空格）判断它所属的函数、条件或数据结构。
                show_search_trace(rounds, sufficient)
                # 教学注释｜原第 301 行：这是 app.py 中当前语句的一部分；结合缩进（16 个空格）判断它所属的函数、条件或数据结构。
                show_sources(sources, len(st.session_state.messages))
            # 教学注释｜原第 302 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
            except Exception as error:
                # 教学注释｜原第 303 行：计算右侧表达式，并把结果保存到变量或字段 answer。
                answer = f"运行失败：{type(error).__name__}: {error}"
                # 教学注释｜原第 304 行：计算右侧表达式，并把结果保存到变量或字段 sources, rounds, sufficient。
                sources, rounds, sufficient = [], [], False
                # 教学注释｜原第 305 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
                st.error(answer)
        # 教学注释｜原第 306 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        st.session_state.messages.append(
            # 教学注释｜原第 307 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            {
                # 教学注释｜原第 308 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
                "role": "assistant",
                # 教学注释｜原第 309 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
                "content": answer,
                # 教学注释｜原第 310 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
                "sources": sources,
                # 教学注释｜原第 311 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
                "rounds": rounds,
                # 教学注释｜原第 312 行：这是字典中的一个键值项，用固定字段名保存结构化数据。
                "knowledge_base_sufficient": sufficient,
            # 教学注释｜原第 313 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
            }
        # 教学注释｜原第 314 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )

# 教学注释｜原第 316 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
with knowledge_column:
    # 教学注释｜原第 317 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    st.markdown('<div class="kb-shell">', unsafe_allow_html=True)
    # 教学注释｜原第 318 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    st.markdown('<div class="panel-title">知识库与证据</div>', unsafe_allow_html=True)
    # 教学注释｜原第 319 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    metric_a, metric_b = st.columns(2)
    # 教学注释｜原第 320 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    metric_a.metric("资料文件", service.stats["source_count"])
    # 教学注释｜原第 321 行：这是 app.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    metric_b.metric("索引片段", service.stats["chunk_count"])

    # 教学注释｜原第 323 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
    with st.expander("＋ 上传并加入知识库", expanded=False):
        # 教学注释｜原第 324 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        st.markdown(
            # 教学注释｜原第 325 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
            """
            # 教学注释｜原第 326 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
            <div class="hint-card">
              # 教学注释｜原第 327 行：这是 app.py 中当前语句的一部分；结合缩进（14 个空格）判断它所属的函数、条件或数据结构。
              <b>推荐上传</b>：PDF、Word、PPT、Excel、Markdown、TXT、CSV、HTML，
              # 教学注释｜原第 328 行：这是 app.py 中当前语句的一部分；结合缩进（14 个空格）判断它所属的函数、条件或数据结构。
              以及 PNG/JPG/WebP/TIFF 等图片。<br><br>
              # 教学注释｜原第 329 行：这是 app.py 中当前语句的一部分；结合缩进（14 个空格）判断它所属的函数、条件或数据结构。
              <b>图片建议</b>：文字清晰、方向端正、分辨率足够；图表若几乎没有文字，
              # 教学注释｜原第 330 行：这是 app.py 中当前语句的一部分；结合缩进（14 个空格）判断它所属的函数、条件或数据结构。
              请同时上传一份说明文字。扫描 PDF 会对无文字层页面做 OCR。<br><br>
              # 教学注释｜原第 331 行：这是 app.py 中当前语句的一部分；结合缩进（14 个空格）判断它所属的函数、条件或数据结构。
              <b>暂不支持</b>：加密文件与旧版 .doc/.ppt/.xls，请先另存为新版格式。
            # 教学注释｜原第 332 行：这是 app.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            </div>
            # 教学注释｜原第 333 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
            """,
            # 教学注释｜原第 334 行：计算右侧表达式，并把结果保存到变量或字段 unsafe_allow_html。
            unsafe_allow_html=True,
        # 教学注释｜原第 335 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
        # 教学注释｜原第 336 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        uploads = st.file_uploader(
            # 教学注释｜原第 337 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
            "选择一个或多个文件",
            # 教学注释｜原第 338 行：计算右侧表达式，并把结果保存到变量或字段 type。
            type=supported_upload_types(),
            # 教学注释｜原第 339 行：计算右侧表达式，并把结果保存到变量或字段 accept_multiple_files。
            accept_multiple_files=True,
            # 教学注释｜原第 340 行：计算右侧表达式，并把结果保存到变量或字段 help。
            help=f"单文件不超过 {settings.max_file_mb} MB；同名不同内容会自动保留两个版本。",
        # 教学注释｜原第 341 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
        # 教学注释｜原第 342 行：条件判断；表达式为真时执行下面缩进代码块。
        if st.button("保存并增量更新知识库", disabled=not uploads, width="stretch"):
            # 教学注释｜原第 343 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
            with st.status("正在接收文件并更新知识库……", expanded=True) as status:
                # 教学注释｜原第 344 行：计算右侧表达式，并把结果保存到变量或字段 outcomes。
                outcomes = save_uploaded_files(
                    # 教学注释｜原第 345 行：这是 app.py 中当前语句的一部分；结合缩进（20 个空格）判断它所属的函数、条件或数据结构。
                    list(uploads or []), settings.raw_dir, settings.max_file_mb
                # 教学注释｜原第 346 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
                )
                # 教学注释｜原第 347 行：for 循环：依次取出可迭代对象中的元素，并执行下面缩进代码。
                for outcome in outcomes:
                    # 教学注释｜原第 348 行：这是 app.py 中当前语句的一部分；结合缩进（20 个空格）判断它所属的函数、条件或数据结构。
                    status.write(f"{outcome.original_name}：{outcome.message}")
                # 教学注释｜原第 349 行：条件判断；表达式为真时执行下面缩进代码块。
                if any(item.status == "saved" for item in outcomes):
                    # 教学注释｜原第 350 行：计算右侧表达式，并把结果保存到变量或字段 summary。
                    summary = build_index(settings)
                    # 教学注释｜原第 351 行：这是 app.py 中当前语句的一部分；结合缩进（20 个空格）判断它所属的函数、条件或数据结构。
                    status.write(f"完成：{summary.file_count} 个文件，{summary.chunk_count} 个片段")
                    # 教学注释｜原第 352 行：这是 app.py 中当前语句的一部分；结合缩进（20 个空格）判断它所属的函数、条件或数据结构。
                    load_service.clear()
                # 教学注释｜原第 353 行：计算右侧表达式，并把结果保存到变量或字段 status.update(label。
                status.update(label="知识库更新完成", state="complete")
            # 教学注释｜原第 354 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
            st.rerun()

    # 教学注释｜原第 356 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
    # 右侧浏览区把“引用片段—文件内全部片段—原文件”串联起来。
    # 教学注释｜原第 357 行：计算右侧表达式，并把结果保存到变量或字段 source_paths。
    source_paths = [str(item["path"]) for item in service.sources]
    # 教学注释｜原第 358 行：条件判断；表达式为真时执行下面缩进代码块。
    if source_paths:
        # 教学注释｜原第 359 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        requested_path = st.session_state.selected_source_path
        # 教学注释｜原第 360 行：计算右侧表达式，并把结果保存到变量或字段 selected_index。
        selected_index = source_paths.index(requested_path) if requested_path in source_paths else 0
        # 教学注释｜原第 361 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        selected_path_text = st.selectbox(
            # 教学注释｜原第 362 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
            "浏览知识库原文",
            # 教学注释｜原第 363 行：计算右侧表达式，并把结果保存到变量或字段 options。
            options=source_paths,
            # 教学注释｜原第 364 行：计算右侧表达式，并把结果保存到变量或字段 index。
            index=selected_index,
            # 教学注释｜原第 365 行：计算右侧表达式，并把结果保存到变量或字段 format_func。
            format_func=source_label,
        # 教学注释｜原第 366 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
        # 教学注释｜原第 367 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        st.session_state.selected_source_path = selected_path_text
        # 教学注释｜原第 368 行：计算右侧表达式，并把结果保存到变量或字段 selected_path。
        selected_path = Path(selected_path_text)
        # 教学注释｜原第 369 行：计算右侧表达式，并把结果保存到变量或字段 file_chunks。
        file_chunks = [chunk for chunk in service.chunks if chunk.source_path == selected_path_text]
        # 教学注释｜原第 370 行：计算右侧表达式，并把结果保存到变量或字段 selected_chunk。
        selected_chunk = next(
            # 教学注释｜原第 371 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
            (chunk for chunk in file_chunks if chunk.id == st.session_state.selected_chunk_id),
            # 教学注释｜原第 372 行：这是 app.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            file_chunks[0] if file_chunks else None,
        # 教学注释｜原第 373 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
        )
        # 教学注释｜原第 374 行：条件判断；表达式为真时执行下面缩进代码块。
        if selected_chunk:
            # 教学注释｜原第 375 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
            st.caption(f"当前对照片段 · {selected_chunk.locator}")
        # 教学注释｜原第 376 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        fragment_tab, original_tab, all_chunks_tab = st.tabs(["参考片段", "原文预览", "本文件片段"])
        # 教学注释｜原第 377 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
        with fragment_tab:
            # 教学注释｜原第 378 行：条件判断；表达式为真时执行下面缩进代码块。
            if selected_chunk:
                # 教学注释｜原第 379 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
                st.code(selected_chunk.text, language="markdown", wrap_lines=True)
                # 教学注释｜原第 380 行：条件判断；表达式为真时执行下面缩进代码块。
                if selected_chunk.content_kind != "text":
                    # 教学注释｜原第 381 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
                    st.caption("该片段来自图片/OCR，请同时查看“原文预览”核对识别结果。")
            # 教学注释｜原第 382 行：前面所有条件都不成立时执行这一分支。
            else:
                # 教学注释｜原第 383 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
                st.info("该文件没有可显示的片段。")
        # 教学注释｜原第 384 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
        with original_tab:
            # 教学注释｜原第 385 行：这是 app.py 中当前语句的一部分；结合缩进（12 个空格）判断它所属的函数、条件或数据结构。
            show_original(selected_path, selected_chunk)
        # 教学注释｜原第 386 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
        with all_chunks_tab:
            # 教学注释｜原第 387 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
            st.caption(f"共 {len(file_chunks)} 个索引片段")
            # 教学注释｜原第 388 行：计算右侧表达式，并把结果保存到变量或字段 labels。
            labels = [f"{index + 1}. {chunk.locator}" for index, chunk in enumerate(file_chunks)]
            # 教学注释｜原第 389 行：条件判断；表达式为真时执行下面缩进代码块。
            if labels:
                # 教学注释｜原第 390 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
                chosen = st.selectbox(
                    # 教学注释｜原第 391 行：计算右侧表达式，并把结果保存到变量或字段 "定位片段", range(len(labels)), format_func。
                    "定位片段", range(len(labels)), format_func=lambda i: labels[i]
                # 教学注释｜原第 392 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
                )
                # 教学注释｜原第 393 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
                st.code(file_chunks[chosen].text, language="markdown", wrap_lines=True)
                # 教学注释｜原第 394 行：条件判断；表达式为真时执行下面缩进代码块。
                if st.button("设为当前对照片段", width="stretch"):
                    # 教学注释｜原第 395 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
                    st.session_state.selected_chunk_id = file_chunks[chosen].id
                    # 教学注释｜原第 396 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
                    st.rerun()
    # 教学注释｜原第 397 行：前面所有条件都不成立时执行这一分支。
    else:
        # 教学注释｜原第 398 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        st.info("知识库为空，请先上传资料。")
    # 教学注释｜原第 399 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    st.markdown("</div>", unsafe_allow_html=True)
