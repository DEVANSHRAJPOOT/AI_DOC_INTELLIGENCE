from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID
from typing import List

from db.sessions import get_db
from db.models import Deal, DealSection
from api.schemas.section import DealSectionOut

router = APIRouter(prefix="/deals", tags=["Sections"])


@router.get("/{deal_id}/sections", response_model=List[DealSectionOut])
def get_deal_sections(deal_id: UUID, db: Session = Depends(get_db)):
    deal = db.query(Deal).filter(Deal.id == deal_id).first()
    if not deal:
        raise HTTPException(status_code=404, detail="Deal not found")

    sections = (
        db.query(DealSection)
        .filter(DealSection.deal_id == deal_id)
        .order_by(DealSection.page_start)
        .all()
    )

    return sections
