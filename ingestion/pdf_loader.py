# ingestion/pdf_loader.py
import fitz  # PyMuPDF

def load_pdf(file_path):
    doc = fitz.open(file_path)
    pages = []

    for i, page in enumerate(doc):
        text = page.get_text()
        pages.append({
            "page": i + 1,
            "text": text
        })

    return pages