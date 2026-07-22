# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：tests/test_knowledge_base.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""知识库上传文件去重、重命名与格式校验测试。"""

# 教学注释｜原第 3 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 5 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from dataclasses import dataclass
# 教学注释｜原第 6 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from pathlib import Path

# 教学注释｜原第 8 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from rag_core.knowledge_base import save_uploaded_files


# 教学注释｜原第 11 行：使用 dataclass 装饰器自动生成初始化等样板代码，并限制数据对象被随意修改。
@dataclass
# 教学注释｜原第 12 行：定义名为 FakeUpload 的类，把相关数据和行为组织成可实例化的对象。
class FakeUpload:
    # 教学注释｜原第 13 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """实现上传协议的内存测试文件。"""

    # 教学注释｜原第 15 行：这是 tests/test_knowledge_base.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    name: str
    # 教学注释｜原第 16 行：这是 tests/test_knowledge_base.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    content: bytes

    # 教学注释｜原第 18 行：把下一方法包装成只读属性，调用时不需要写圆括号。
    @property
    # 教学注释｜原第 19 行：定义函数 size；缩进代码构成函数体，只有调用时才执行。
    def size(self) -> int:
        # 教学注释｜原第 20 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """返回内存内容的字节数。"""
        # 教学注释｜原第 21 行：结束当前函数，并把右侧结果返回给调用者。
        return len(self.content)

    # 教学注释｜原第 23 行：定义函数 getvalue；缩进代码构成函数体，只有调用时才执行。
    def getvalue(self) -> bytes:
        # 教学注释｜原第 24 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
        """返回模拟上传的完整内容。"""
        # 教学注释｜原第 25 行：结束当前函数，并把右侧结果返回给调用者。
        return self.content


# 教学注释｜原第 28 行：定义函数 test_upload_does_not_overwrite_different_same_name；缩进代码构成函数体，只有调用时才执行。
def test_upload_does_not_overwrite_different_same_name(tmp_path: Path) -> None:
    # 教学注释｜原第 29 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """同名但内容不同的文件应自动编号，不能覆盖原件。"""
    # 教学注释｜原第 30 行：计算右侧表达式，并把结果保存到变量或字段 first。
    first = save_uploaded_files([FakeUpload("report.txt", b"one")], tmp_path, 10)
    # 教学注释｜原第 31 行：计算右侧表达式，并把结果保存到变量或字段 second。
    second = save_uploaded_files([FakeUpload("report.txt", b"two")], tmp_path, 10)

    # 教学注释｜原第 33 行：测试断言：条件必须成立，否则该测试立即失败。
    assert first[0].saved_path == tmp_path / "report.txt"
    # 教学注释｜原第 34 行：测试断言：条件必须成立，否则该测试立即失败。
    assert second[0].saved_path == tmp_path / "report (2).txt"
    # 教学注释｜原第 35 行：测试断言：条件必须成立，否则该测试立即失败。
    assert (tmp_path / "report.txt").read_bytes() == b"one"
    # 教学注释｜原第 36 行：测试断言：条件必须成立，否则该测试立即失败。
    assert (tmp_path / "report (2).txt").read_bytes() == b"two"


# 教学注释｜原第 39 行：定义函数 test_duplicate_upload_is_reused；缩进代码构成函数体，只有调用时才执行。
def test_duplicate_upload_is_reused(tmp_path: Path) -> None:
    # 教学注释｜原第 40 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """名称和内容都相同的重复上传应直接复用现有文件。"""
    # 教学注释｜原第 41 行：计算右侧表达式，并把结果保存到变量或字段 upload。
    upload = FakeUpload("same.md", b"# same")
    # 教学注释｜原第 42 行：这是 tests/test_knowledge_base.py 中当前语句的一部分；结合缩进（4 个空格）判断它所属的函数、条件或数据结构。
    save_uploaded_files([upload], tmp_path, 10)
    # 教学注释｜原第 43 行：计算右侧表达式，并把结果保存到变量或字段 outcome。
    outcome = save_uploaded_files([upload], tmp_path, 10)[0]

    # 教学注释｜原第 45 行：测试断言：条件必须成立，否则该测试立即失败。
    assert outcome.status == "unchanged"
    # 教学注释｜原第 46 行：测试断言：条件必须成立，否则该测试立即失败。
    assert len(list(tmp_path.iterdir())) == 1


# 教学注释｜原第 49 行：定义函数 test_unsupported_upload_is_rejected；缩进代码构成函数体，只有调用时才执行。
def test_unsupported_upload_is_rejected(tmp_path: Path) -> None:
    # 教学注释｜原第 50 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """旧版 Office 格式应在写盘之前被拒绝。"""
    # 教学注释｜原第 51 行：计算右侧表达式，并把结果保存到变量或字段 outcome。
    outcome = save_uploaded_files([FakeUpload("legacy.doc", b"x")], tmp_path, 10)[0]

    # 教学注释｜原第 53 行：测试断言：条件必须成立，否则该测试立即失败。
    assert outcome.status == "rejected"
    # 教学注释｜原第 54 行：测试断言：条件必须成立，否则该测试立即失败。
    assert not list(tmp_path.iterdir())
