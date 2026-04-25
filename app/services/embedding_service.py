# app/services/embedding_service.py
import requests
from app.config import OLLAMA_BASE_URL, EMBED_MODEL

def get_embedding(text: str):
    res = requests.post(
        f"{OLLAMA_BASE_URL}/api/embeddings",
        json={"model": EMBED_MODEL, "prompt": text}
    )
    return res.json()["embedding"]