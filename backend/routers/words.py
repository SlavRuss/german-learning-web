from fastapi import APIRouter, Depends, HTTPException
from datetime import date
import json
import os
import random
from backend.database import get_user_by_id, add_word_history, get_word_history, get_today_words_count, add_learned_word, get_unlearned_words, is_word_learned, load_static_words, get_today_learned_words_count, get_today_words_list, get_learned_words
from backend.routers.auth import get_current_user

router = APIRouter(prefix="/api/words", tags=["words"])

@router.get("/daily")
async def get_daily_word(current_user=Depends(get_current_user)):
    today = date.today().isoformat()
    today_count = get_today_learned_words_count(current_user["id"])
    
    daily_words_enabled = current_user["daily_words_enabled"] if isinstance(current_user["daily_words_enabled"], int) else 1
    
    if daily_words_enabled:
        try:
            from backend.services.ai.word_generator import word_generator
            learned_words = get_learned_words(current_user["id"])
            
            word_data = word_generator.generate_word(
                level=current_user["current_level"],
                learned_words_list=learned_words
            )
        except Exception as e:
            unlearned_words = get_unlearned_words(current_user["id"], 1)
            if unlearned_words:
                word_data = unlearned_words[0]
            else:
                all_words = load_static_words()
                word_data = random.choice(all_words) if all_words else {
                    "german": "Haus",
                    "transcription": "[haus]",
                    "translation": "house",
                    "example": "Das Haus ist groß.",
                    "level": "A1",
                    "type": "noun"
                }
    else:
        unlearned_words = get_unlearned_words(current_user["id"], 1)
        if unlearned_words:
            word_data = unlearned_words[0]
        else:
            all_words = load_static_words()
            word_data = random.choice(all_words) if all_words else {
                "german": "Haus",
                "transcription": "[haus]",
                "translation": "house",
                "example": "Das Haus ist groß.",
                "level": "A1",
                "type": "noun"
            }
    
    add_word_history(current_user["id"], today, today_count, word_data)
    add_learned_word(current_user["id"], word_data["german"], word_data)
    
    type_names = {
        'noun': 'noun',
        'verb': 'verb',
        'adjective': 'adjective',
        'particle': 'particle',
        'pronoun': 'pronoun',
        'adverb': 'adverb',
        'conjunction': 'conjunction',
        'preposition': 'preposition'
    }
    
    word_type = word_data.get("type", "noun")
    
    return {
        "german": word_data["german"],
        "transcription": word_data.get("transcription", ""),
        "translation": word_data["translation"],
        "example": word_data.get("example", ""),
        "level": word_data.get("level", current_user["current_level"]),
        "type": type_names.get(word_type, word_type),
        "learned_today_count": today_count + 1
    }

@router.get("/history")
async def history(limit: int = 30, current_user=Depends(get_current_user)):
    from datetime import date
    today = date.today().isoformat()
    today_words = get_today_words_list(current_user["id"])
    
    result = []
    for idx, word in enumerate(today_words):
        result.append({
            "word_date": today,
            "word_index": idx,
            "word_data": word
        })
    return result

@router.get("/stats")
async def stats(current_user=Depends(get_current_user)):
    today_count = get_today_learned_words_count(current_user["id"])
    all_history = get_word_history(current_user["id"], 1000)
    
    return {
        "total_words": len(all_history),
        "today_words": today_count
    }

@router.get("/learned")
async def get_learned(current_user=Depends(get_current_user)):
    from backend.database import get_learned_words
    words = get_learned_words(current_user["id"])
    return words

@router.get("/by-type/{word_type}")
async def get_words_by_type(word_type: str, current_user=Depends(get_current_user)):
    from backend.database import get_learned_words
    words = get_learned_words(current_user["id"])
    type_map = {
        'noun': 'noun',
        'adjective': 'adjective',
        'verb': 'verb',
        'particle': 'particle',
        'pronoun': 'pronoun',
        'adverb': 'adverb',
        'conjunction': 'conjunction',
        'preposition': 'preposition'
    }
    filtered = [w for w in words if w.get("type") == type_map.get(word_type, word_type)]
    return filtered

@router.get("/all-words")
async def get_all_words(current_user=Depends(get_current_user)):
    from backend.database import load_static_words
    all_words = load_static_words()
    learned = get_learned_words(current_user["id"])
    learned_set = {w["german"] for w in learned}
    
    result = []
    for word in all_words:
        result.append({
            **word,
            "is_learned": word["german"] in learned_set
        })
    return result