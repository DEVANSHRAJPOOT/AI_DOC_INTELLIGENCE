from pdf2image import convert_from_path
import pytesseract


def extract_text_ocr(pdf_path: str):
    images = convert_from_path(pdf_path, dpi=300)
    full_text = ""
    pages = []

    for i, image in enumerate(images, start=1):
        text = pytesseract.image_to_string(image)
        pages.append({
            "page": i,
            "text": text
        })
        full_text += f"\n\n--- Page {i} ---\n{text}"

    return full_text, pages
