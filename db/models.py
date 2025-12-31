from sqlalchemy import Column, String, Integer, ForeignKey, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import declarative_base
import uuid

Base = declarative_base()

class Deal(Base):
    __tablename__ = "deals"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    source_url = Column(Text)
    title = Column(Text)
    sector = Column(Text)
    issue_size = Column(Integer)
    currency = Column(String(10))
    announcement_date = Column(String)
    maturity_date = Column(String)
    document_path = Column(Text)

class DealSection(Base):
    __tablename__ = "deal_sections"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    deal_id = Column(UUID(as_uuid=True), ForeignKey("deals.id", ondelete="CASCADE"), nullable=False)

    section_title = Column(Text, nullable=False)
    page_start = Column(Integer, nullable=False)
    page_end = Column(Integer, nullable=False)
    text = Column(Text, nullable=False)


from sqlalchemy import Column, Text, ForeignKey, Float
from sqlalchemy.dialects.postgresql import UUID, ARRAY
from sqlalchemy.orm import relationship
import uuid

class SectionChunk(Base):
    __tablename__ = "section_chunks"

    id = Column(UUID(as_uuid=True), primary_key=True)
    section_id = Column(UUID, ForeignKey("deal_sections.id"))
    deal_id = Column(UUID, index=True)   # 🔴 REQUIRED
    chunk_text = Column(Text, nullable=False)
    embedding = Column(ARRAY(Float))



