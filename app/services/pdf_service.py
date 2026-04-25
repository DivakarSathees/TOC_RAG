# app/services/pdf_service.py
import fitz

def extract_pages(file_path):
    doc = fitz.open(file_path)
    data = []

    for i, page in enumerate(doc):
        data.append({
            "page": i + 1,
            "text": page.get_text()
        })

    return data