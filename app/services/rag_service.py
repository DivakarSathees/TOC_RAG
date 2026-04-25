# app/services/rag_service.py
from sqlalchemy.orm import Session
from app.models.content import Document
from app.services.embedding_service import get_embedding
from app.services.llm_service import generate

def retrieve(db: Session, query: str, chapter=None):
    query_emb = get_embedding(query)

    q = db.query(Document)

    if chapter:
        q = q.filter(Document.chapter == chapter)

    results = q.order_by(Document.embedding.cosine_distance(query_emb)).limit(5).all()

    return results


def answer(db: Session, query: str, chapter=None):
    docs = retrieve(db, query, chapter)

    context = "\n\n".join([d.content for d in docs])

    prompt = f"""
Answer using only the context.

Context:
{context}

Question:
{query}
"""

    return generate(prompt)