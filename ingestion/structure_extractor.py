# ingestion/structure_extractor.py
import requests
from app.config import OLLAMA_BASE_URL, LLM_MODEL

def classify_text(text):
    prompt = f"""
Classify this text into one of:
- Chapter
- Section
- Subsection
- Content

Text:
{text[:1000]}
"""

    response = requests.post(
        f"{OLLAMA_BASE_URL}/api/generate",
        json={"model": LLM_MODEL, "prompt": prompt}
    )

    return response.json()["response"]