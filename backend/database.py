import sqlite3
import os
import json
import random
from datetime import datetime

DATABASE_URL = "german_learning.db"

def init_db():
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            hashed_password TEXT NOT NULL,
            current_level TEXT DEFAULT 'A1',
            current_day INTEGER DEFAULT 1,
            completed_tasks INTEGER DEFAULT 0,
            daily_words_enabled INTEGER DEFAULT 1,
            notifications_enabled INTEGER DEFAULT 1,
            reminder_time TEXT DEFAULT '19:00',
            adult_content INTEGER DEFAULT 0,
            translator_enabled INTEGER DEFAULT 1,
            blitz_enabled INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_word_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            word_date TEXT NOT NULL,
            word_index INTEGER NOT NULL,
            word_data TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            level TEXT NOT NULL,
            day INTEGER NOT NULL,
            completed_tasks INTEGER DEFAULT 0,
            is_completed INTEGER DEFAULT 0,
            completed_at TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE,
            UNIQUE(user_id, level, day)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS learned_words (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            word_german TEXT NOT NULL,
            word_data TEXT NOT NULL,
            learned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE,
            UNIQUE(user_id, word_german)
        )
    ''')
    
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
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_translations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            original_text TEXT,
            translation TEXT,
            from_lang TEXT,
            to_lang TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    try:
        cursor.execute("ALTER TABLE users ADD COLUMN translator_enabled INTEGER DEFAULT 1")
    except sqlite3.OperationalError:
        pass
    
    try:
        cursor.execute("ALTER TABLE users ADD COLUMN adult_content INTEGER DEFAULT 0")
    except sqlite3.OperationalError:
        pass
    
    try:
        cursor.execute("ALTER TABLE users ADD COLUMN blitz_enabled INTEGER DEFAULT 1")
    except sqlite3.OperationalError:
        pass
    
    conn.commit()
    conn.close()
    print("Database initialized successfully")

def get_user_by_email(email):
    conn = sqlite3.connect(DATABASE_URL)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    user = cursor.fetchone()
    conn.close()
    return user

def get_user_by_id(user_id):
    conn = sqlite3.connect(DATABASE_URL)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    conn.close()
    return user

def create_user(username, email, hashed_password):
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO users (username, email, hashed_password, current_level, current_day, completed_tasks)
        VALUES (?, ?, ?, 'A1', 1, 0)
    ''', (username, email, hashed_password))
    conn.commit()
    user_id = cursor.lastrowid
    conn.close()
    return user_id

def update_user(user_id, **kwargs):
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    
    allowed_fields = [
        'username', 'current_level', 'current_day', 'completed_tasks', 
        'daily_words_enabled', 'notifications_enabled', 'reminder_time', 
        'adult_content', 'translator_enabled', 'blitz_enabled'
    ]
    
    updates = []
    values = []
    
    for field, value in kwargs.items():
        if field in allowed_fields:
            updates.append(f"{field} = ?")
            values.append(value)
    
    if updates:
        values.append(user_id)
        query = f"UPDATE users SET {', '.join(updates)}, updated_at = CURRENT_TIMESTAMP WHERE id = ?"
        cursor.execute(query, values)
        conn.commit()
    
    conn.close()
    return True

def add_word_history(user_id, word_date, word_index, word_data):
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO user_word_history (user_id, word_date, word_index, word_data)
        VALUES (?, ?, ?, ?)
    ''', (user_id, word_date, word_index, json.dumps(word_data, ensure_ascii=False)))
    conn.commit()
    conn.close()

def get_word_history(user_id, limit=30):
    conn = sqlite3.connect(DATABASE_URL)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM user_word_history 
        WHERE user_id = ? 
        ORDER BY created_at DESC 
        LIMIT ?
    ''', (user_id, limit))
    rows = cursor.fetchall()
    conn.close()
    
    history = []
    for row in rows:
        history.append({
            'word_date': row['word_date'],
            'word_data': json.loads(row['word_data'])
        })
    return history

