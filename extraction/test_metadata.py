from extraction.metadata_pipeline import run_metadata_pipeline

metadata, pages, deal_id = run_metadata_pipeline("data/pdfs/sample.pdf")

print("----- DEAL INSERTED -----")
print("Deal ID:", deal_id)
print(metadata)
