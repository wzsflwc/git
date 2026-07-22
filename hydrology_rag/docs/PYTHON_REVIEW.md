# 用本项目复习 Python 基础

## 1. 变量与基本类型

```python
top_k = 6              # int
weight = 0.75          # float
model = "fake-model"  # str
enabled = True         # bool
```

环境变量最初都是 `str`，所以 `settings.py` 使用 `int()`、`float()` 转换。

## 2. 四种常用容器

```python
parts = []                         # list：有顺序、可修改
extensions = {".pdf", ".docx"}   # set：去重、快速判断成员
scores = {"vector": 0.8}          # dict：键值映射
source_dirs = (Path("A"), Path("B"))  # tuple：有顺序、通常不修改
```

项目中 `SUPPORTED_EXTENSIONS` 用 `frozenset`，表示定义后不允许修改。

## 3. 条件、循环和提前返回

```python
if not question:
    return []

for path in files:
    if path.name.startswith("~$"):
        continue
```

提前返回可以减少多层缩进。`continue` 跳过当前循环，继续下一个元素。

## 4. 函数

```python
def split_long_text(text: str, chunk_size: int, overlap: int) -> list[str]:
    ...
```

- `text` 等是参数。
- `str`、`int` 是类型提示。
- `-> list[str]` 表示返回字符串列表。
- 类型提示不替代运行时校验，所以函数仍检查非法 overlap。

## 5. 位置参数、默认参数和关键字参数

```python
retriever.search(question, top_k=6)
```

`question` 是位置参数，`top_k=6` 是关键字参数。关键字参数更易读，也不依赖记忆参数顺序。

## 6. 导入与模块

```python
from .models import Chunk
```

开头的点表示从当前包内导入。包内部使用相对导入，避免与外部同名模块冲突。

## 7. 类与对象

```python
class DeepSeekGenerator:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
```

类是模板，对象是实例。`self` 指当前对象。构造后，每个 Generator 都保存自己的配置。

## 8. dataclass

普通类若只保存数据，需要手写很多样板代码。dataclass 自动生成：

```python
@dataclass(frozen=True, slots=True)
class DocumentPart:
    locator: str
    text: str
```

实例化：

```python
part = DocumentPart(locator="第 1 页", text="正文")
print(part.locator)
```

## 9. 异常处理

```python
try:
    reader = PdfReader(path)
except Exception as error:
    raise DocumentLoadError("PDF 无法打开") from error
```

底层异常可能很技术化。`raise ... from error` 保留原始原因，同时向上层提供业务上可理解的错误。

不要到处写 `except Exception: pass`，那会把真正的程序错误悄悄吃掉。

## 10. 上下文管理器

```python
with path.open("rb") as file:
    data = file.read()
```

离开 `with` 后文件自动关闭，即使中间发生异常也不会长期占用文件。

## 11. 推导式

```python
texts = [chunk.text for chunk in chunks]
```

等价于建立空列表再循环 append。简单映射适合推导式；逻辑复杂时使用普通循环更清楚。

## 12. 生成器和 `yield`

`_iter_docx_blocks()` 使用 `yield` 每次交出一个段落或表格，不必先把全部内容装进列表。

```python
def numbers():
    yield 1
    yield 2
```

调用 `numbers()` 得到可迭代对象，可放进 `for`。

## 13. 装饰器

```python
@st.cache_resource
def load_service(...):
    ...
```

装饰器接收函数并返回增强后的函数。这里增加缓存能力。`@dataclass` 也是装饰器。

## 14. Protocol 与鸭子类型

`Embedder` 只要求对象有 `encode()`：

```python
class Embedder(Protocol):
    def encode(self, texts: Sequence[str]) -> np.ndarray: ...
```

真实模型和 FakeEmbedder 无需继承同一个父类，只要接口形状相同就能替换。这是 Python 的鸭子类型与静态类型提示结合。

## 15. `None` 与联合类型

```python
def search(top_k: int | None = None):
    ...
```

表示 `top_k` 可以是整数，也可以是 `None`。`None` 常表示“未提供，使用配置默认值”。

## 16. 路径不要手工拼字符串

```python
index_file = project_dir / "data" / "index" / "chunks.json"
```

`pathlib.Path` 自动处理路径分隔符，比 `"data/" + name` 安全、可读。

## 17. JSON 与对象边界

JSON 只能保存字符串、数字、布尔、列表、字典和 null，不能直接保存 `Chunk` 对象。因此：

```python
dictionary = chunk.to_dict()
chunk_again = Chunk.from_dict(dictionary)
```

## 18. NumPy 在项目中的角色

向量是二维数组：行对应文本片段，列对应向量维度。矩阵乘法：

```python
scores = embeddings @ query_vector
```

一次计算所有片段与问题的相似度，比 Python `for` 循环逐个计算快得多。

## 19. 测试基础

```python
def test_empty_text_returns_empty_list() -> None:
    assert split_long_text("   ", 200, 20) == []
```

测试是普通 Python 函数。pytest 发现名称以 `test_` 开头的函数并执行；`assert` 不成立时测试失败。

## 20. 学习时的手写顺序

每个新功能都按以下顺序写：

1. 用一句话写清输入和输出。
2. 写最简单正常示例。
3. 写空值和错误输入。
4. 写函数和类型提示。
5. 写测试。
6. 再接文件、模型或网络。

