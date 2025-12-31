from fastapi import APIRouter
from fastapi.responses import FileResponse
from uuid import UUID

from utils.report_exporter import export_pdf, export_docx

router = APIRouter(prefix="/export", tags=["Export"])


@router.post("/{format}")
def export_report(
    format: str,
    question: str,
    answer: str,
    sources: list[dict],
):
    if format not in ["pdf", "docx"]:
        return {"error": "Format must be pdf or docx"}

    output_path = f"data/reports/report.{format}"

    if format == "pdf":
        export_pdf(question, answer, sources, output_path)
        media = "application/pdf"
    else:
        export_docx(question, answer, sources, output_path)
        media = (
            "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )

    return FileResponse(
        output_path,
        media_type=media,
        filename=f"report.{format}"
    )
