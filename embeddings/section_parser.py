def chunk_pages(pages, chunk_size=800):
    chunks = []
    for p in pages:
        text = p["text"]
        for i in range(0, len(text), chunk_size):
            chunks.append(text[i:i+chunk_size])
    return chunks
