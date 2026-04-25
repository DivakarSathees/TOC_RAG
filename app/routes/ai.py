# app/routes/ai.py
from fastapi import APIRouter, Depends
from app.db import SessionLocal
from app.services.rag_service import answer

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/query")
def query_ai(q: str, chapter: str = None, db=Depends(get_db)):
    res = answer(db, q, chapter)
    return {"answer": res}
    