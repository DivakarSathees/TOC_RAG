# ingestion/chunker.py

def chunk_by_section(toc_data):
    chunks = []

    for item in toc_data:
        text = item["text"]

        # simple split (improve later with token-based)
        parts = [text[i:i+800] for i in range(0, len(text), 800)]

        for part in parts:
            chunks.append({
                "chapter": item["chapter"],
                "section": item["section"],
                "page": item["page"],
                "content": part
            })

    return chunks