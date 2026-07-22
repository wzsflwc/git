# 目录、分层和逐文件讲解

## 1. 为什么不能把所有代码都写在一个文件

一个文件当然也能实现 RAG，但会很快遇到三个问题：

1. 修改 PDF 读取逻辑时，可能误伤 API 调用代码。
2. 想测试切块算法，却被迫安装和启动大模型。
3. 网页、命令行和未来的接口服务无法复用同一套核心逻辑。

拆文件的依据不是“代码超过多少行”，而是下面四个问题：

- **变化原因是否相同**：DeepSeek 接口变化与 PDF 解析变化不是同一原因。
- **依赖是否相同**：切块只需要字符串；PDF 读取需要 `pypdf`；网页需要 Streamlit。
- **能否独立测试**：纯切块函数应该不联网也能测试。
- **能否一句话说清职责**：如果一个文件需要用“并且、同时、还负责”描述，往往该拆分。

反过来，也不能为了“看起来专业”把每个函数都放一个文件。一起变化、依赖相同、概念相同的函数应该留在同一个模块。

## 2. 完整目录地图

```text
hydrology_rag/
├─ app.py                    Streamlit 网页入口
├─ main.py                   命令行入口
├─ pyproject.toml            项目、依赖、测试和格式化配置
├─ requirements.txt          兼容传统安装习惯，实际转向 pyproject
├─ .env.example              环境变量示例，不保存真实密钥
├─ .gitignore                禁止提交密钥、缓存和原始资料
├─ README.md                 项目首页和快速命令
├─ TUTORIAL.md               运行教程
│
├─ rag_core/                 可以被网页、命令行和测试共同复用的核心包
│  ├─ __init__.py            声明 Python 包和版本
│  ├─ errors.py              项目异常体系
│  ├─ settings.py            配置读取、类型转换和校验
│  ├─ models.py              模块间传递的数据结构
│  ├─ chunking.py            纯文本切块算法
│  ├─ loaders.py             多格式文档解析
│  ├─ embedding.py           向量模型接口和默认实现
│  ├─ storage.py             索引读取与原子写入
│  ├─ indexer.py             增量建库用例
│  ├─ retriever.py           混合检索与排序
│  ├─ generator.py           DeepSeek 生成与提示词
│  ├─ service.py             编排“检索 → 生成”
│  └─ cli.py                 命令解析与终端输出
│
├─ tests/                    自动化测试
│  ├─ conftest.py            测试公共配置
│  ├─ test_chunking.py       切块测试
│  ├─ test_loaders.py        解析器测试
│  ├─ test_indexer.py        增量索引测试
│  └─ test_retriever.py      检索排序测试
│
└─ data/
   ├─ raw/                   原始资料
   └─ index/                 可重新生成的索引
```

## 3. 模块怎样交互

```text
用户
 ├─网页→ app.py ───────────────┐
 └─终端→ main.py → cli.py ─────┤
                               ↓
                         service.py
                         ↙        ↘
                retriever.py    generator.py
                    ↓               ↓
              embedding.py      DeepSeek API
                    ↓
                storage.py
                    ↓
              data/index

建库命令：cli.py → indexer.py → loaders.py + chunking.py + embedding.py
                                      ↓
                                  storage.py
```

依赖方向必须尽量向下：`loaders.py` 不应该导入 `app.py`，否则文档解析会被网页框架绑住。

## 4. 根目录文件

### `main.py`：命令行总开关

核心只有：

```python
from rag_core.cli import main

if __name__ == "__main__":
    main()
```

复习点：

- `import` 从另一个模块取得对象。
- `__name__` 是 Python 自动提供的变量。
- 直接运行本文件时，`__name__ == "__main__"`；被导入时不成立。
- 入口文件要“薄”，业务逻辑放进可测试的包中。

### `app.py`：网页表现层

职责只有三类：页面布局、会话状态、调用 `RAGService`。

