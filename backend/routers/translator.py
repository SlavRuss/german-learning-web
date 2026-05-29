from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from backend.routers.auth import get_current_user
from backend.services.ai.unified_client import unified_client
import hashlib
import sqlite3
import re
from datetime import datetime
import time

router = APIRouter(prefix="/api/translator", tags=["translator"])

class TranslateRequest(BaseModel):
    text: str
    from_lang: str = "auto"
    to_lang: str = "ru"

def log_with_time(message):
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] [TRANSLATOR] {message}", flush=True)

def normalize_text(text):
    text = text.lower().strip()
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^\w\sao]', '', text)
    return text

def get_cache_key(text, from_lang, to_lang):
    normalized = normalize_text(text)
    key = f"{normalized}_{from_lang}_{to_lang}"
    return hashlib.md5(key.encode('utf-8')).hexdigest()

def get_cached_translation(original_text, from_lang, to_lang):
    conn = sqlite3.connect("german_learning.db")
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS translator_cache (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cache_key TEXT UNIQUE,
            original_text TEXT,
            normalized_text TEXT,
            translation TEXT,
            from_lang TEXT,
            to_lang TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            user_id INTEGER
        )
    ''')
    conn.commit()
    
    normalized = normalize_text(original_text)
    
    cursor.execute('''
        SELECT translation, original_text FROM translator_cache 
        WHERE normalized_text = ? AND from_lang = ? AND to_lang = ?
        ORDER BY created_at DESC LIMIT 1
    ''', (normalized, from_lang, to_lang))
    
    result = cursor.fetchone()
    conn.close()
    
    if result:
        return result[0], result[1]
    return None, None

def save_cached_translation(cache_key, original_text, translation, from_lang, to_lang, user_id):
    conn = sqlite3.connect("german_learning.db")
    cursor = conn.cursor()
    
    normalized = normalize_text(original_text)
    
    cursor.execute('''
        INSERT OR REPLACE INTO translator_cache 
        (cache_key, original_text, normalized_text, translation, from_lang, to_lang, user_id, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (cache_key, original_text, normalized, translation, from_lang, to_lang, user_id, datetime.now()))
    
    conn.commit()
    conn.close()

def save_translation_history(user_id, original_text, translation, from_lang, to_lang):
    conn = sqlite3.connect("german_learning.db")
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_translations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            original_text TEXT,
            translation TEXT,
            from_lang TEXT,
            to_lang TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    
    cursor.execute('''
        INSERT INTO user_translations (user_id, original_text, translation, from_lang, to_lang)
        VALUES (?, ?, ?, ?, ?)
    ''', (user_id, original_text, translation, from_lang, to_lang))
    
    conn.commit()
    conn.close()

def get_user_translation_history(user_id, limit=50):
    conn = sqlite3.connect("german_learning.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT * FROM user_translations 
        WHERE user_id = ? 
        ORDER BY created_at DESC 
        LIMIT ?
    ''', (user_id, limit))
    
    rows = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in rows]

def detect_language(text):
    german_chars = set('aooAOO')
    if any(char in text for char in german_chars):
        return 'de'
    
    german_words = ['der', 'die', 'das', 'und', 'ist', 'sein', 'haben', 'werden', 'ich', 'du', 'er', 'sie', 'wir', 'ihr']
    words = text.lower().split()
    if any(word in german_words for word in words[:5]):
        return 'de'
    
    return 'ru'

@router.post("/translate")
async def translate(
    request: TranslateRequest,
    current_user=Depends(get_current_user)
):
    start_time = time.time()
    
    if not request.text or len(request.text.strip()) == 0:
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    log_with_time(f"TRANSLATION START: '{request.text[:50]}...'")
    
    from_lang = request.from_lang
    to_lang = request.to_lang
    
    if from_lang == "auto":
        from_lang = detect_language(request.text)
        log_with_time(f"   Auto-detected language: {from_lang}")
        if from_lang == to_lang:
            to_lang = "ru" if from_lang == "de" else "de"
            log_with_time(f"   Swapped language: to={to_lang}")
    
    cache_key = get_cache_key(request.text, from_lang, to_lang)
    
    cached, cached_original = get_cached_translation(request.text, from_lang, to_lang)
    if cached:
        save_translation_history(current_user["id"], request.text, cached, from_lang, to_lang)
        total_time = time.time() - start_time
        log_with_time(f"TRANSLATION FROM CACHE in {total_time:.1f}s: '{cached[:50]}...'")
        return {
            "original": request.text,
            "translation": cached,
            "from_lang": from_lang,
            "to_lang": to_lang,
            "cached": True,
            "matched_original": cached_original
        }
    
    if from_lang == "de" and to_lang == "ru":
        instruction = "Translate the following text from German to Russian. Return ONLY the translation, no explanations."
    elif from_lang == "ru" and to_lang == "de":
        instruction = "bersetze den folgenden Text aus dem Russischen ins Deutsche. Gib NUR die bersetzung zurck, ohne Erklrungen."
    else:
        raise HTTPException(status_code=400, detail="Unsupported languages")
    
    prompt = f"""{instruction}

Text: {request.text}

Translation:"""
    
    try:
        generate_start = time.time()
        log_with_time(f"   Calling AI for translation...")
        
        response = unified_client.generate(
            prompt,
            options={
                'num_ctx': 512,
                'num_predict': 256,
                'temperature': 0.3
            }
        )
        
        generate_time = time.time() - generate_start
        log_with_time(f"   AI responded in {generate_time:.1f}s")
        
        translation = response['response'].strip()
        
        if translation.startswith('```'):
            translation = translation.split('```')[1]
            if translation.startswith('\n'):
                translation = translation[1:]
        if translation.lower().startswith('translation:'):
            translation = translation[11:].strip()
        
        save_cached_translation(cache_key, request.text, translation, from_lang, to_lang, current_user["id"])
        save_translation_history(current_user["id"], request.text, translation, from_lang, to_lang)
        
        total_time = time.time() - start_time
        log_with_time(f"TRANSLATION COMPLETED in {total_time:.1f}s")
        
        return {
            "original": request.text,
            "translation": translation,
            "from_lang": from_lang,
            "to_lang": to_lang,
            "cached": False
        }
        
    except Exception as e:
        total_time = time.time() - start_time
        log_with_time(f"TRANSLATION ERROR in {total_time:.1f}s: {e}")
        raise HTTPException(status_code=500, detail=f"Translation error: {str(e)}")

@router.get("/history")
async def get_history(
    limit: int = 50,
    current_user=Depends(get_current_user)
):
    log_with_time(f"Translation history request (limit={limit})")
    history = get_user_translation_history(current_user["id"], limit)
    return {"history": history}

@router.delete("/history")
async def clear_history(
    current_user=Depends(get_current_user)
):
    log_with_time(f"Clearing translation history for user {current_user['id']}")
    
    conn = sqlite3.connect("german_learning.db")
    cursor = conn.cursor()
    
    cursor.execute(
        "DELETE FROM user_translations WHERE user_id = ?",
        (current_user["id"],)
    )
    
    conn.commit()
    conn.close()
    
    return {"message": "Translation history cleared"}