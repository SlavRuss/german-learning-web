from fastapi import APIRouter, Depends, HTTPException
from backend.routers.auth import get_current_user
from backend.services.ai.generator import generator
from backend.services.ollama_manager import ollama_manager
import os
import json
import sys
import time
import signal

router = APIRouter(prefix="/api/ai", tags=["ai"])

LESSONS_BASE_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "levels")

def get_lesson_filename(day, level, user_id):
    return f"day_{day}_{level}_ID_{user_id}.json"

@router.post("/generate-lesson")
async def generate_lesson(
    level: str,
    day: int,
    topic: str = None,
    current_user = Depends(get_current_user)
):
    user_id = current_user["id"]
    lesson = generator.generate_lesson(level, day, topic)
    
    level_dir = os.path.join(LESSONS_BASE_PATH, level)
    os.makedirs(level_dir, exist_ok=True)
    
    filename = get_lesson_filename(day, level, user_id)
    file_path = os.path.join(level_dir, filename)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(lesson, f, ensure_ascii=False, indent=2)
    
    return lesson

@router.get("/performance-mode")
async def get_performance_mode(current_user=Depends(get_current_user)):
    return {
        "mode": "max" if ollama_manager.max_performance else "balanced",
        "message": "Max performance mode" if ollama_manager.max_performance else "Balanced mode"
    }

@router.post("/performance-mode/{mode}")
async def set_performance_mode(mode: str, current_user=Depends(get_current_user)):
    if mode == "max":
        ollama_manager.set_max_performance(True)
        return {"status": "success", "mode": "max", "message": "Max performance mode enabled"}
    elif mode == "balanced":
        ollama_manager.set_max_performance(False)
        return {"status": "success", "mode": "balanced", "message": "Balanced mode enabled"}
    else:
        raise HTTPException(status_code=400, detail="Mode must be 'max' or 'balanced'")

@router.post("/restart-ollama")
async def restart_ollama(current_user=Depends(get_current_user)):
    try:
        if ollama_manager.process:
            if sys.platform == "win32":
                ollama_manager.process.terminate()
            else:
                ollama_manager.process.send_signal(signal.SIGTERM)
            time.sleep(2)
        
        ollama_manager.start_ollama()
        return {"status": "success", "message": "Ollama restarted"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Restart error: {e}")