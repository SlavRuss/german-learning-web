from fastapi import APIRouter, Depends, HTTPException
from backend.routers.auth import get_current_user
from backend.services.ai.generator import generator
import random
import re

router = APIRouter(prefix="/api/blitz", tags=["blitz"])

def normalize_text(text):
    text = text.lower().strip()
    replacements = {
        'ä': 'a', 'ö': 'o', 'ü': 'u', 'ß': 'ss',
        'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u',
        'à': 'a', 'è': 'e', 'ì': 'i', 'ò': 'o', 'ù': 'u'
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    text = re.sub(r'[^a-z0-9\s]', '', text)
    return text.strip()

@router.get("/task")
async def get_blitz_task(current_user=Depends(get_current_user)):
    level = current_user["current_level"]
    
    day = random.randint(1, 5)
    
    lesson = generator.generate_lesson(level, day, task_count=1)
    
    if lesson and lesson.get('tasks') and len(lesson['tasks']) > 0:
        task = lesson['tasks'][0]
        task['id'] = 1
        return {"task": task, "level": level, "ai_generated": True}
    
    fallback_task = {
        "type": "multiple_choice",
        "question": "Как переводится 'Guten Tag'?",
        "options": ["Добрый день", "Доброе утро", "Добрый вечер", "Спокойной ночи"],
        "correct_answer": 0,
        "explanation": "Guten Tag - добрый день"
    }
    return {"task": fallback_task, "level": level, "ai_generated": False}

@router.post("/check")
async def check_blitz_answer(answer_data: dict, current_user=Depends(get_current_user)):
    task = answer_data.get("task")
    user_answer = answer_data.get("answer")
    
    if not task:
        raise HTTPException(status_code=400, detail="Нет задания")
    
    is_correct = False
    correct_answer_text = None
    
    if task["type"] in ["multiple_choice", "grammar"]:
        answer_idx = int(user_answer) if isinstance(user_answer, str) and user_answer.isdigit() else user_answer
        is_correct = answer_idx == task["correct_answer"]
        correct_answer_text = task["options"][task["correct_answer"]]
    elif task["type"] == "text_input":
        user_answer_norm = normalize_text(str(user_answer))
        correct_answer_norm = normalize_text(str(task["correct_answer"]))
        is_correct = user_answer_norm == correct_answer_norm
        correct_answer_text = task["correct_answer"]
    
    return {
        "is_correct": is_correct,
        "explanation": task.get("explanation", "Правильный ответ!"),
        "correct_answer": correct_answer_text
    }