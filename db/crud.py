from sqlalchemy.orm import Session
from uuid import uuid4
from db.models import Deal


def insert_deal(
    db,
    document_path: str,
    title=None,
    sector=None,
    issue_size=None,
    currency=None,
    announcement_date=None,
    maturity_date=None,
):
    deal = Deal(
        id=uuid4(),
        document_path=document_path,
        title=title,
        sector=sector,
        issue_size=issue_size,
        currency=currency,
        announcement_date=announcement_date,
        maturity_date=maturity_date,
    )

    db.add(deal)
    db.commit()
    db.refresh(deal)

    return deal.id
