"""知识库上传文件去重、重命名与格式校验测试。"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from rag_core.knowledge_base import save_uploaded_files


@dataclass
class FakeUpload:
    """实现上传协议的内存测试文件。"""

    name: str
    content: bytes

    @property
    def size(self) -> int:
        """返回内存内容的字节数。"""
        return len(self.content)

    def getvalue(self) -> bytes:
        """返回模拟上传的完整内容。"""
        return self.content


def test_upload_does_not_overwrite_different_same_name(tmp_path: Path) -> None:
    """同名但内容不同的文件应自动编号，不能覆盖原件。"""
    first = save_uploaded_files([FakeUpload("report.txt", b"one")], tmp_path, 10)
    second = save_uploaded_files([FakeUpload("report.txt", b"two")], tmp_path, 10)

    assert first[0].saved_path == tmp_path / "report.txt"
    assert second[0].saved_path == tmp_path / "report (2).txt"
    assert (tmp_path / "report.txt").read_bytes() == b"one"
    assert (tmp_path / "report (2).txt").read_bytes() == b"two"


def test_duplicate_upload_is_reused(tmp_path: Path) -> None:
    """名称和内容都相同的重复上传应直接复用现有文件。"""
    upload = FakeUpload("same.md", b"# same")
    save_uploaded_files([upload], tmp_path, 10)
    outcome = save_uploaded_files([upload], tmp_path, 10)[0]

    assert outcome.status == "unchanged"
    assert len(list(tmp_path.iterdir())) == 1


def test_unsupported_upload_is_rejected(tmp_path: Path) -> None:
    """旧版 Office 格式应在写盘之前被拒绝。"""
    outcome = save_uploaded_files([FakeUpload("legacy.doc", b"x")], tmp_path, 10)[0]

    assert outcome.status == "rejected"
    assert not list(tmp_path.iterdir())
