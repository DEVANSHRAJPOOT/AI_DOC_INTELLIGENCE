import uuid
from db.models import SectionChunk
from sqlalchemy.orm import Session

def insert_chunk(
    db: Session,
    section_id,
    chunk_text,
    embedding
):
    obj = SectionChunk(
        id=uuid.uuid4(),
        section_id=section_id,
        chunk_text=chunk_text,
        embedding=embedding
    )
    db.add(obj)

