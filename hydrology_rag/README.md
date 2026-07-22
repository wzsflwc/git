# 水务多格式知识库 RAG

这是一个采用分层结构的 Python RAG 工程：读取 Markdown、PDF、Word、PPT、Excel、CSV、HTML 和图片，在本地建立增量向量索引，再调用 DeepSeek 生成可追溯的回答。

## 一键使用

双击工作区根目录的 `启动知识库问答.bat`。启动器会检查依赖、增量更新索引并打开网页。网页提供：

- 连续对话与最多两轮的检索充分性判断；
- 可调宽度的右侧知识库、引用片段与原文对照；
- 多文件上传、自动防覆盖和增量建库；
- 图片 OCR、扫描 PDF OCR 与原图/原页预览；
- 面向非技术用户的可拖动缩放流程全景页；
- 知识库不足时明确区分“知识库证据”和“模型补充”。

## 学习入口

1. [目录与逐文件讲解](docs/PROJECT_WALKTHROUGH.md)
2. [当前实现与开源 RAG 技术地图](docs/OPEN_SOURCE_RAG_MAP.md)
3. [逐行注释代码与推荐阅读顺序](learning/README.md)
4. [项目中用到的 Python 基础](docs/PYTHON_REVIEW.md)
5. [运行教程](TUTORIAL.md)
6. [从模仿到盲写训练计划](docs/BLIND_BUILD_PLAN.md)
7. [工程化整改记录](docs/ENGINEERING_AUDIT.md)

## 安装

```powershell
cd 'D:\知识库RAG\hydrology_rag'
py -3.13 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

复制 `.env.example` 为 `.env`，只在本机 `.env` 填写新的 DeepSeek Key。

## 统一命令入口

```powershell
python main.py build
python main.py inspect --show 5
python main.py search
python main.py chat
python -m streamlit run app.py
```

## 工程质量检查

```powershell
python -m pytest
python -m ruff check .
python -m ruff format --check .
```

## 支持格式

| 格式 | 定位信息 |
|---|---|
| Markdown | 标题章节 |
| TXT | 全文 |
| PDF（文本或扫描版） | 页码；无文字层页面可 OCR |
| Word `.docx` | 标题章节 |
| PowerPoint `.pptx` | 幻灯片编号和标题 |
| Excel `.xlsx/.xlsm` | 工作表和行号 |
| CSV/TSV | 行号 |
| HTML | 网页正文 |
| PNG/JPG/WebP/BMP/TIFF | 图片 OCR，并保留原图 |

纯图形示意图如果几乎没有文字，建议同时上传一份文字说明；`.doc/.ppt/.xls` 需要先另存为新版格式。
