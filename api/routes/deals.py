from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from db.sessions import get_db
from db.models import Deal

router = APIRouter(prefix="/deals", tags=["Deals"])


@router.get("")
def list_deals(db: Session = Depends(get_db)):
    deals = db.query(Deal).all()
    return deals
