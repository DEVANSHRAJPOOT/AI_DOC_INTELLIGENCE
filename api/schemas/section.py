from pydantic import BaseModel
from uuid import UUID


class DealSectionOut(BaseModel):
    id: UUID
    deal_id: UUID
    section_title: str
    page_start: int
    page_end: int
    text: str

    class Config:
        from_attributes = True  # SQLAlchemy → Pydantic