它不实现检索公式，也不解析 PDF。`@st.cache_resource` 是装饰器，用于缓存昂贵的向量模型。`index_stamp()` 返回索引文件修改时间；索引改变后缓存键也改变，从而加载新索引。

### `pyproject.toml`：项目身份证

它不是 Python 文件，而是 TOML 配置：

- `[project]`：名称、版本、Python 版本和运行依赖。
- `[project.optional-dependencies]`：开发依赖 pytest、Ruff。
- `[project.scripts]`：安装后可使用 `hydrology-rag` 命令。
- `[tool.pytest.ini_options]`：测试配置。
- `[tool.ruff]`：代码规范配置。

依赖只在这里正式维护，避免 `requirements.txt` 和项目配置写出两套不同版本。

### `.env.example` 与 `.gitignore`

`.env.example` 只展示变量名，真实 `.env` 不提交。`.gitignore` 还排除了 `.venv`、Python 缓存、测试缓存、索引和原始资料。

## 5. `rag_core` 核心包逐文件讲解

### `__init__.py`：告诉 Python 这是一个包

目录中存在 `__init__.py` 后，可以使用：

```python
from rag_core.settings import load_settings
```

当前还定义 `__version__`，便于程序或部署系统读取版本。

### `errors.py`：统一异常语言

所有项目异常继承 `RAGError`：

```python
class ConfigurationError(RAGError):
    pass
```

这用到“继承”。底层可以抛出更精确的异常，最外层只捕获 `RAGError`，既不会漏掉可预期错误，也不会无差别吞掉所有程序缺陷。

### `settings.py`：把字符串配置变成可靠对象

环境变量天生都是字符串。这里负责：

1. 读取 `.env`。
2. 把 `"6"` 转成整数 `6`。
3. 把多个目录转成 `tuple[Path, ...]`。
4. 校验重叠长度、权重和文件大小是否合法。
5. 只有真正调用 DeepSeek 时才检查 Key。

`@dataclass(frozen=True, slots=True)` 的意义：

- 自动生成 `__init__`。
- `frozen=True` 防止运行途中意外修改配置。
- `slots=True` 限制字段，拼错属性名会立刻报错。

`load_settings()` 是工厂函数，负责构造 `Settings`。

### `models.py`：模块之间的合同

主要数据模型：

- `DocumentPart`：解析器输出，包含位置和文本。
- `LoadResult`：多个文档部分加警告。
- `Chunk`：最终入库片段。
- `SearchResult`：检索分数和对应片段。
- `BuildSummary`：建库结果摘要。

为什么不用随意的字典？

```python
chunk["srouce"]       # 拼错，运行到这里才报错
chunk.source           # IDE 和类型检查器能提前发现拼错
```

`to_dict()` 与 `from_dict()` 是对象和 JSON 字典之间的边界。

### `chunking.py`：最纯净的算法层

输入是字符串、块长、重叠；输出是字符串列表。它不读文件、不加载模型、不调用网络。

核心 Python 基础：

- `while` 控制滑动窗口。
- `min()` 防止结尾越界。
- `str.rfind()` 尽量在标点处断开。
- `list.append()` 收集片段。
- 参数检查使用 `raise ValueError`。

纯函数最容易盲写，也最适合从这里开始复刻。

### `loaders.py`：格式适配器

每个 `_load_xxx()` 只处理一种格式，最终都返回 `LoadResult`。最底部的 `LOADERS` 是“注册表”：

```python
LOADERS = {
    ".pdf": _load_pdf,
    ".docx": _load_docx,
}
```

`load_document()` 不需要一长串 `if/elif`，只按扩展名从字典取函数。

以下划线开头的函数表示模块内部实现，不承诺给外部直接使用。第三方库放在对应函数内部导入，读取 Markdown 时无需先加载 PDF、PPT 库。

### `embedding.py`：可替换依赖

`Embedder(Protocol)` 规定：只要对象有 `encode(texts)` 并返回 NumPy 数组，它就是合格的向量器。

真实运行使用 `SentenceTransformerEmbedder`；测试使用三维的 `FakeEmbedder`。这叫“面向接口编程”和“依赖注入”。

