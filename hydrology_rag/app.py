"""Streamlit 主页面：对话、知识库管理、证据与原文对照。"""

from __future__ import annotations

import os
from pathlib import Path

import streamlit as st

from rag_core.indexer import build_index
from rag_core.knowledge_base import save_uploaded_files, supported_upload_types
from rag_core.loaders import IMAGE_EXTENSIONS, load_document, read_text
from rag_core.service import RAGService
from rag_core.settings import load_settings

# 页面配置必须在其他 Streamlit 命令之前执行。
st.set_page_config(
    page_title="澄源 · 水务知识库",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 这组样式只负责品牌色和信息层级，不承载业务交互。
st.markdown(
    """
<style>
    :root { --ink:#15302d; --muted:#607773; --line:#dce9e6; --brand:#087f73; --wash:#f4faf8; }
    .stApp { background: linear-gradient(180deg, #f8fcfb 0%, #ffffff 28%); color: var(--ink); }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stSidebarNav"] { display: none; }
    .block-container { max-width: 1760px; padding-top: 1.25rem; padding-bottom: 3rem; }
    h1, h2, h3 { letter-spacing: -0.02em; }
    .hero { padding: 1.15rem 1.35rem; border: 1px solid var(--line); border-radius: 18px;
            background: linear-gradient(125deg, #ffffff 0%, #eef9f6 100%); margin-bottom: .8rem; }
    .eyebrow { color: var(--brand); font-size: .78rem; font-weight: 700; letter-spacing: .11em; text-transform: uppercase; }
    .hero h1 { margin: .25rem 0 .2rem; font-size: 2rem; }
    .hero p { color: var(--muted); margin: 0; }
    .panel-title { font-size: 1.02rem; font-weight: 720; margin-bottom: .2rem; }
    .hint-card { border: 1px solid #cfe6e1; background: #f3fbf9; border-radius: 13px; padding: .8rem .9rem; color: #365c56; font-size: .88rem; }
    .source-meta { color: var(--muted); font-size: .82rem; }
    [data-testid="stChatMessage"] { border: 1px solid #e2ecea; border-radius: 16px; padding: .25rem .65rem; background: rgba(255,255,255,.9); }
    [data-testid="stExpander"] { border-color: #dce9e6; border-radius: 12px; background: #fff; }
    [data-testid="stFileUploaderDropzone"] { background: #f5fbf9; border-color: #a8d3cb; }
    div[data-testid="stMetric"] { border: 1px solid var(--line); border-radius: 12px; padding: .45rem .65rem; background: #fff; }
    .kb-shell { border-left: 1px solid var(--line); padding-left: .4rem; }
    .status-ok { color:#087f73; font-weight:650; }
    .status-gap { color:#ad6417; font-weight:650; }
</style>
""",
    unsafe_allow_html=True,
)

settings = load_settings()


def index_stamp() -> tuple[int, int]:
    """返回索引文件时间戳，用作服务缓存的失效标记。"""
    chunks_stamp = settings.chunks_file.stat().st_mtime_ns if settings.chunks_file.exists() else 0
    vectors_stamp = (
        settings.embeddings_file.stat().st_mtime_ns if settings.embeddings_file.exists() else 0
    )
    return chunks_stamp, vectors_stamp


@st.cache_resource(show_spinner="正在加载本地向量模型与知识库……")
def load_service(_stamp: tuple[int, int]) -> RAGService:
    """加载并缓存向量模型与 RAG 服务；时间戳变化时自动重建。"""
    return RAGService.create(settings)


@st.cache_data(show_spinner=False)
def pdf_page_png(path_text: str, page_number: int, modified_ns: int) -> bytes:
    """把指定 PDF 页渲染为供网页预览的 PNG 字节。"""
    # modified_ns 只参与 Streamlit 缓存键，不参与渲染计算。
    del modified_ns
    import pymupdf

    with pymupdf.open(path_text) as document:
        page = document.load_page(max(0, page_number - 1))
        return page.get_pixmap(dpi=135, alpha=False).tobytes("png")


@st.cache_data(show_spinner=False)
def extracted_preview(path_text: str, modified_ns: int) -> str:
    """提取非 PDF 文件的可读文本并缓存预览结果。"""
    # 文件修改时间变化后，Streamlit 会自动生成新的缓存条目。
    del modified_ns
    path = Path(path_text)
    if path.suffix.lower() in {".md", ".markdown", ".txt", ".csv", ".tsv", ".html", ".htm"}:
        return read_text(path)
    result = load_document(path, ocr_enabled=False)
    return "\n\n".join(f"## {part.locator}\n{part.text}" for part in result.parts)


def source_label(path_text: str) -> str:
    """把完整文件路径格式化为简洁的下拉选项标签。"""
    path = Path(path_text)
    return f"{path.name}  ·  {path.suffix.lower().lstrip('.').upper() or 'FILE'}"


def chunk_from_dict(payload: dict) -> dict:
    """兼容“裸片段”和“检索结果内嵌片段”两种字典结构。"""
    return payload.get("chunk", payload)


def show_search_trace(rounds: list[dict], sufficient: bool) -> None:
    """展示每轮查询、判断理由和最终证据充分性。"""
    with st.expander(f"检索过程 · {len(rounds)} 轮", expanded=False):
        for item in rounds:
            marker = "✓ 已足够" if item["sufficient"] else "↻ 需要补充"
            st.markdown(f"**第 {item['number']} 轮 · {marker}**")
            st.caption(f"检索式：{item['query']}")
            st.write(item["reason"])
        css_class = "status-ok" if sufficient else "status-gap"
        conclusion = "知识库证据足以回答" if sufficient else "知识库仍不完整，答案已区分模型补充"
        st.markdown(f'<span class="{css_class}">{conclusion}</span>', unsafe_allow_html=True)


def show_sources(sources: list[dict], message_index: int) -> None:
    """渲染答案引用片段，并允许用户将片段送到右侧原文区。"""
    if not sources:
        st.caption("本次没有命中知识库片段。")
        return
    st.caption(f"参考片段 · {len(sources)} 条，可展开原文或送到右侧对照")
    for source in sources:
        chunk = chunk_from_dict(source)
        rank = source["rank"]
        kind = "🖼️" if chunk.get("content_kind", "text") != "text" else "📄"
        title = f"{kind} 资料{rank} · {chunk['source']} · {chunk['locator']}"
        with st.expander(title, expanded=False):
            st.markdown(
                f"<span class='source-meta'>综合 {source['score']:.3f} · "
                f"向量 {source['vector_score']:.3f} · 关键词 {source['keyword_score']:.3f}</span>",
                unsafe_allow_html=True,
            )
            st.code(chunk["text"], language="markdown", wrap_lines=True)
            if st.button(
                "在右侧打开片段与原文",
                key=f"open-source-{message_index}-{rank}-{chunk['id']}",
                width="stretch",
            ):
                st.session_state.selected_source_path = chunk["source_path"]
                st.session_state.selected_chunk_id = chunk["id"]


def open_with_desktop(path: Path) -> None:
    """使用 Windows 文件关联的默认桌面程序打开原文件。"""
    if os.name != "nt":
        raise RuntimeError("当前系统不支持调用 Windows 默认程序。")
    os.startfile(path)  # type: ignore[attr-defined]


def show_original(path: Path, selected_chunk: object | None) -> None:
    """根据文件类型渲染图片、PDF 页或提取后的文本预览。"""
    if not path.exists():
        st.warning("原文件已被移动或删除，索引中的片段仍可查看。")
        return

    suffix = path.suffix.lower()
    media_page = getattr(selected_chunk, "media_page", None) if selected_chunk else None
    if suffix in IMAGE_EXTENSIONS:
        st.image(str(path), caption=path.name, width="stretch")
    elif suffix == ".pdf":
        page_number = media_page or 1
        try:
            st.image(
                pdf_page_png(str(path), page_number, path.stat().st_mtime_ns),
                caption=f"{path.name} · 第 {page_number} 页",
                width="stretch",
            )
        except Exception as error:
            st.warning(f"PDF 页面预览失败：{error}")
    else:
        try:
            preview = extracted_preview(str(path), path.stat().st_mtime_ns)
            st.text_area(
                "提取后的原文",
                value=preview[:80_000],
                height=430,
                disabled=True,
                label_visibility="collapsed",
            )
            if len(preview) > 80_000:
                st.caption("网页预览显示前 80,000 字符；可用下方按钮打开完整原文件。")
        except Exception as error:
            st.warning(f"原文预览失败：{error}")

    st.code(str(path), language=None, wrap_lines=True)
    if st.button("用本机默认程序打开原文件", width="stretch", key=f"desktop-{path}"):
        try:
            open_with_desktop(path)
            st.toast("已请求本机默认程序打开文件")
        except Exception as error:
            st.error(f"无法打开：{error}")


# 索引或模型加载失败时直接终止本次页面执行，避免后续访问空服务。
try:
    service = load_service(index_stamp())
except Exception as error:
    st.error(f"知识库加载失败：{error}")
    st.info("请关闭网页后重新双击“启动知识库问答.bat”，启动器会自动建库。")
    st.stop()

# 集中初始化当前浏览器会话的状态，避免组件重跑时丢失对话与选中项。
st.session_state.setdefault("messages", [])
st.session_state.setdefault(
    "selected_source_path", service.sources[0]["path"] if service.sources else ""
)
st.session_state.setdefault("selected_chunk_id", "")
st.session_state.setdefault("panel_width", "中")

# 侧栏只放全局导航、模型信息和对话级操作。
with st.sidebar:
    st.markdown("### 💧 澄源")
    st.caption("可追溯的水务知识问答")
    try:
        st.page_link("app.py", label="智能问答", icon="💬")
        if Path("pages/1_流程全景.py").exists():
            st.page_link("pages/1_流程全景.py", label="流程全景", icon="🗺️")
    except KeyError:
        st.caption("页面导航将在完整应用启动后显示。")
    st.divider()
    st.caption(f"回答模型 · {settings.deepseek_model}")
    st.caption(f"向量模型 · {settings.embedding_model}")
    if st.button("清空当前对话", width="stretch"):
        st.session_state.messages = []
        st.rerun()

# 顶部区域同时提供页面说明与右侧证据面板宽度控制。
hero_left, hero_right = st.columns([4, 1.25], vertical_alignment="center")
with hero_left:
    st.markdown(
        """
        <div class="hero">
          <div class="eyebrow">Evidence-first RAG Workspace</div>
          <h1>水务知识库问答</h1>
          <p>回答、检索判断、引用片段与原文件在同一个工作台里完成。</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with hero_right:
    st.segmented_control(
        "右侧知识库宽度",
        options=["窄", "中", "宽"],
        key="panel_width",
        selection_mode="single",
    )

ratios = {"窄": [3.15, 1], "中": [2.2, 1], "宽": [1.45, 1]}
chat_column, knowledge_column = st.columns(ratios[st.session_state.panel_width], gap="large")

with chat_column:
    st.markdown('<div class="panel-title">智能问答</div>', unsafe_allow_html=True)
    st.caption("系统会先检索，再判断证据是否足够；不足时自动改写查询并再检索一轮。")

    if not st.session_state.messages:
        st.markdown(
            '<div class="hint-card">可以问：水循环有哪些基本环节？如何区分产流机制？'
            "也可以追问上一轮回答。每条答案下方都能展开实际参考片段。</div>",
            unsafe_allow_html=True,
        )

    # 每次 Streamlit 重跑都根据会话状态重放完整对话。
    for message_index, message in enumerate(st.session_state.messages):
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if message["role"] == "assistant":
                show_search_trace(
                    message.get("rounds", []),
                    message.get("knowledge_base_sufficient", False),
                )
                show_sources(message.get("sources", []), message_index)

    question = st.chat_input("输入问题，按 Enter 发送")
    if question:
        # 只传最近六条历史，既支持追问又限制模型上下文长度。
        previous_history = [
            {"role": item["role"], "content": item["content"]}
            for item in st.session_state.messages[-6:]
        ]
        st.session_state.messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)
        with st.chat_message("assistant"):
            try:
                with st.status("正在检索并判断证据是否充分……", expanded=True) as status:
                    result = service.answer_with_trace(question, history=previous_history)
                    for item in result.rounds:
                        action = "停止检索" if item.sufficient else "继续补充检索"
                        status.write(f"第 {item.number} 轮：{item.reason}（{action}）")
                    status.update(label="回答已生成", state="complete", expanded=False)
                answer = result.answer
                sources = [item.to_dict() for item in result.sources]
                rounds = [item.to_dict() for item in result.rounds]
                sufficient = result.knowledge_base_sufficient
                st.markdown(answer)
                show_search_trace(rounds, sufficient)
                show_sources(sources, len(st.session_state.messages))
            except Exception as error:
                answer = f"运行失败：{type(error).__name__}: {error}"
                sources, rounds, sufficient = [], [], False
                st.error(answer)
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer,
                "sources": sources,
                "rounds": rounds,
                "knowledge_base_sufficient": sufficient,
            }
        )

with knowledge_column:
    st.markdown('<div class="kb-shell">', unsafe_allow_html=True)
    st.markdown('<div class="panel-title">知识库与证据</div>', unsafe_allow_html=True)
    metric_a, metric_b = st.columns(2)
    metric_a.metric("资料文件", service.stats["source_count"])
    metric_b.metric("索引片段", service.stats["chunk_count"])

    with st.expander("＋ 上传并加入知识库", expanded=False):
        st.markdown(
            """
            <div class="hint-card">
              <b>推荐上传</b>：PDF、Word、PPT、Excel、Markdown、TXT、CSV、HTML，
              以及 PNG/JPG/WebP/TIFF 等图片。<br><br>
              <b>图片建议</b>：文字清晰、方向端正、分辨率足够；图表若几乎没有文字，
              请同时上传一份说明文字。扫描 PDF 会对无文字层页面做 OCR。<br><br>
              <b>暂不支持</b>：加密文件与旧版 .doc/.ppt/.xls，请先另存为新版格式。
            </div>
            """,
            unsafe_allow_html=True,
        )
        uploads = st.file_uploader(
            "选择一个或多个文件",
            type=supported_upload_types(),
            accept_multiple_files=True,
            help=f"单文件不超过 {settings.max_file_mb} MB；同名不同内容会自动保留两个版本。",
        )
        if st.button("保存并增量更新知识库", disabled=not uploads, width="stretch"):
            with st.status("正在接收文件并更新知识库……", expanded=True) as status:
                outcomes = save_uploaded_files(
                    list(uploads or []), settings.raw_dir, settings.max_file_mb
                )
                for outcome in outcomes:
                    status.write(f"{outcome.original_name}：{outcome.message}")
                if any(item.status == "saved" for item in outcomes):
                    summary = build_index(settings)
                    status.write(f"完成：{summary.file_count} 个文件，{summary.chunk_count} 个片段")
                    load_service.clear()
                status.update(label="知识库更新完成", state="complete")
            st.rerun()

    # 右侧浏览区把“引用片段—文件内全部片段—原文件”串联起来。
    source_paths = [str(item["path"]) for item in service.sources]
    if source_paths:
        requested_path = st.session_state.selected_source_path
        selected_index = source_paths.index(requested_path) if requested_path in source_paths else 0
        selected_path_text = st.selectbox(
            "浏览知识库原文",
            options=source_paths,
            index=selected_index,
            format_func=source_label,
        )
        st.session_state.selected_source_path = selected_path_text
        selected_path = Path(selected_path_text)
        file_chunks = [chunk for chunk in service.chunks if chunk.source_path == selected_path_text]
        selected_chunk = next(
            (chunk for chunk in file_chunks if chunk.id == st.session_state.selected_chunk_id),
            file_chunks[0] if file_chunks else None,
        )
        if selected_chunk:
            st.caption(f"当前对照片段 · {selected_chunk.locator}")
        fragment_tab, original_tab, all_chunks_tab = st.tabs(["参考片段", "原文预览", "本文件片段"])
        with fragment_tab:
            if selected_chunk:
                st.code(selected_chunk.text, language="markdown", wrap_lines=True)
                if selected_chunk.content_kind != "text":
                    st.caption("该片段来自图片/OCR，请同时查看“原文预览”核对识别结果。")
            else:
                st.info("该文件没有可显示的片段。")
        with original_tab:
            show_original(selected_path, selected_chunk)
        with all_chunks_tab:
            st.caption(f"共 {len(file_chunks)} 个索引片段")
            labels = [f"{index + 1}. {chunk.locator}" for index, chunk in enumerate(file_chunks)]
            if labels:
                chosen = st.selectbox(
                    "定位片段", range(len(labels)), format_func=lambda i: labels[i]
                )
                st.code(file_chunks[chosen].text, language="markdown", wrap_lines=True)
                if st.button("设为当前对照片段", width="stretch"):
                    st.session_state.selected_chunk_id = file_chunks[chosen].id
                    st.rerun()
    else:
        st.info("知识库为空，请先上传资料。")
    st.markdown("</div>", unsafe_allow_html=True)
