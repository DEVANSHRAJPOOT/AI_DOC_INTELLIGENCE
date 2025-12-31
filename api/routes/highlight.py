from fastapi import APIRouter
from fastapi.responses import FileResponse
from utils.pdf_highlighter import highlight_pdf
from db.models import DealSection
from db.sessions import get_db
from sqlalchemy.orm import Session
from fastapi import Depends
from uuid import UUID

router = APIRouter(prefix="/highlight", tags=["Highlight"])


@router.post("/{deal_id}")
def highlight_answer(
    deal_id: UUID,
    sources: list[dict],
    db: Session = Depends(get_db),
):
    input_pdf = "data/pdfs/sample.pdf"
    output_pdf = f"data/highlighted/{deal_id}.pdf"

    highlights = []

    for s in sources:
        section = (
            db.query(DealSection)
            .filter(DealSection.id == s["section_id"])
            .first()
        )

        if not section:
            continue

        highlights.append({
            "page_start": section.page_start,
            "page_end": section.page_end,
            "text": s["preview"]
        })

    highlight_pdf(input_pdf, output_pdf, highlights)

    return FileResponse(
        output_pdf,
        media_type="application/pdf",
        filename="highlighted.pdf"
    )
