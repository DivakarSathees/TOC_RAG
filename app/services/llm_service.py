# app/services/llm_service.py
import requests
from app.config import OLLAMA_BASE_URL, LLM_MODEL

def generate(prompt: str):
    res = requests.post(
        f"{OLLAMA_BASE_URL}/api/generate",
        json={"model": LLM_MODEL, "prompt": prompt}
    )
    return res.json()["response"]