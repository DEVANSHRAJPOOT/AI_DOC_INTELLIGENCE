from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from docx import Document
from pathlib import Path
from datetime import datetime


def export_pdf(question, answer, sources, output_path):
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    c = canvas.Canvas(output_path, pagesize=A4)
    width, height = A4
    y = height - 50

    def draw_text(text):
        nonlocal y
        for line in text.split("\n"):
            if y < 50:
                c.showPage()
                y = height - 50
            c.drawString(50, y, line[:110])
            y -= 14

    c.setFont("Helvetica-Bold", 16)
    draw_text("AI Document Intelligence Report")
    y -= 20

    c.setFont("Helvetica", 11)
    draw_text(f"Generated: {datetime.utcnow().isoformat()}")

    y -= 30
    c.setFont("Helvetica-Bold", 12)
    draw_text("Question")
    y -= 10
    c.setFont("Helvetica", 11)
    draw_text(question)

    y -= 20
    c.setFont("Helvetica-Bold", 12)
    draw_text("Answer")
    y -= 10
    c.setFont("Helvetica", 11)
    draw_text(answer)

    y -= 20
    c.setFont("Helvetica-Bold", 12)
    draw_text("Sources")
    y -= 10
    c.setFont("Helvetica", 10)

    for s in sources:
        draw_text(
            f"- Pages {s['page_start']}–{s['page_end']}: {s['preview']}"
        )
        y -= 5

    c.save()


def export_docx(question, answer, sources, output_path):
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    doc = Document()
    doc.add_heading("AI Document Intelligence Report", level=1)

    doc.add_paragraph(f"Generated: {datetime.utcnow().isoformat()}")

    doc.add_heading("Question", level=2)
    doc.add_paragraph(question)

    doc.add_heading("Answer", level=2)
    doc.add_paragraph(answer)

    doc.add_heading("Sources", level=2)
    for s in sources:
        doc.add_paragraph(
            f"Pages {s['page_start']}–{s['page_end']}: {s['preview']}",
            style="List Bullet",
        )

    doc.save(output_path)
