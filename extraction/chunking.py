import re
from typing import List

def chunk_text(text: str, max_chars: int = 1500) -> List[str]:
    paragraphs = re.split(r"\n{2,}", text)
    chunks = []
    current = ""

    for p in paragraphs:
        if len(current) + len(p) < max_chars:
            current += " " + p
        else:
            chunks.append(current.strip())
            current = p

    if current.strip():
        chunks.append(current.strip())

    return chunks
