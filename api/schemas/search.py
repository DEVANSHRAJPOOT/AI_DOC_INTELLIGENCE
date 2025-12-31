from pydantic import BaseModel
from uuid import UUID

class SearchRequest(BaseModel):
    question: str
    deal_id: UUID
