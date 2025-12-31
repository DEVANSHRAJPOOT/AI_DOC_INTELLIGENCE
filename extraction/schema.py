from pydantic import BaseModel
from typing import Optional

class DealMetadata(BaseModel):
    title: Optional[str]
    sector: Optional[str]
    issue_size: Optional[float]
    currency: Optional[str]
    announcement_date: Optional[str]
    maturity_date: Optional[str]
