import fitz  # PyMuPDF
from pathlib import Path


def highlight_pdf(
    input_pdf: str,
    output_pdf: str,
    highlights: list[dict],
):
    """
    highlights = [
        {
            "page_start": 1,
            "page_end": 2,
            "text": "We are a high-performing real estate syndication company..."
        }
    ]
    """

    doc = fitz.open(input_pdf)

    for h in highlights:
        text = h["text"]
        for page_num in range(h["page_start"] - 1, h["page_end"]):
            page = doc[page_num]
            text_instances = page.search_for(text[:80])  # fuzzy-safe

            for inst in text_instances:
                highlight = page.add_highlight_annot(inst)
                highlight.update()

    Path(output_pdf).parent.mkdir(parents=True, exist_ok=True)
    doc.save(output_pdf)
    doc.close()
