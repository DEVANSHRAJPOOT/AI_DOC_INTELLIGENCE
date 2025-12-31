@router.post("/query")
def query_deal(deal_id: UUID, question: str, db=Depends(get_db)):
    q_emb = embed_texts([question])[0]

    rows = search_chunks(db, q_emb)

    answer = answer_question(
        question,
        [r.chunk_text for r in rows],
    )

    return {
        "answer": answer,
        "sources": [str(r.section_id) for r in rows],
    }
