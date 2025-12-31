from db.sessions import SessionLocal
from db.models import DealSection
import uuid
from sqlalchemy.orm import Session
from db.models import DealSection
import uuid


def insert_sections(db: Session, deal_id, sections):
    for s in sections:
        obj = DealSection(
            id=uuid.uuid4(),
            deal_id=deal_id,
            section_title=s.section_title,
            page_start=s.page_start,
            page_end=s.page_end,
            text=s.text,
        )
        db.add(obj)

    db.commit()
