import random
from typing import List, Dict, Any
from backend.services.ai.fallbacks import get_fallback_for_level

def generate_lesson_from_templates(level: str, day: int, task_count: int = None) -> Dict[str, Any]:
    if task_count is None:
        task_count = random.randint(5, 7)
    
    task_count = max(3, min(task_count, 12))
    
    lesson = get_fallback_for_level(level, day, task_count)
    
    return lesson

def generate_blitz_task_from_templates(level: str) -> Dict[str, Any]:
    lesson = get_fallback_for_level(level, 999, 1)
    
    if lesson and lesson.get("tasks"):
        task = lesson["tasks"][0]
        return {
            "type": task["type"],
            "question": task["question"],
            "options": task.get("options"),
            "correct_answer": task["correct_answer"],
            "explanation": task.get("explanation", "Правильный ответ!")
        }
    
    return {
        "type": "multiple_choice",
        "question": "Как переводится 'Guten Tag'?",
        "options": ["Добрый день", "Доброе утро", "Добрый вечер", "Спокойной ночи"],
        "correct_answer": 0,
        "explanation": "Guten Tag - добрый день"
    }

def generate_full_course(level: str, days: int = 60) -> List[Dict[str, Any]]:
    course = []
    for day in range(1, days + 1):
        lesson = generate_lesson_from_templates(level, day)
        course.append(lesson)
    return course