### `storage.py`：文件持久化边界

只负责保存和读取 JSON、NumPy 数组。写入时先写 `.tmp`，成功后用 `os.replace()` 替换正式文件，降低程序中断导致半个 JSON 的概率。

`try_load_index()` 把“索引可能尚不存在”表达成返回 `None`；`load_index()` 则要求索引必须存在，否则抛异常。两个函数语义不同，所以同时保留。

### `indexer.py`：增量建库用例

它编排以下步骤：

1. `discover_files()` 扫描支持格式。
2. `file_sha256()` 计算内容指纹。
3. `_reusable_sources()` 找出可以复用的旧向量。
4. `make_chunks()` 调用解析器和切块器。
5. 只对变化片段调用 Embedder。
6. 调用 `storage.py` 保存结果和报告。

它较长是合理的，因为“增量建库”本身是一个完整用例；格式细节、切块算法、写文件已经分离出去。

### `retriever.py`：查找最相关片段

检索步骤：

1. 问题向量化。
2. 矩阵乘法计算余弦相似度。
3. `keyword_tokens()` 生成英文词和中文二元词。
4. `minmax()` 把不同分数缩放到 0–1。
5. 按权重合并。
6. 限制同一位置最多连续取两个片段，增加来源多样性。

`np.argpartition()` 只找最高的一小批候选，比对全部数据完整排序更节省计算。

### `generator.py`：唯一接触 DeepSeek 的核心模块

`build_context()` 把 `SearchResult` 变成 `[资料1]` 格式。`DeepSeekGenerator.answer()` 负责鉴权、请求参数和错误转换。

如果未来改用其他大模型，主要修改或新增这一层，不应改 PDF 解析和向量检索。

### `service.py`：门面与编排

网页不需要分别认识 Retriever 和 Generator，只调用：

```python
answer, sources = service.answer(question)
```

`RAGService` 先检索，再生成。它的代码很短，但价值是给不同界面提供稳定入口，这种模式常叫 Facade（门面）。

### `cli.py`：命令行表现层

`argparse` 把命令拆成 `build / inspect / search / chat`。每个命令函数只做输入输出和调用用例，不复制核心算法。

日志在入口统一配置；底层模块只用 `logger.info()`，不决定日志应该显示在哪儿。

## 6. 测试文件为什么也要拆

测试按被测职责拆分：切块坏了先看 `test_chunking.py`，增量缓存坏了看 `test_indexer.py`。

`conftest.py` 的 `settings` 使用 pytest fixture：每个测试都获得临时目录，不会碰真实资料和真实索引。

`FakeEmbedder` 是测试替身。测试的目标是验证我们的编排逻辑，而不是反复验证第三方向量模型。

## 7. 一次问答的精确调用链

```text
app.py
  → RAGService.answer()
    → HybridRetriever.search()
      → Embedder.encode(question)
      → storage.load_index()
      → 计算综合分并返回 list[SearchResult]
    → DeepSeekGenerator.answer(question, results)
      → build_context(results)
      → DeepSeek API
  ← answer + results
← 页面显示答案和引用
```

## 8. 一次建库的精确调用链

```text
main.py
  → cli.main()
    → command_build()
      → indexer.build_index(settings)
        → discover_files()
        → load_document()
        → split_long_text()
        → Embedder.encode(changed_texts)
        → storage.save_index()
        → storage.save_report()
```

## 9. 推荐阅读顺序

不要按文件大小读。按依赖从底向上：

1. `main.py`
2. `models.py`
3. `chunking.py`
4. `settings.py`
5. `loaders.py` 中的 Markdown/TXT 部分
6. `storage.py`
7. `embedding.py`
8. `indexer.py`
9. `retriever.py`
10. `generator.py`
11. `service.py`
12. `cli.py`
13. `app.py`
14. `tests/`

每读一个函数都回答四个问题：输入是什么、输出是什么、可能失败在哪里、谁调用它。

