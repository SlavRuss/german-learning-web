from fastapi import APIRouter, Depends, HTTPException
import json
import os
from backend.routers.auth import get_current_user

router = APIRouter(prefix="/api/adult", tags=["adult"])

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data")

@router.get("/words")
async def get_adult_words(current_user = Depends(get_current_user)):
    if not current_user["adult_content"]:
        raise HTTPException(status_code=403, detail="Adult content not enabled")
    
    words_path = os.path.join(DATA_PATH, "adult_words.json")
    try:
        with open(words_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data
    except Exception:
        return {"words": []}

@router.get("/sentences")
async def get_adult_sentences(current_user = Depends(get_current_user)):
    if not current_user["adult_content"]:
        raise HTTPException(status_code=403, detail="Adult content not enabled")
    
    sentences_path = os.path.join(DATA_PATH, "adult_sentences.json")
    try:
        with open(sentences_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data
    except Exception:
        return {"sentences": []}