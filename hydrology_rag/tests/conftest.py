"""跨测试共享的临时项目配置。"""

from __future__ import annotations

from pathlib import Path

import pytest

from rag_core.settings import Settings


@pytest.fixture
def settings(tmp_path: Path) -> Settings:
    """创建完全位于 pytest 临时目录中的最小有效设置。"""
    raw_dir = tmp_path / "data" / "raw"
    index_dir = tmp_path / "data" / "index"
    raw_dir.mkdir(parents=True)
    index_dir.mkdir(parents=True)
    return Settings(
        project_dir=tmp_path,
        raw_dir=raw_dir,
        index_dir=index_dir,
        chunks_file=index_dir / "chunks.json",
        embeddings_file=index_dir / "embeddings.npy",
        build_report_file=index_dir / "build_report.json",
        source_dirs=(raw_dir,),
        deepseek_api_key="",
        deepseek_base_url="https://api.deepseek.com",
        deepseek_model="test-model",
        embedding_model="fake-model",
        top_k=2,
        chunk_size=220,
        chunk_overlap=40,
        vector_weight=0.75,
        max_file_mb=10,
    )
