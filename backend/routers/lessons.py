from fastapi import APIRouter, Depends, HTTPException
import json
import os
import re
import random
import asyncio
from difflib import SequenceMatcher
from backend.database import get_user_progress, update_user_progress, update_user
from backend.routers.auth import get_current_user
from backend.services.ai.generator import generator
from backend.services.ai.image_tasks import add_image_tasks_to_lesson
from backend.services.ai.fallbacks import get_fallback_for_level

router = APIRouter(prefix="/api/lessons", tags=["lessons"])

LESSONS_BASE_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "levels")

USE_ONLY_FALLBACK = True

def get_lesson_filename(day, level, user_id):
    return f"day_{day}_{level}_ID_{user_id}.json"

def get_lesson_path(level, day, user_id):
    level_dir = os.path.join(LESSONS_BASE_PATH, level)
    os.makedirs(level_dir, exist_ok=True)
    filename = get_lesson_filename(day, level, user_id)
    return os.path.join(level_dir, filename)

def normalize_text(text):
    text = text.lower().strip()
    replacements = {'ä': 'a', 'ö': 'o', 'ü': 'u', 'ß': 'ss', 'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u'}
    for old, new in replacements.items():
        text = text.replace(old, new)
    text = re.sub(r'[^a-z0-9\s]', '', text)
    return text.strip()

def load_lesson_from_file(level, day, user_id):
    file_path = get_lesson_path(level, day, user_id)
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return None

def save_lesson_to_file(level, day, user_id, lesson):
    file_path = get_lesson_path(level, day, user_id)
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(lesson, f, ensure_ascii=False, indent=2)

def get_or_generate_lesson(user_id, level, day):
    lesson = load_lesson_from_file(level, day, user_id)
    if lesson is None:
        if USE_ONLY_FALLBACK:
            lesson = get_fallback_for_level(level, day)
        else:
            lesson = generator.generate_lesson(level, day)
            lesson = add_image_tasks_to_lesson(lesson, level)
        save_lesson_to_file(level, day, user_id, lesson)
    return lesson

def is_similar_answer(user_answer, correct_answer, threshold=0.85):
    if len(user_answer) < 2 or len(correct_answer) < 2:
        return False
    similarity = SequenceMatcher(None, user_answer, correct_answer).ratio()
    return similarity > threshold

def normalize_correct_answer(correct_ans):
    if isinstance(correct_ans, list):
        if len(correct_ans) > 0:
            if isinstance(correct_ans[0], int):
                return correct_ans[0]
            elif isinstance(correct_ans[0], str) and correct_ans[0].isdigit():
                return int(correct_ans[0])
        return 0
    elif isinstance(correct_ans, str):
        if correct_ans.isdigit():
            return int(correct_ans)
    return correct_ans

@router.get("/settings/fallback-mode")
async def get_fallback_mode(current_user=Depends(get_current_user)):
    return {"use_only_fallback": USE_ONLY_FALLBACK, "message": "Сейчас используются готовые шаблоны уроков" if USE_ONLY_FALLBACK else "Сейчас используется ИИ-генерация уроков"}

@router.post("/settings/fallback-mode/{enabled}")
async def set_fallback_mode(enabled: bool, current_user=Depends(get_current_user)):
    global USE_ONLY_FALLBACK
    USE_ONLY_FALLBACK = enabled
    status = "включен" if enabled else "выключен"
    return {"use_only_fallback": USE_ONLY_FALLBACK, "message": f"Режим fallback {status}"}

@router.get("/current")
async def get_current_lesson(current_user=Depends(get_current_user)):
    user_id = current_user["id"]
    level = current_user["current_level"]
    day = current_user["current_day"]
    lesson = get_or_generate_lesson(user_id, level, day)
    progress = get_user_progress(user_id, level, day)
    return {
        "lesson": lesson,
        "completed_tasks": progress["completed_tasks"],
        "is_completed": progress["is_completed"]
    }

@router.get("/all-progress/{level}")
async def get_all_progress(level: str, current_user=Depends(get_current_user)):
    user_id = current_user["id"]
    progress_map = {}
    for day in range(1, 61):
        progress = get_user_progress(user_id, level, day)
        progress_map[day] = {
            "completed_tasks": progress["completed_tasks"],
            "is_completed": progress["is_completed"]
        }
    return progress_map

@router.get("/{level}/{day}")
async def get_lesson_by_level(level: str, day: int, current_user=Depends(get_current_user)):
    user_id = current_user["id"]
    delay = random.randint(5, 10)
    await asyncio.sleep(delay)
    
    lesson = get_or_generate_lesson(user_id, level, day)
    progress = get_user_progress(user_id, level, day)
    return {
        "lesson": lesson,
        "completed_tasks": progress["completed_tasks"],
        "is_completed": progress["is_completed"]
    }

