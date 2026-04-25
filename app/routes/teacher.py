# app/routes/teacher.py
from fastapi import APIRouter
from app.services.llm_service import generate

router = APIRouter()

@router.post("/generate-paper")
def generate_paper(chapters: list[str], difficulty: str):
    prompt = f"""
Generate a question paper:
Chapters: {chapters}
Difficulty: {difficulty}

Include:
- 5 MCQs
- 3 short answers
- 2 long answers
"""

    return {"paper": generate(prompt)}