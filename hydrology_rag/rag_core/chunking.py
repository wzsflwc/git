"""纯文本切块算法。

这是纯函数模块：没有网络、文件和模型依赖，最容易单元测试。
"""

from __future__ import annotations

BREAK_MARKS = ("\n\n", "。", "！", "？", "；", "\n", ". ", "; ")


def split_long_text(text: str, chunk_size: int, overlap: int) -> list[str]:
    if chunk_size < 1:
        raise ValueError("chunk_size 必须大于 0。")
    if not 0 <= overlap < chunk_size:
        raise ValueError("overlap 必须大于等于 0 且小于 chunk_size。")

    text = text.strip()
    if not text:
        return []

    chunks: list[str] = []
    start = 0
    while start < len(text):
        proposed_end = min(start + chunk_size, len(text))
        end = proposed_end

        if proposed_end < len(text):
            window = text[start:proposed_end]
            candidates = []
            for mark in BREAK_MARKS:
                position = window.rfind(mark)
                if position >= 0:
                    candidates.append(position + len(mark))
            if candidates and max(candidates) >= int(chunk_size * 0.6):
                end = start + max(candidates)

        piece = text[start:end].strip()
        if piece:
            chunks.append(piece)
        if end >= len(text):
            break
        start = max(end - overlap, start + 1)
    return chunks
