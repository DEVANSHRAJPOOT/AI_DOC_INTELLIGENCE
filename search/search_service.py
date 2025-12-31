from db.sessions import SessionLocal
from db.models import SectionChunk, DealSection
from embeddings.embedder import embed_text
from openai import OpenAI

client = OpenAI()

SYSTEM_PROMPT = """
You are an expert document analyst.

Answer the question ONLY using the provided document context.
Be clear and confident.
If the answer is not present, say:
"The document does not contain this information."
"""


def cosine_similarity(a, b):
    return sum(x*y for x, y in zip(a, b))


def search_documents(query: str, top_k: int = 5):
    db = SessionLocal()

    # 1️⃣ Embed query
    query_embedding = embed_text(query)

    # 2️⃣ Load all chunks
    chunks = db.query(SectionChunk).all()

    # 3️⃣ Score chunks
    scored = []
    for c in chunks:
        if c.embedding:
            score = cosine_similarity(query_embedding, c.embedding)
            scored.append((score, c))

    scored.sort(key=lambda x: x[0], reverse=True)
    top_chunks = scored[:top_k]

    # 4️⃣ Build context
    context_blocks = []
    sources = []

    for _, chunk in top_chunks:
        section = db.query(DealSection).filter(
            DealSection.id == chunk.section_id
        ).first()

        if section:
            context_blocks.append(
                f"[{section.section_title}]\n{chunk.chunk_text}"
            )
            sources.append({
                "section": section.section_title,
                "page_start": section.page_start
            })

    # Deduplicate sources
    sources = list({s["section"]: s for s in sources}.values())

    # 5️⃣ Call LLM
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"""
Context:
{chr(10).join(context_blocks)}

Question:
{query}
"""
            }
        ],
        temperature=0
    )

    return {
        "answer": response.choices[0].message.content,
        "sources": sources
    }
