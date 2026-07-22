"""面向非技术用户的 RAG 全流程交互画布。"""

from __future__ import annotations

import streamlit as st

# 页面配置必须先于其他 Streamlit 页面元素创建。
st.set_page_config(page_title="流程全景 · 澄源", page_icon="🗺️", layout="wide")

# 仅调整画布容器和说明文字的外观，交互由下方内嵌页面负责。
st.markdown(
    """
<style>
  .block-container { max-width: 1680px; padding-top: 1.5rem; }
  [data-testid="stSidebarNav"] { display: none; }
  .intro { color:#5c726e; max-width:900px; margin-bottom:.7rem; }
</style>
""",
    unsafe_allow_html=True,
)

# 与主页面保持一致的精简导航。
with st.sidebar:
    st.markdown("### 💧 澄源")
    try:
        st.page_link("app.py", label="智能问答", icon="💬")
        st.page_link("pages/1_流程全景.py", label="流程全景", icon="🗺️")
    except KeyError:
        st.caption("页面导航将在完整应用启动后显示。")

st.title("整个知识问答流程，一张图看懂")
st.markdown(
    '<p class="intro">拖动画布查看全貌，滚轮或右下角按钮可以缩放。绿色路径代表知识进入系统，'
    "蓝色路径代表用户提问；橙色节点是系统会主动做出的判断。</p>",
    unsafe_allow_html=True,
)

