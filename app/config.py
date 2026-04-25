# app/config.py
import os

DB_URL = os.getenv("DB_URL", "postgresql://postgres:HIGHjump308@localhost:5431/ragdb")

OLLAMA_BASE_URL = "http://localhost:11434"
LLM_MODEL = "llama3.1:8b"
EMBED_MODEL = "nomic-embed-text"
EMBED_DIMS = 768