@router.get("/progress/{level}/{day}")
async def get_progress_by_level(level: str, day: int, current_user=Depends(get_current_user)):
    user_id = current_user["id"]
    progress = get_user_progress(user_id, level, day)
    lesson = load_lesson_from_file(level, day, user_id)
    total_tasks = len(lesson["tasks"]) if lesson else 5
    return {
        "level": level,
        "day": day,
        "completed_tasks": progress["completed_tasks"],
        "total_tasks": total_tasks,
        "is_completed": progress["is_completed"]
    }

@router.post("/check-answer")
async def check_answer(answer_data: dict, current_user=Depends(get_current_user)):
    user_id = current_user["id"]
    level = current_user["current_level"]
    day = current_user["current_day"]
    
    lesson_data = get_or_generate_lesson(user_id, level, day)
    
    task_id = answer_data.get("task_id")
    user_answer = answer_data.get("answer")
    
    task = None
    for t in lesson_data["tasks"]:
        if t["id"] == task_id:
            task = t
            break
    
    if not task:
        raise HTTPException(status_code=404, detail="Задание не найдено")
    
    is_correct = False
    correct_answer_text = None
    
    if task["type"] in ["multiple_choice", "grammar"]:
        answer_idx = int(user_answer) if isinstance(user_answer, str) and user_answer.isdigit() else user_answer
        
        correct_ans = normalize_correct_answer(task["correct_answer"])
        
        is_correct = answer_idx == correct_ans
        
        if isinstance(correct_ans, int) and 0 <= correct_ans < len(task["options"]):
            correct_answer_text = task["options"][correct_ans]
        else:
            correct_answer_text = str(task["options"][0]) if task["options"] else "Неизвестно"
            
    elif task["type"] == "text_input":
        user_answer_norm = normalize_text(str(user_answer))
        correct_answer_norm = normalize_text(str(task["correct_answer"]))
        
        is_correct = user_answer_norm == correct_answer_norm
        
        if not is_correct and len(user_answer_norm) > 2 and len(correct_answer_norm) > 2:
            if is_similar_answer(user_answer_norm, correct_answer_norm):
                is_correct = True
        
        correct_answer_text = task["correct_answer"]
    
    elif task["type"] == "image_choice":
        answer_idx = int(user_answer) if isinstance(user_answer, str) and user_answer.isdigit() else user_answer
        is_correct = answer_idx == task["correct_answer"]
        correct_answer_text = task["options"][task["correct_answer"]]
    
    elif task["type"] == "image_matching":
        user_pairs = user_answer if isinstance(user_answer, list) else []
        correct_pairs = task["correct_pairs"]
        
        if len(user_pairs) == len(correct_pairs):
            correct_count = 0
            for user_pair in user_pairs:
                for correct_pair in correct_pairs:
                    if (user_pair.get("image_index") == correct_pair["image_index"] and 
                        user_pair.get("word") == correct_pair["word"]):
                        correct_count += 1
                        break
            is_correct = correct_count == len(correct_pairs)
        else:
            is_correct = False
        
        correct_answer_text = "\n".join([f'{p["image_index"] + 1} -> {p["word"]}' for p in correct_pairs])
    
    progress = get_user_progress(user_id, level, day)
    
    if is_correct:
        task_already_completed = progress["completed_tasks"] > task["id"] - 1
        if not task_already_completed:
            completed = progress["completed_tasks"] + 1
            is_day_completed = completed >= len(lesson_data["tasks"])
            update_user_progress(user_id, level, day, completed, is_day_completed)
            if is_day_completed:
                current_completed = current_user["completed_tasks"] or 0
                update_user(user_id, completed_tasks=current_completed + len(lesson_data["tasks"]))
    
    completed_tasks_val = progress["completed_tasks"]
    if isinstance(completed_tasks_val, str):
        completed_tasks_val = int(completed_tasks_val) if completed_tasks_val.isdigit() else 0
    
    return {
        "is_correct": is_correct,
        "explanation": task.get("explanation", "Правильный ответ!"),
        "correct_answer": correct_answer_text,
        "is_last": task["id"] == lesson_data["tasks"][-1]["id"],
        "completed_tasks": completed_tasks_val + (1 if is_correct and completed_tasks_val <= task["id"] - 1 else 0)
    }

@router.post("/complete-day")
async def complete_day(current_user=Depends(get_current_user)):
    levels = ['A1', 'A2', 'B1', 'B2', 'C1']
    current_idx = levels.index(current_user["current_level"])
    current_day = current_user["current_day"]
    
    if current_day >= 60:
        if current_idx < len(levels) - 1:
            new_level = levels[current_idx + 1]
            update_user(current_user["id"], current_level=new_level, current_day=1)
            message = f"Поздравляем! Вы перешли на уровень {new_level}"
        else:
            message = "Поздравляем! Вы завершили все уровни!"
    else:
        next_day = current_day + 1
        update_user(current_user["id"], current_day=next_day)
        message = f"Отлично! День {next_day} теперь открыт"
    
    return {"message": message, "next_day": current_day + 1, "next_level": current_user["current_level"]}