from ingestion.text_extractor import extract_text_with_pages

pages = extract_text_with_pages("data/pdfs/sample.pdf")

print(f"Total pages: {len(pages)}")
print(pages[0]["text"][:800])
