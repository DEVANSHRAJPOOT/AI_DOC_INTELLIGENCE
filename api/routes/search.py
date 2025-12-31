from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from uuid import UUID
import numpy as np

from db.sessions import get_db
from db.models import SectionChunk, DealSection
from llm.embeddings import embed_query
from llm.rag_answer import answer_from_chunks

router = APIRouter(prefix="/search", tags=["Search"])


def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


@router.post("/")
def semantic_query(
    question: str,
    deal_id: UUID | None = None,
    db: Session = Depends(get_db),
):
    # 1️⃣ Embed query
    query_embedding = embed_query(question)

    # 2️⃣ Load chunks + sections
    q = (
        db.query(SectionChunk, DealSection)
        .join(DealSection, SectionChunk.section_id == DealSection.id)
        .filter(SectionChunk.embedding.isnot(None))
    )

    if deal_id:
        q = q.filter(SectionChunk.deal_id == deal_id)

    rows = q.all()

    if not rows:
        return {"answer": "No relevant information found.", "sources": []}

    # 3️⃣ Rank chunks by cosine similarity (Python-side = safe)
    ranked = sorted(
        rows,
        key=lambda r: cosine_similarity(query_embedding, r[0].embedding),
        reverse=True
    )[:5]

    # 4️⃣ Generate RAG answer
    answer = answer_from_chunks(
        question,
        [chunk for chunk, _ in ranked]
    )

    # 5️⃣ Build deduplicated citations with page numbers
    seen_sections = set()
    sources = []

    for chunk, section in ranked:
        if section.id in seen_sections:
            continue

        seen_sections.add(section.id)

        sources.append({
            "section_id": section.id,
            "page_start": section.page_start,
            "page_end": section.page_end,
            "preview": chunk.chunk_text.replace("\n", " ")[:200]
        })

    return {
        "answer": answer,
        "sources": sources
    }
