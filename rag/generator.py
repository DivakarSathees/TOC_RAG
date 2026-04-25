# rag/generator.py
import requests
from app.config import OLLAMA_BASE_URL, LLM_MODEL

def generate_answer(context, question):
    prompt = f"""
Answer the question using the context.

Context:
{context}

Question:
{question}
"""

    response = requests.post(
        f"{OLLAMA_BASE_URL}/api/generate",
        json={"model": LLM_MODEL, "prompt": prompt}
    )

    return response.json()["response"]