# app/routes/ingestion.py
from fastapi import APIRouter, UploadFile
from app.services.pdf_service import extract_pages
from app.services.embedding_service import get_embedding
from app.db import SessionLocal
from app.models.content import Document

router = APIRouter()

@router.post("/upload")
async def upload_pdf(file: UploadFile):
    path = f"/tmp/{file.filename}"

    with open(path, "wb") as f:
        f.write(await file.read())

    pages = extract_pages(path)

    db = SessionLocal()

    for p in pages:
        emb = get_embedding(p["text"])

        doc = Document(
            book_id="book1",
            chapter="unknown",
            section="unknown",
            topic="unknown",
            page=p["page"],
            content=p["text"],
            embedding=emb
        )

        db.add(doc)

    db.commit()

    return {"status": "processed"}