from ingestion.text_extractor import extract_text_with_pages
from extraction.llm_extractor import extract_metadata
from extraction.section_extractor import extract_sections
from db.crud import insert_deal
from db.section_crud import insert_sections

from db.sessions import SessionLocal
from db.section_crud import insert_sections

def run_metadata_pipeline(pdf_path: str):
    db = SessionLocal()
    try:
        full_text, pages = extract_text_with_pages(pdf_path)

        metadata = extract_metadata(full_text)
        from utils.date_parser import normalize_date
        deal_id = insert_deal(
            db=db,
            document_path=pdf_path,
            title=metadata.title,
            sector=metadata.sector,
            issue_size=metadata.issue_size,
            currency=metadata.currency,
            announcement_date=normalize_date(metadata.announcement_date),
            maturity_date=normalize_date(metadata.maturity_date),
        )



        section_data = extract_sections(pages)
        insert_sections(
            deal_id=deal_id,
            sections=section_data.sections,
            db=db
        )

        return metadata, pages, deal_id
    finally:
        db.close()