def get_today_words_count(user_id):
    from datetime import date
    today = date.today().isoformat()
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT COUNT(*) FROM user_word_history 
        WHERE user_id = ? AND word_date = ?
    ''', (user_id, today))
    count = cursor.fetchone()[0]
    conn.close()
    return count

def get_user_progress(user_id, level, day):
    conn = sqlite3.connect(DATABASE_URL)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM user_progress 
        WHERE user_id = ? AND level = ? AND day = ?
    ''', (user_id, level, day))
    progress = cursor.fetchone()
    conn.close()
    
    if progress:
        return {
            'completed_tasks': progress['completed_tasks'],
            'is_completed': bool(progress['is_completed'])
        }
    return {'completed_tasks': 0, 'is_completed': False}

def update_user_progress(user_id, level, day, completed_tasks, is_completed=False):
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT OR REPLACE INTO user_progress 
        (user_id, level, day, completed_tasks, is_completed, completed_at)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (user_id, level, day, completed_tasks, 1 if is_completed else 0, 
          datetime.now().isoformat() if is_completed else None))
    conn.commit()
    conn.close()

def add_learned_word(user_id, word_german, word_data):
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT OR IGNORE INTO learned_words (user_id, word_german, word_data, learned_at)
        VALUES (?, ?, ?, ?)
    ''', (user_id, word_german, json.dumps(word_data, ensure_ascii=False), datetime.now().isoformat()))
    conn.commit()
    conn.close()

def get_learned_words(user_id, word_type=None):
    conn = sqlite3.connect(DATABASE_URL)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM learned_words WHERE user_id = ?
        ORDER BY learned_at DESC
    ''', (user_id,))
    rows = cursor.fetchall()
    conn.close()
    
    words = []
    for row in rows:
        word_data = json.loads(row['word_data'])
        words.append(word_data)
    return words

def is_word_learned(user_id, word_german):
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT COUNT(*) FROM learned_words 
        WHERE user_id = ? AND word_german = ?
    ''', (user_id, word_german))
    count = cursor.fetchone()[0]
    conn.close()
    return count > 0

def load_static_words():
    words_path = os.path.join(os.path.dirname(__file__), "data", "words.json")
    try:
        with open(words_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get("words", [])
    except Exception:
        return [
            {"german": "Haus", "transcription": "[haus]", "translation": "house", "example": "Das Haus ist groß. (The house is big.)", "level": "A1", "type": "noun"},
            {"german": "Buch", "transcription": "[buh]", "translation": "book", "example": "Ich lese ein Buch. (I am reading a book.)", "level": "A1", "type": "noun"},
            {"german": "Freund", "transcription": "[froynd]", "translation": "friend", "example": "Mein Freund kommt. (My friend is coming.)", "level": "A1", "type": "noun"},
            {"german": "essen", "transcription": "[esen]", "translation": "to eat", "example": "Wir essen zusammen. (We eat together.)", "level": "A1", "type": "verb"},
            {"german": "trinken", "transcription": "[trinken]", "translation": "to drink", "example": "Ich trinke Wasser. (I drink water.)", "level": "A1", "type": "verb"},
            {"german": "schön", "transcription": "[shön]", "translation": "beautiful", "example": "Das ist schön! (That is beautiful!)", "level": "A1", "type": "adjective"}
        ]

def get_unlearned_words(user_id, limit=1):
    all_words = load_static_words()
    learned = get_learned_words(user_id)
    learned_german = {w['german'] for w in learned}
    unlearned = [w for w in all_words if w['german'] not in learned_german]
    if len(unlearned) < limit:
        return random.sample(all_words, min(limit, len(all_words)))
    return random.sample(unlearned, limit)

def get_today_learned_words_count(user_id):
    from datetime import date
    today = date.today().isoformat()
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT COUNT(*) FROM user_word_history 
        WHERE user_id = ? AND word_date = ?
    ''', (user_id, today))
    count = cursor.fetchone()[0]
    conn.close()
    return count

def get_today_words_list(user_id):
    from datetime import date
    today = date.today().isoformat()
    conn = sqlite3.connect(DATABASE_URL)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('''
        SELECT word_data FROM user_word_history 
        WHERE user_id = ? AND word_date = ?
        ORDER BY word_index ASC
    ''', (user_id, today))
    rows = cursor.fetchall()
    conn.close()
    
    words = []
    for row in rows:
        words.append(json.loads(row['word_data']))
    return words