# 流程图使用隔离的 HTML 画布实现拖动与缩放，避免影响 Streamlit 主页面状态。
FLOW_CANVAS = r"""
<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<style>
  /* 画布、泳道、节点、连线与控制按钮的视觉规则。 */
  *{box-sizing:border-box} body{margin:0;font-family:"Microsoft YaHei",system-ui,sans-serif;background:#f5faf9;color:#17322e;overflow:hidden}
  #viewport{height:760px;border:1px solid #d7e7e3;border-radius:18px;background-color:#f8fcfb;
    background-image:radial-gradient(#c9ddd8 1px,transparent 1px);background-size:22px 22px;overflow:hidden;position:relative;cursor:grab}
  #viewport.dragging{cursor:grabbing}.canvas{position:absolute;width:1560px;height:850px;transform-origin:0 0;left:0;top:0}
  .lane{position:absolute;left:45px;width:1470px;border-radius:18px;border:1px solid #d9e8e5;background:rgba(255,255,255,.76)}
  .lane.data{top:38px;height:280px}.lane.query{top:350px;height:390px}.lane-title{position:absolute;left:24px;top:17px;font-size:14px;font-weight:800;letter-spacing:.08em}
  .lane.data .lane-title{color:#087f73}.lane.query .lane-title{color:#286aa6}
  .node{position:absolute;width:170px;min-height:88px;padding:14px 14px;border-radius:15px;background:white;border:1px solid #bcd8d2;
    box-shadow:0 8px 22px rgba(30,77,69,.08);z-index:2}.node h3{font-size:15px;margin:0 0 7px}.node p{font-size:12px;line-height:1.5;margin:0;color:#607773}
  .data-node{border-top:4px solid #0b8c7d}.query-node{border-top:4px solid #397eb9}.judge{border-top:4px solid #d88324;background:#fffaf3}.answer{border-top:4px solid #7a5fb3}
  .arrow{position:absolute;height:2px;background:#8dbdb4;z-index:1}.arrow.blue{background:#8eb6d7}.arrow.orange{background:#d8a366}
  .arrow:after{content:"";position:absolute;right:-1px;top:-4px;border-left:8px solid currentColor;border-top:5px solid transparent;border-bottom:5px solid transparent;color:#8dbdb4}
  .arrow.blue:after{color:#8eb6d7}.arrow.orange:after{color:#d8a366}.arrow.down{width:2px;height:55px}.arrow.down:after{right:-4px;top:auto;bottom:-1px;border-left:5px solid transparent;border-right:5px solid transparent;border-top:8px solid currentColor;border-bottom:0}
  .loop{position:absolute;border:2px dashed #d8a366;border-left:0;border-radius:0 18px 18px 0;z-index:1}.loop:after{content:"";position:absolute;left:-6px;bottom:-5px;border-right:8px solid #d8a366;border-top:5px solid transparent;border-bottom:5px solid transparent}
  .tag{display:inline-block;font-size:10px;padding:2px 7px;border-radius:20px;background:#e8f6f2;color:#087f73;margin-bottom:6px}.judge .tag{background:#fff0dc;color:#a65f12}.answer .tag{background:#eee9f8;color:#664c9f}
  .legend{position:absolute;left:64px;bottom:26px;background:#fff;border:1px solid #d8e7e4;border-radius:12px;padding:10px 14px;font-size:12px;color:#58716c;z-index:4}
  .dot{display:inline-block;width:9px;height:9px;border-radius:99px;margin:0 5px 0 12px}.dot:first-child{margin-left:0}.green{background:#0b8c7d}.blue-dot{background:#397eb9}.orange-dot{background:#d88324}.purple{background:#7a5fb3}
  .controls{position:absolute;right:18px;bottom:18px;display:flex;gap:7px;z-index:6}.controls button{width:38px;height:38px;border:1px solid #c9dcd8;border-radius:10px;background:#fff;color:#244640;font-size:18px;cursor:pointer;box-shadow:0 3px 12px rgba(30,77,69,.1)}.controls button.fit{width:58px;font-size:12px;font-weight:700}
</style>
</head>
<body>
<!-- 数据入库和问题回答两条泳道共享同一可缩放画布。 -->
<div id="viewport" aria-label="可拖动缩放的知识库问答流程图">
  <div class="canvas" id="canvas">
    <section class="lane data"><div class="lane-title">A · 资料怎样进入知识库</div></section>
    <div class="node data-node" style="left:90px;top:115px"><span class="tag">资料入口</span><h3>上传或资料目录</h3><p>PDF、Office、网页、表格、文本与常见图片。</p></div>
    <div class="node data-node" style="left:315px;top:115px"><span class="tag">安全检查</span><h3>格式与大小校验</h3><p>拒绝加密、旧格式或超限文件，同名文件不被覆盖。</p></div>
    <div class="node data-node" style="left:540px;top:115px"><span class="tag">多格式解析</span><h3>提取文字与位置</h3><p>保留章节、页码、幻灯片、工作表和行号。</p></div>
    <div class="node data-node" style="left:765px;top:115px"><span class="tag">图像能力</span><h3>图片与扫描页 OCR</h3><p>识别图中文字，同时保留原图用于人工对照。</p></div>
    <div class="node data-node" style="left:990px;top:115px"><span class="tag">知识切片</span><h3>分段与上下文重叠</h3><p>把长资料切成可检索片段，避免语义被硬截断。</p></div>
    <div class="node data-node" style="left:1215px;top:115px"><span class="tag">本地资产</span><h3>向量索引</h3><p>向量与关键词共同索引，原文件始终留在本机。</p></div>
    <div class="arrow" style="left:260px;top:159px;width:55px"></div><div class="arrow" style="left:485px;top:159px;width:55px"></div>
    <div class="arrow" style="left:710px;top:159px;width:55px"></div><div class="arrow" style="left:935px;top:159px;width:55px"></div><div class="arrow" style="left:1160px;top:159px;width:55px"></div>

    <section class="lane query"><div class="lane-title">B · 一个问题怎样变成可核对的答案</div></section>
    <div class="node query-node" style="left:90px;top:440px"><span class="tag">用户输入</span><h3>自然语言问题</h3><p>也会结合最近对话，理解“它”“上一条”等追问。</p></div>
    <div class="node query-node" style="left:315px;top:440px"><span class="tag">第一轮</span><h3>混合检索</h3><p>语义向量负责“意思相近”，关键词负责“字面精确”。</p></div>
    <div class="node judge" style="left:540px;top:440px"><span class="tag">主动判断</span><h3>证据足够吗？</h3><p>检查对象、条件、结论是否都被片段覆盖。</p></div>
    <div class="node query-node" style="left:765px;top:560px"><span class="tag">第二轮</span><h3>改写后再检索</h3><p>若不足，换一个更适合检索的说法再查一次。</p></div>
    <div class="node query-node" style="left:765px;top:440px"><span class="tag">证据整理</span><h3>去重与合并</h3><p>保留更相关的片段，并重新统一引用编号。</p></div>
    <div class="node answer" style="left:990px;top:440px"><span class="tag">受控生成</span><h3>组织最终回答</h3><p>知识库结论必须带引用；资料冲突会分别说明。</p></div>
    <div class="node answer" style="left:1215px;top:410px"><span class="tag">可核验</span><h3>答案 + 引用对照</h3><p>展开片段，并在右侧同步查看原文或原图。</p></div>
    <div class="node judge" style="left:1215px;top:540px"><span class="tag">诚实边界</span><h3>知识库外补充</h3><p>明确标注“模型补充”，不伪装成知识库证据。</p></div>
    <div class="arrow blue" style="left:260px;top:484px;width:55px"></div><div class="arrow blue" style="left:485px;top:484px;width:55px"></div><div class="arrow blue" style="left:710px;top:484px;width:55px"></div><div class="arrow blue" style="left:935px;top:484px;width:55px"></div><div class="arrow blue" style="left:1160px;top:484px;width:55px"></div>
    <div class="arrow orange down" style="left:625px;top:528px"></div><div class="arrow orange" style="left:625px;top:604px;width:140px"></div>
    <div class="loop" style="left:850px;top:528px;width:75px;height:96px"></div>
    <div class="arrow orange down" style="left:1300px;top:498px;height:42px"></div>
    <div class="legend"><span class="dot green"></span>资料处理 <span class="dot blue-dot"></span>问题检索 <span class="dot orange-dot"></span>系统判断 <span class="dot purple"></span>答案输出</div>
  </div>
  <div class="controls"><button id="minus" aria-label="缩小">−</button><button id="plus" aria-label="放大">＋</button><button class="fit" id="fit">适应</button></div>
</div>
<script>
// 保存视口平移、缩放和拖动状态；所有坐标均相对画布左上角。
const viewport=document.getElementById('viewport'), canvas=document.getElementById('canvas');
let scale=.82, x=20, y=10, dragging=false, startX=0, startY=0;
// 将当前状态一次性同步到 CSS transform。
function apply(){canvas.style.transform=`translate(${x}px,${y}px) scale(${scale})`}
// 计算能完整容纳流程图的缩放比例并居中。
function fit(){const sx=(viewport.clientWidth-30)/1560, sy=(viewport.clientHeight-30)/850;scale=Math.min(sx,sy,1);x=(viewport.clientWidth-1560*scale)/2;y=(viewport.clientHeight-850*scale)/2;apply()}
// 以鼠标位置或视口中心为缩放锚点，并限制最大最小比例。
function zoom(delta,cx=viewport.clientWidth/2,cy=viewport.clientHeight/2){const old=scale;scale=Math.max(.42,Math.min(1.45,scale+delta));x=cx-(cx-x)*(scale/old);y=cy-(cy-y)*(scale/old);apply()}
// 注册滚轮缩放、指针拖动和三个控制按钮。
viewport.addEventListener('wheel',e=>{e.preventDefault();const r=viewport.getBoundingClientRect();zoom(e.deltaY<0?.08:-.08,e.clientX-r.left,e.clientY-r.top)},{passive:false});
viewport.addEventListener('pointerdown',e=>{if(e.target.tagName==='BUTTON')return;dragging=true;startX=e.clientX-x;startY=e.clientY-y;viewport.classList.add('dragging');viewport.setPointerCapture(e.pointerId)});
viewport.addEventListener('pointermove',e=>{if(!dragging)return;x=e.clientX-startX;y=e.clientY-startY;apply()});
viewport.addEventListener('pointerup',()=>{dragging=false;viewport.classList.remove('dragging')});
document.getElementById('plus').onclick=()=>zoom(.1);document.getElementById('minus').onclick=()=>zoom(-.1);document.getElementById('fit').onclick=fit;
window.addEventListener('resize',fit);fit();
</script>
</body></html>
"""

# st.iframe 隔离内部样式与脚本，并允许键盘用户通过 Tab 聚焦画布。
st.iframe(FLOW_CANVAS, height=780, width="stretch", tab_index=0)

with st.expander("这张图里最重要的三个保障", expanded=True):
    col1, col2, col3 = st.columns(3)
    col1.markdown("**不会只检索一次**\n\n第一轮证据不足时，系统会改写问题并再检索。")
    col2.markdown("**不会混淆证据来源**\n\n知识库内容带引用，模型补充会单独标记。")
    col3.markdown("**不会只给结论**\n\n每条引用都能回到片段、原文、PDF 页面或原图核对。")
