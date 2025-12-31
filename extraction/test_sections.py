from ingestion.text_extractor import extract_text_with_pages
from extraction.section_extractor import extract_sections

pages = extract_text_with_pages("data/pdfs/sample.pdf")

sections = extract_sections(pages)

print("----- SECTIONS -----")
for s in sections.sections:
    print(s.section_title, s.page_start, s.page_end)
