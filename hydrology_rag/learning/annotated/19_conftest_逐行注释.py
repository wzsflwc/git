# 本文件是自动生成的教学副本，不参与正式程序运行。
# 正式源码：tests/conftest.py
# 每条“教学注释”解释紧随其后的原始代码；空行只用于分组，不需要解释。

# 教学注释｜原第 1 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
"""跨测试共享的临时项目配置。"""

# 教学注释｜原第 3 行：推迟解析类型注解，使类在定义过程中可以引用自身，并降低循环引用问题。
from __future__ import annotations

# 教学注释｜原第 5 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from pathlib import Path

# 教学注释｜原第 7 行：导入一个模块，后续通过模块名访问其函数、类或常量。
import pytest

# 教学注释｜原第 9 行：从指定模块导入当前文件需要的名称；只导入所需对象，明确依赖来源。
from rag_core.settings import Settings


# 教学注释｜原第 12 行：声明 pytest fixture，为多个测试提供可重复使用的临时准备数据。
@pytest.fixture
# 教学注释｜原第 13 行：定义函数 settings；缩进代码构成函数体，只有调用时才执行。
def settings(tmp_path: Path) -> Settings:
    # 教学注释｜原第 14 行：开始或结束文档字符串，用于解释模块、类或函数的目的。
    """创建完全位于 pytest 临时目录中的最小有效设置。"""
    # 教学注释｜原第 15 行：计算右侧表达式，并把结果保存到变量或字段 raw_dir。
    raw_dir = tmp_path / "data" / "raw"
    # 教学注释｜原第 16 行：计算右侧表达式，并把结果保存到变量或字段 index_dir。
    index_dir = tmp_path / "data" / "index"
    # 教学注释｜原第 17 行：计算右侧表达式，并把结果保存到变量或字段 raw_dir.mkdir(parents。
    raw_dir.mkdir(parents=True)
    # 教学注释｜原第 18 行：计算右侧表达式，并把结果保存到变量或字段 index_dir.mkdir(parents。
    index_dir.mkdir(parents=True)
    # 教学注释｜原第 19 行：结束当前函数，并把右侧结果返回给调用者。
    return Settings(
        # 教学注释｜原第 20 行：计算右侧表达式，并把结果保存到变量或字段 project_dir。
        project_dir=tmp_path,
        # 教学注释｜原第 21 行：计算右侧表达式，并把结果保存到变量或字段 raw_dir。
        raw_dir=raw_dir,
        # 教学注释｜原第 22 行：计算右侧表达式，并把结果保存到变量或字段 index_dir。
        index_dir=index_dir,
        # 教学注释｜原第 23 行：计算右侧表达式，并把结果保存到变量或字段 chunks_file。
        chunks_file=index_dir / "chunks.json",
        # 教学注释｜原第 24 行：计算右侧表达式，并把结果保存到变量或字段 embeddings_file。
        embeddings_file=index_dir / "embeddings.npy",
        # 教学注释｜原第 25 行：计算右侧表达式，并把结果保存到变量或字段 build_report_file。
        build_report_file=index_dir / "build_report.json",
        # 教学注释｜原第 26 行：计算右侧表达式，并把结果保存到变量或字段 source_dirs。
        source_dirs=(raw_dir,),
        # 教学注释｜原第 27 行：计算右侧表达式，并把结果保存到变量或字段 deepseek_api_key。
        deepseek_api_key="",
        # 教学注释｜原第 28 行：计算右侧表达式，并把结果保存到变量或字段 deepseek_base_url。
        deepseek_base_url="https://api.deepseek.com",
        # 教学注释｜原第 29 行：计算右侧表达式，并把结果保存到变量或字段 deepseek_model。
        deepseek_model="test-model",
        # 教学注释｜原第 30 行：计算右侧表达式，并把结果保存到变量或字段 embedding_model。
        embedding_model="fake-model",
        # 教学注释｜原第 31 行：计算右侧表达式，并把结果保存到变量或字段 top_k。
        top_k=2,
        # 教学注释｜原第 32 行：计算右侧表达式，并把结果保存到变量或字段 chunk_size。
        chunk_size=220,
        # 教学注释｜原第 33 行：计算右侧表达式，并把结果保存到变量或字段 chunk_overlap。
        chunk_overlap=40,
        # 教学注释｜原第 34 行：计算右侧表达式，并把结果保存到变量或字段 vector_weight。
        vector_weight=0.75,
        # 教学注释｜原第 35 行：计算右侧表达式，并把结果保存到变量或字段 max_file_mb。
        max_file_mb=10,
    # 教学注释｜原第 36 行：这是多行表达式的边界符号，用来开始、结束或分隔当前数据结构/函数调用。
    )
