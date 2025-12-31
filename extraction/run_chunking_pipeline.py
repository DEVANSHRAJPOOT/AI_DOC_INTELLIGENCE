from sqlalchemy.orm import Session
from db.sessions import SessionLocal
from db.models import DealSection, SectionChunk
from llm.embeddings import embed_text
import uuid


def run():
    db: Session = SessionLocal()

    sections = db.query(DealSection).all()

    print(f"Found {len(sections)} sections")

    for section in sections:
        text = section.text.strip()
        if not text:
            continue

        embedding = embed_text(text)

        chunk = SectionChunk(
            id=uuid.uuid4(),
            section_id=section.id,
            chunk_text=text,
            embedding=embedding,
        )

        db.add(chunk)

    db.commit()
    db.close()

    print("✅ Chunking & embedding complete")


if __name__ == "__main__":
    run()
