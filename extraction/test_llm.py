from ingestion.text_extractor import extract_text_with_pages
from extraction.llm_extractor import extract_metadata

pages = extract_text_with_pages("data/pdfs/sample.pdf")
full_text = " ".join(p["text"] for p in pages)

metadata = extract_metadata(full_text)
print(metadata)
