# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：pages/1_流程全景.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""面向非技术用户的 RAG 全流程交互画布。"""

# 教学注释｜原第 3 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 5 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import streamlit as st

# 教学注释｜原第 7 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
# 页面配置必须先于其他 Streamlit 页面元素创建。
# 教学注释｜原第 8 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
st.set_page_config(page_title="流程全景 · 澄源", page_icon="🗺️", layout="wide")

# 教学注释｜原第 10 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
# 仅调整画布容器和说明文字的外观，交互由下方内嵌页面负责。
# 教学注释｜原第 11 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
st.markdown(
    # 教学注释｜原第 12 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """
# 教学注释｜原第 13 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
<style>
  # 教学注释｜原第 14 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（2 个空格）判断它所属的函数、条件或数据结构。
  .block-container { max-width: 1680px; padding-top: 1.5rem; }
  # 教学注释｜原第 15 行：计算右侧表达式，并把结果保存到变量或字段 [data-testid。
  [data-testid="stSidebarNav"] { display: none; }
  # 教学注释｜原第 16 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（2 个空格）判断它所属的函数、条件或数据结构。
  .intro { color:#5c726e; max-width:900px; margin-bottom:.7rem; }
# 教学注释｜原第 17 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
</style>
# 教学注释｜原第 18 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
""",
    # 教学注释｜原第 19 行：计算右侧表达式，并把结果保存到变量或字段 unsafe_allow_html。
    unsafe_allow_html=True,
# 教学注释｜原第 20 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
)

# 教学注释｜原第 22 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
# 与主页面保持一致的精简导航。
# 教学注释｜原第 23 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
with st.sidebar:
    # 教学注释｜原第 24 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    st.markdown("### 💧 澄源")
    # 教学注释｜原第 25 行：开始可能失败的操作，异常会交给后面的 except 分支处理。
    try:
        # 教学注释｜原第 26 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        st.page_link("app.py", label="智能问答", icon="💬")
        # 教学注释｜原第 27 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        st.page_link("pages/1_流程全景.py", label="流程全景", icon="🗺️")
    # 教学注释｜原第 28 行：捕获指定异常，并把底层失败转换成当前层可以处理的结果或业务异常。
    except KeyError:
        # 教学注释｜原第 29 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
        st.caption("页面导航将在完整应用启动后显示。")

# 教学注释｜原第 31 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
st.title("整个知识问答流程，一张图看懂")
# 教学注释｜原第 32 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
st.markdown(
    # 教学注释｜原第 33 行：计算右侧表达式，并把结果保存到变量或字段 '<p class。
    '<p class="intro">拖动画布查看全貌，滚轮或右下角按钮可以缩放。绿色路径代表知识进入系统，'
    # 教学注释｜原第 34 行：这是字符串字面量，作为当前列表、元组、提示词或文档字符串的一部分。
    "蓝色路径代表用户提问；橙色节点是系统会主动做出的判断。</p>",
    # 教学注释｜原第 35 行：计算右侧表达式，并把结果保存到变量或字段 unsafe_allow_html。
    unsafe_allow_html=True,
# 教学注释｜原第 36 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
)

# 教学注释｜原第 38 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
# 流程图使用隔离的 HTML 画布实现拖动与缩放，避免影响 Streamlit 主页面状态。
# 教学注释｜原第 39 行：定义模块级常量；全大写是约定，表示运行中不应随意修改。
FLOW_CANVAS = r"""
# 教学注释｜原第 40 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
<!doctype html>
# 教学注释｜原第 41 行：计算右侧表达式，并把结果保存到变量或字段 <html lang。
<html lang="zh-CN">
# 教学注释｜原第 42 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
<head>
# 教学注释｜原第 43 行：计算右侧表达式，并把结果保存到变量或字段 <meta charset。
<meta charset="utf-8" />
# 教学注释｜原第 44 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
<style>
  # 教学注释｜原第 45 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（2 个空格）判断它所属的函数、条件或数据结构。
  /* 画布、泳道、节点、连线与控制按钮的视觉规则。 */
  # 教学注释｜原第 46 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（2 个空格）判断它所属的函数、条件或数据结构。
  *{box-sizing:border-box} body{margin:0;font-family:"Microsoft YaHei",system-ui,sans-serif;background:#f5faf9;color:#17322e;overflow:hidden}
  # 教学注释｜原第 47 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
  #viewport{height:760px;border:1px solid #d7e7e3;border-radius:18px;background-color:#f8fcfb;
    # 教学注释｜原第 48 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    background-image:radial-gradient(#c9ddd8 1px,transparent 1px);background-size:22px 22px;overflow:hidden;position:relative;cursor:grab}
  # 教学注释｜原第 49 行：这是正式源码已有的说明性注释，Python 执行时会忽略。
  #viewport.dragging{cursor:grabbing}.canvas{position:absolute;width:1560px;height:850px;transform-origin:0 0;left:0;top:0}
  # 教学注释｜原第 50 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（2 个空格）判断它所属的函数、条件或数据结构。
  .lane{position:absolute;left:45px;width:1470px;border-radius:18px;border:1px solid #d9e8e5;background:rgba(255,255,255,.76)}
  # 教学注释｜原第 51 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（2 个空格）判断它所属的函数、条件或数据结构。
  .lane.data{top:38px;height:280px}.lane.query{top:350px;height:390px}.lane-title{position:absolute;left:24px;top:17px;font-size:14px;font-weight:800;letter-spacing:.08em}
  # 教学注释｜原第 52 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（2 个空格）判断它所属的函数、条件或数据结构。
  .lane.data .lane-title{color:#087f73}.lane.query .lane-title{color:#286aa6}
  # 教学注释｜原第 53 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（2 个空格）判断它所属的函数、条件或数据结构。
  .node{position:absolute;width:170px;min-height:88px;padding:14px 14px;border-radius:15px;background:white;border:1px solid #bcd8d2;
    # 教学注释｜原第 54 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    box-shadow:0 8px 22px rgba(30,77,69,.08);z-index:2}.node h3{font-size:15px;margin:0 0 7px}.node p{font-size:12px;line-height:1.5;margin:0;color:#607773}
  # 教学注释｜原第 55 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（2 个空格）判断它所属的函数、条件或数据结构。
  .data-node{border-top:4px solid #0b8c7d}.query-node{border-top:4px solid #397eb9}.judge{border-top:4px solid #d88324;background:#fffaf3}.answer{border-top:4px solid #7a5fb3}
  # 教学注释｜原第 56 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（2 个空格）判断它所属的函数、条件或数据结构。
  .arrow{position:absolute;height:2px;background:#8dbdb4;z-index:1}.arrow.blue{background:#8eb6d7}.arrow.orange{background:#d8a366}
  # 教学注释｜原第 57 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（2 个空格）判断它所属的函数、条件或数据结构。
  .arrow:after{content:"";position:absolute;right:-1px;top:-4px;border-left:8px solid currentColor;border-top:5px solid transparent;border-bottom:5px solid transparent;color:#8dbdb4}
  # 教学注释｜原第 58 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（2 个空格）判断它所属的函数、条件或数据结构。
  .arrow.blue:after{color:#8eb6d7}.arrow.orange:after{color:#d8a366}.arrow.down{width:2px;height:55px}.arrow.down:after{right:-4px;top:auto;bottom:-1px;border-left:5px solid transparent;border-right:5px solid transparent;border-top:8px solid currentColor;border-bottom:0}
  # 教学注释｜原第 59 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（2 个空格）判断它所属的函数、条件或数据结构。
  .loop{position:absolute;border:2px dashed #d8a366;border-left:0;border-radius:0 18px 18px 0;z-index:1}.loop:after{content:"";position:absolute;left:-6px;bottom:-5px;border-right:8px solid #d8a366;border-top:5px solid transparent;border-bottom:5px solid transparent}
  # 教学注释｜原第 60 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（2 个空格）判断它所属的函数、条件或数据结构。
  .tag{display:inline-block;font-size:10px;padding:2px 7px;border-radius:20px;background:#e8f6f2;color:#087f73;margin-bottom:6px}.judge .tag{background:#fff0dc;color:#a65f12}.answer .tag{background:#eee9f8;color:#664c9f}
  # 教学注释｜原第 61 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（2 个空格）判断它所属的函数、条件或数据结构。
  .legend{position:absolute;left:64px;bottom:26px;background:#fff;border:1px solid #d8e7e4;border-radius:12px;padding:10px 14px;font-size:12px;color:#58716c;z-index:4}
  # 教学注释｜原第 62 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（2 个空格）判断它所属的函数、条件或数据结构。
  .dot{display:inline-block;width:9px;height:9px;border-radius:99px;margin:0 5px 0 12px}.dot:first-child{margin-left:0}.green{background:#0b8c7d}.blue-dot{background:#397eb9}.orange-dot{background:#d88324}.purple{background:#7a5fb3}
  # 教学注释｜原第 63 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（2 个空格）判断它所属的函数、条件或数据结构。
  .controls{position:absolute;right:18px;bottom:18px;display:flex;gap:7px;z-index:6}.controls button{width:38px;height:38px;border:1px solid #c9dcd8;border-radius:10px;background:#fff;color:#244640;font-size:18px;cursor:pointer;box-shadow:0 3px 12px rgba(30,77,69,.1)}.controls button.fit{width:58px;font-size:12px;font-weight:700}
# 教学注释｜原第 64 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
</style>
# 教学注释｜原第 65 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
</head>
# 教学注释｜原第 66 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
<body>
# 教学注释｜原第 67 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
<!-- 数据入库和问题回答两条泳道共享同一可缩放画布。 -->
# 教学注释｜原第 68 行：计算右侧表达式，并把结果保存到变量或字段 <div id。
<div id="viewport" aria-label="可拖动缩放的知识库问答流程图">
  # 教学注释｜原第 69 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
  <div class="canvas" id="canvas">
    # 教学注释｜原第 70 行：计算右侧表达式，并把结果保存到变量或字段 <section class。
    <section class="lane data"><div class="lane-title">A · 资料怎样进入知识库</div></section>
    # 教学注释｜原第 71 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="node data-node" style="left:90px;top:115px"><span class="tag">资料入口</span><h3>上传或资料目录</h3><p>PDF、Office、网页、表格、文本与常见图片。</p></div>
    # 教学注释｜原第 72 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="node data-node" style="left:315px;top:115px"><span class="tag">安全检查</span><h3>格式与大小校验</h3><p>拒绝加密、旧格式或超限文件，同名文件不被覆盖。</p></div>
    # 教学注释｜原第 73 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="node data-node" style="left:540px;top:115px"><span class="tag">多格式解析</span><h3>提取文字与位置</h3><p>保留章节、页码、幻灯片、工作表和行号。</p></div>
    # 教学注释｜原第 74 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="node data-node" style="left:765px;top:115px"><span class="tag">图像能力</span><h3>图片与扫描页 OCR</h3><p>识别图中文字，同时保留原图用于人工对照。</p></div>
    # 教学注释｜原第 75 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="node data-node" style="left:990px;top:115px"><span class="tag">知识切片</span><h3>分段与上下文重叠</h3><p>把长资料切成可检索片段，避免语义被硬截断。</p></div>
    # 教学注释｜原第 76 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="node data-node" style="left:1215px;top:115px"><span class="tag">本地资产</span><h3>向量索引</h3><p>向量与关键词共同索引，原文件始终留在本机。</p></div>
    # 教学注释｜原第 77 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="arrow" style="left:260px;top:159px;width:55px"></div><div class="arrow" style="left:485px;top:159px;width:55px"></div>
    # 教学注释｜原第 78 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="arrow" style="left:710px;top:159px;width:55px"></div><div class="arrow" style="left:935px;top:159px;width:55px"></div><div class="arrow" style="left:1160px;top:159px;width:55px"></div>

    # 教学注释｜原第 80 行：计算右侧表达式，并把结果保存到变量或字段 <section class。
    <section class="lane query"><div class="lane-title">B · 一个问题怎样变成可核对的答案</div></section>
    # 教学注释｜原第 81 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="node query-node" style="left:90px;top:440px"><span class="tag">用户输入</span><h3>自然语言问题</h3><p>也会结合最近对话，理解“它”“上一条”等追问。</p></div>
    # 教学注释｜原第 82 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="node query-node" style="left:315px;top:440px"><span class="tag">第一轮</span><h3>混合检索</h3><p>语义向量负责“意思相近”，关键词负责“字面精确”。</p></div>
    # 教学注释｜原第 83 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="node judge" style="left:540px;top:440px"><span class="tag">主动判断</span><h3>证据足够吗？</h3><p>检查对象、条件、结论是否都被片段覆盖。</p></div>
    # 教学注释｜原第 84 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="node query-node" style="left:765px;top:560px"><span class="tag">第二轮</span><h3>改写后再检索</h3><p>若不足，换一个更适合检索的说法再查一次。</p></div>
    # 教学注释｜原第 85 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="node query-node" style="left:765px;top:440px"><span class="tag">证据整理</span><h3>去重与合并</h3><p>保留更相关的片段，并重新统一引用编号。</p></div>
    # 教学注释｜原第 86 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="node answer" style="left:990px;top:440px"><span class="tag">受控生成</span><h3>组织最终回答</h3><p>知识库结论必须带引用；资料冲突会分别说明。</p></div>
    # 教学注释｜原第 87 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="node answer" style="left:1215px;top:410px"><span class="tag">可核验</span><h3>答案 + 引用对照</h3><p>展开片段，并在右侧同步查看原文或原图。</p></div>
    # 教学注释｜原第 88 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="node judge" style="left:1215px;top:540px"><span class="tag">诚实边界</span><h3>知识库外补充</h3><p>明确标注“模型补充”，不伪装成知识库证据。</p></div>
    # 教学注释｜原第 89 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="arrow blue" style="left:260px;top:484px;width:55px"></div><div class="arrow blue" style="left:485px;top:484px;width:55px"></div><div class="arrow blue" style="left:710px;top:484px;width:55px"></div><div class="arrow blue" style="left:935px;top:484px;width:55px"></div><div class="arrow blue" style="left:1160px;top:484px;width:55px"></div>
    # 教学注释｜原第 90 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="arrow orange down" style="left:625px;top:528px"></div><div class="arrow orange" style="left:625px;top:604px;width:140px"></div>
    # 教学注释｜原第 91 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="loop" style="left:850px;top:528px;width:75px;height:96px"></div>
    # 教学注释｜原第 92 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="arrow orange down" style="left:1300px;top:498px;height:42px"></div>
    # 教学注释｜原第 93 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
    <div class="legend"><span class="dot green"></span>资料处理 <span class="dot blue-dot"></span>问题检索 <span class="dot orange-dot"></span>系统判断 <span class="dot purple"></span>答案输出</div>
  # 教学注释｜原第 94 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（2 个空格）判断它所属的函数、条件或数据结构。
  </div>
  # 教学注释｜原第 95 行：计算右侧表达式，并把结果保存到变量或字段 <div class。
  <div class="controls"><button id="minus" aria-label="缩小">−</button><button id="plus" aria-label="放大">＋</button><button class="fit" id="fit">适应</button></div>
# 教学注释｜原第 96 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
</div>
# 教学注释｜原第 97 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
<script>
# 教学注释｜原第 98 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
// 保存视口平移、缩放和拖动状态；所有坐标均相对画布左上角。
# 教学注释｜原第 99 行：计算右侧表达式，并把结果保存到变量或字段 const viewport。
const viewport=document.getElementById('viewport'), canvas=document.getElementById('canvas');
# 教学注释｜原第 100 行：计算右侧表达式，并把结果保存到变量或字段 let scale。
let scale=.82, x=20, y=10, dragging=false, startX=0, startY=0;
# 教学注释｜原第 101 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
// 将当前状态一次性同步到 CSS transform。
# 教学注释｜原第 102 行：计算右侧表达式，并把结果保存到变量或字段 function apply(){canvas.style.transform。
function apply(){canvas.style.transform=`translate(${x}px,${y}px) scale(${scale})`}
# 教学注释｜原第 103 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
// 计算能完整容纳流程图的缩放比例并居中。
# 教学注释｜原第 104 行：计算右侧表达式，并把结果保存到变量或字段 function fit(){const sx。
function fit(){const sx=(viewport.clientWidth-30)/1560, sy=(viewport.clientHeight-30)/850;scale=Math.min(sx,sy,1);x=(viewport.clientWidth-1560*scale)/2;y=(viewport.clientHeight-850*scale)/2;apply()}
# 教学注释｜原第 105 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
// 以鼠标位置或视口中心为缩放锚点，并限制最大最小比例。
# 教学注释｜原第 106 行：计算右侧表达式，并把结果保存到变量或字段 function zoom(delta,cx。
function zoom(delta,cx=viewport.clientWidth/2,cy=viewport.clientHeight/2){const old=scale;scale=Math.max(.42,Math.min(1.45,scale+delta));x=cx-(cx-x)*(scale/old);y=cy-(cy-y)*(scale/old);apply()}
# 教学注释｜原第 107 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
// 注册滚轮缩放、指针拖动和三个控制按钮。
# 教学注释｜原第 108 行：计算右侧表达式，并把结果保存到变量或字段 viewport.addEventListener('wheel',e。
viewport.addEventListener('wheel',e=>{e.preventDefault();const r=viewport.getBoundingClientRect();zoom(e.deltaY<0?.08:-.08,e.clientX-r.left,e.clientY-r.top)},{passive:false});
# 教学注释｜原第 109 行：计算右侧表达式，并把结果保存到变量或字段 viewport.addEventListener('pointerdown',e。
viewport.addEventListener('pointerdown',e=>{if(e.target.tagName==='BUTTON')return;dragging=true;startX=e.clientX-x;startY=e.clientY-y;viewport.classList.add('dragging');viewport.setPointerCapture(e.pointerId)});
# 教学注释｜原第 110 行：计算右侧表达式，并把结果保存到变量或字段 viewport.addEventListener('pointermove',e。
viewport.addEventListener('pointermove',e=>{if(!dragging)return;x=e.clientX-startX;y=e.clientY-startY;apply()});
# 教学注释｜原第 111 行：计算右侧表达式，并把结果保存到变量或字段 viewport.addEventListener('pointerup',()。
viewport.addEventListener('pointerup',()=>{dragging=false;viewport.classList.remove('dragging')});
# 教学注释｜原第 112 行：计算右侧表达式，并把结果保存到变量或字段 document.getElementById('plus').onclick。
document.getElementById('plus').onclick=()=>zoom(.1);document.getElementById('minus').onclick=()=>zoom(-.1);document.getElementById('fit').onclick=fit;
# 教学注释｜原第 113 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
window.addEventListener('resize',fit);fit();
# 教学注释｜原第 114 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
</script>
# 教学注释｜原第 115 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（0 个空格）判断它所属的函数、条件或数据结构。
</body></html>
# 教学注释｜原第 116 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""

# 教学注释｜原第 118 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
# st.iframe 隔离内部样式与脚本，并允许键盘用户通过 Tab 聚焦画布。
# 教学注释｜原第 119 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
st.iframe(FLOW_CANVAS, height=780, width="stretch", tab_index=0)

# 教学注释｜原第 121 行：进入上下文管理器；离开代码块时自动关闭文件或释放资源。
with st.expander("这张图里最重要的三个保障", expanded=True):
    # 教学注释｜原第 122 行：调用 Streamlit 原生 API，在网页上创建组件、显示内容或更新会话状态。
    col1, col2, col3 = st.columns(3)
    # 教学注释｜原第 123 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    col1.markdown("**不会只检索一次**\n\n第一轮证据不足时，系统会改写问题并再检索。")
    # 教学注释｜原第 124 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    col2.markdown("**不会混淆证据来源**\n\n知识库内容带引用，模型补充会单独标记。")
    # 教学注释｜原第 125 行：这是 pages/1_流程全景.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    col3.markdown("**不会只给结论**\n\n每条引用都能回到片段、原文、PDF 页面或原图核对。")
