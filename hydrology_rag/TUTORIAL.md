# 运行教程：先跑通，再读代码

本教程只负责“怎样运行”。代码为什么这样拆、每个文件如何配合，请阅读 `docs/PROJECT_WALKTHROUGH.md`。

## 1. 进入项目

```powershell
cd 'D:\知识库RAG\hydrology_rag'
```

## 2. 创建虚拟环境

```powershell
py -3.13 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

`-e` 表示可编辑安装：你修改 `rag_core` 代码后，无需重新安装项目。

`[dev]` 表示同时安装 pytest 和 Ruff，分别用于测试和代码规范检查。

## 3. 配置 API Key

```powershell
Copy-Item -LiteralPath '.env.example' -Destination '.env'
notepad .env
```

只在 `.env` 中填写新 Key。`.env` 已被 Git 忽略。

## 4. 放入资料

最简单的目录：

```text
D:\知识库RAG\hydrology_rag\data\raw
```

项目默认也扫描 `D:\水务数据`。更多目录可写入 `.env` 的 `SOURCE_DIRS`，用英文分号分隔。

## 5. 建立索引

```powershell
python main.py build
```

第一次会下载本地向量模型。建库不调用 DeepSeek。

## 6. 检查索引

```powershell
python main.py inspect --show 5
```

检查文件数量、格式分布、文字是否乱码、位置标签是否正确。

## 7. 免费测试检索

```powershell
python main.py search
```

这里只检索本地索引，不调用 DeepSeek。输入 `exit` 退出。

## 8. 正式问答

推荐直接双击：

```text
D:\知识库RAG\启动知识库问答.bat
```

它会自动增量建库并打开网页。网页右侧可以上传文件、浏览知识库、打开引用片段和原文；侧栏可进入流程全景页。

命令行：

```powershell
python main.py chat
```

网页：

```powershell
python -m streamlit run app.py
```

## 9. 新增或修改资料

可以直接在网页右侧上传。也可以把文件放入资料目录后再次运行：

```powershell
python main.py build
```

未改变的文件复用旧向量，只有变化的文件重新计算。网页若已打开，刷新页面即可根据索引时间戳重新加载。

## 10. 每次修改代码后的固定检查

```powershell
python -m pytest
python -m ruff check .
python -m ruff format --check .
```

三条命令分别回答：功能是否仍然正确、代码是否存在常见问题、格式是否统一。
