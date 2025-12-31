from extraction.metadata_pipeline import run_metadata_pipeline

deal_id = run_metadata_pipeline("data/pdfs/sample.pdf")

print("PIPELINE COMPLETE")
print("Deal ID:", deal_id)
