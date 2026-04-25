# ingestion/toc_builder.py

def build_toc(pages):
    toc = []
    current_chapter = None
    current_section = None

    for p in pages:
        text = p["text"]

        if "CHAPTER" in text.upper():
            current_chapter = text.strip()
        elif text.strip().startswith(("1.", "2.", "3.")):
            current_section = text.strip()

        toc.append({
            "chapter": current_chapter,
            "section": current_section,
            "page": p["page"],
            "text": text
        })

    return toc