# app/main.py
from fastapi import FastAPI
from app.routes import ai, ingestion, teacher

app = FastAPI()

app.include_router(ai.router, prefix="/ai")
app.include_router(ingestion.router, prefix="/ingest")
app.include_router(teacher.router, prefix="/teacher")

@app.get("/")
def root():
    return {"msg": "EdTech RAG API running"}