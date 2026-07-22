from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from rag_core.knowledge_base import save_uploaded_files


@dataclass
class FakeUpload:
    name: str
    content: bytes

    @property
    def size(self) -> int:
        return len(self.content)

    def getvalue(self) -> bytes:
        return self.content


def test_upload_does_not_overwrite_different_same_name(tmp_path: Path) -> None:
    first = save_uploaded_files([FakeUpload("report.txt", b"one")], tmp_path, 10)
    second = save_uploaded_files([FakeUpload("report.txt", b"two")], tmp_path, 10)

    assert first[0].saved_path == tmp_path / "report.txt"
    assert second[0].saved_path == tmp_path / "report (2).txt"
    assert (tmp_path / "report.txt").read_bytes() == b"one"
    assert (tmp_path / "report (2).txt").read_bytes() == b"two"


def test_duplicate_upload_is_reused(tmp_path: Path) -> None:
    upload = FakeUpload("same.md", b"# same")
    save_uploaded_files([upload], tmp_path, 10)
    outcome = save_uploaded_files([upload], tmp_path, 10)[0]

    assert outcome.status == "unchanged"
    assert len(list(tmp_path.iterdir())) == 1


def test_unsupported_upload_is_rejected(tmp_path: Path) -> None:
    outcome = save_uploaded_files([FakeUpload("legacy.doc", b"x")], tmp_path, 10)[0]

    assert outcome.status == "rejected"
    assert not list(tmp_path.iterdir())
