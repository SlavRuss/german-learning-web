from fastapi import APIRouter, Depends, HTTPException
import json
import os
from backend.routers.auth import get_current_user

router = APIRouter(prefix="/api/phrases", tags=["phrases"])

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data")

@router.get("/sentences")
async def get_sentences(current_user = Depends(get_current_user)):
    path = os.path.join(DATA_PATH, "phrases_sentences.json")
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data
    except Exception:
        return {"sentences": []}

@router.get("/idioms")
async def get_idioms(current_user = Depends(get_current_user)):
    path = os.path.join(DATA_PATH, "phrases_idioms.json")
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data
    except Exception:
        return {"idioms": []}

@router.get("/poems")
async def get_poems(current_user = Depends(get_current_user)):
    path = os.path.join(DATA_PATH, "phrases_poems.json")
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data
    except Exception:
        return {"poems": []}