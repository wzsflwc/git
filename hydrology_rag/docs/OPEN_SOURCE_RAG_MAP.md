# 当前实现与开源 RAG 技术地图

## 1. 哪些是我们自己写的

| 环节 | 当前实现 | 性质 |
|---|---|---|
| 系统提示词 | `rag_core/generator.py` 的 `SYSTEM_PROMPT` | 项目自定义 |
| 用户提示词 | `DeepSeekGenerator.answer()` 拼接问题和资料 | 项目自定义 |
| 文本切块 | `rag_core/chunking.py` | 项目自定义的规则切块 |
| 多格式统一结构 | `DocumentPart/LoadResult` 和 loaders 编排 | 项目自定义接口 |
| 文档底层解析 | pypdf、python-docx、python-pptx、openpyxl、BeautifulSoup | 开源库 |
| Embedding 调用封装 | `SentenceTransformerEmbedder` | 项目自定义适配层 |
| Embedding 模型 | BAAI/bge-small-zh-v1.5 | 开源预训练模型，不是自研 |
| Embedding 推理框架 | Sentence Transformers | 开源框架，不是自研 |
| 增量索引 | SHA-256 + NumPy/JSON 复用 | 项目自定义 |
| 向量检索 | NumPy 矩阵乘法 | 项目自定义轻量实现 |
| 关键词检索 | 中文二元词与简单覆盖率 | 项目自定义，不是标准 BM25 |
| 混合排序 | 75% 向量 + 25% 关键词 | 项目自定义经验权重 |
| Reranker | 暂无 | 待增加 |
| RAG 编排 | `RAGService` | 项目自定义轻量框架 |
| 最终生成 | DeepSeek API + OpenAI Python SDK | 外部模型和开源 SDK |
| 网页 | Streamlit | 开源框架 |
| 自动评测 | 当前只有程序单元测试 | 缺少 RAG 质量评测 |

## 2. 文档解析

### Docling

GitHub：https://github.com/docling-project/docling

适合复杂 PDF、表格、阅读顺序、公式和版面结构。可重点看统一的 DoclingDocument 表示和 PDF pipeline。

### Unstructured

GitHub：https://github.com/Unstructured-IO/unstructured

适合把多种非结构化文件转换成统一元素，并提供 partition、chunking 和 enrichment 思路。

### MinerU

你现在的 Markdown 已由 MinerU 产生。可继续把 MinerU 作为复杂 PDF 转 Markdown 的前置工具，再由本项目读取 Markdown。

当前建议：优先比较 MinerU 与 Docling 的 PDF 输出质量，不要同时接入三套解析器后却没有评测。

## 3. 切块

### Chonkie

GitHub：https://github.com/chonkie-inc/chonkie

专门研究和实现 RAG chunking，可观察 token、recursive、semantic、late 等不同 chunker 的接口设计。

### LangChain text splitters

GitHub：https://github.com/langchain-ai/langchain

重点看 RecursiveCharacterTextSplitter、MarkdownHeaderTextSplitter 和 SemanticChunker 的思想，不必为了一个 splitter 接管整个项目。

### LlamaIndex node parsers

GitHub：https://github.com/run-llama/llama_index

重点学习 SentenceSplitter、SemanticSplitter、HierarchicalNodeParser，以及父子节点检索。

当前建议：保留 `Chunker` 接口，先并排实现“固定/递归切块”和“标题感知切块”，用同一批问题比较 Recall@K。

## 4. Embedding 与 Reranker

### FlagEmbedding / BGE

GitHub：https://github.com/FlagOpen/FlagEmbedding

重点看 `bge-m3` 的 dense、sparse、multi-vector 能力，以及 `bge-reranker-v2-m3` 的二阶段重排。

### Sentence Transformers

GitHub：https://github.com/huggingface/sentence-transformers

当前项目已经使用它做 embedding。它也支持 CrossEncoder reranker、sparse encoder、训练和微调。

当前建议：第一项实际升级应是加入 reranker：先召回 20–50 个片段，再用 `bge-reranker-v2-m3` 排成最终 5–8 个片段。

## 5. 关键词与混合检索

### rank_bm25

GitHub：https://github.com/dorianbrown/rank_bm25

适合理解 BM25 的最小 Python 实现。中文需要先做合适分词，不能直接照搬英文空格切词。

### Qdrant

GitHub：https://github.com/qdrant/qdrant

支持 dense、sparse、multi-vector、metadata filter 及 RRF/DBSF 等融合策略，适合中型及需要条件过滤的知识库。

### Milvus

GitHub：https://github.com/milvus-io/milvus

面向更大规模和服务化部署。当前几千个片段阶段不必立即使用。

当前建议：先把自定义关键词覆盖率替换为 BM25，再评测；片段达到数十万、需要多用户过滤时再考虑 Qdrant，规模更大再研究 Milvus。

## 6. RAG 编排框架

### LlamaIndex

GitHub：https://github.com/run-llama/llama_index

更专注数据接入、索引、retriever、query engine、node postprocessor，最适合与你当前项目逐层对照。

### Haystack

GitHub：https://github.com/deepset-ai/haystack

强调显式组件与 pipeline，适合学习生产型 RAG 的组件输入输出、路由和可观测流程。

### LangChain

GitHub：https://github.com/langchain-ai/langchain

集成生态广，适合快速替换模型、向量库、retriever 和工具；抽象层较多，学习时要防止只会调用而不懂底层。

### RAGFlow

GitHub：https://github.com/infiniflow/ragflow

完整开源 RAG 产品，适合观察文档解析、数据集、检索、工作流和 UI 怎样组合；不适合直接复制进当前小项目。

当前建议：当前阶段保持自定义轻量编排；用 LlamaIndex 或 Haystack 做一个对照分支，而不是一次性重写主分支。

## 7. 提示词与提示词优化

### DSPy

GitHub：https://github.com/stanfordnlp/dspy

把提示词视为可以通过样例和指标优化的程序，而不是长期手工猜句子。

### Promptfoo

GitHub：https://github.com/promptfoo/promptfoo

适合比较不同系统提示词、模型和安全策略，并做回归测试与 red teaming。

当前建议：先建立 30–50 条水文学问题与期望引用，再比较提示词 A/B；没有测试集时，任何“提示词优化”都只是主观感觉。

## 8. RAG 质量评测

### Ragas

GitHub：https://github.com/vibrantlabsai/ragas

用于评估答案正确性、faithfulness、context precision/recall 等，并支持建立可重复实验。

必须同时保留传统检索指标：Recall@K、MRR、nDCG。Ragas 等 LLM 评审不能完全替代人工标注和检索指标。

## 9. GraphRAG

### Microsoft GraphRAG

GitHub：https://github.com/microsoft/graphrag

适合跨大量文档做实体关系、全局主题和多跳问题。它成本和复杂度明显更高，不是当前两本书知识库的第一优先级。

## 10. 推荐升级顺序

1. 建立 30–50 条真实问题、正确来源和期望答案。
2. 加 Recall@K、MRR 等检索评测。
3. 对比当前切块、递归切块、标题感知切块。
4. 把简单关键词覆盖率升级为 BM25。
5. 加 `bge-reranker-v2-m3` 二阶段重排。
6. 比较 BGE small 与 BGE-M3 的效果、速度和内存。
7. 用 Docling/MinerU 对复杂 PDF 做解析对比。
8. 资料规模明显增大后再引入 Qdrant。
9. 最后才评估是否需要 LlamaIndex/Haystack 全面接管编排。

