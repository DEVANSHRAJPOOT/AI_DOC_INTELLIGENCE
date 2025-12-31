from pdf2image import convert_from_path
import pytesseract

# Explicit paths (Windows fix)
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

POPPLER_PATH = r"C:\poppler\poppler-25.12.0\Library\bin"


def extract_text_with_pages(pdf_path: str):
    images = convert_from_path(
        pdf_path,
        dpi=300,
        poppler_path=POPPLER_PATH
    )

    pages = []
    full_text = ""

    for i, img in enumerate(images, start=1):
        text = pytesseract.image_to_string(img)
        text = text.strip()

        if not text:
            continue

        pages.append({
            "page": i,
            "text": text
        })

        full_text += f"\n\n--- Page {i} ---\n{text}"

    return full_text, pages
