import sqlite3
import os
import json
import shutil

def reset_all_lessons_complete():
    print("=" * 60)
    print("COMPLETE LESSON DELETION")
    print("=" * 60)
    
    levels = ['A1', 'A2', 'B1', 'B2', 'C1']
    deleted = 0
    
    for level in levels:
        level_path = f"backend/data/levels/{level}"
        
        if os.path.exists(level_path):
            files = os.listdir(level_path)
            print(f"\n[FOLDER] {level_path}")
            
            for file in files:
                if file.endswith(".json"):
                    file_path = os.path.join(level_path, file)
                    os.remove(file_path)
                    deleted += 1
                    print(f"   DELETED: {file}")
            
            remaining = [f for f in os.listdir(level_path) if f.endswith(".json")]
            if not remaining:
                print(f"   Folder {level} cleaned")
        else:
            print(f"\n[FOLDER] Not found: {level_path}")
            os.makedirs(level_path, exist_ok=True)
            print(f"   Folder created")
    
    print("\n" + "=" * 60)
    print(f"DELETED {deleted} LESSON FILES")
    print("=" * 60)

def reset_words_and_progress():
    print("\n" + "=" * 60)
    print("CLEARING WORD HISTORY AND PROGRESS")
    print("=" * 60)
    
    try:
        conn = sqlite3.connect("german_learning.db")
        cursor = conn.cursor()
        
        cursor.execute("DELETE FROM user_word_history")
        cursor.execute("DELETE FROM learned_words")
        cursor.execute("DELETE FROM user_translations")
        cursor.execute("DELETE FROM translator_cache")
        cursor.execute("DELETE FROM user_progress")
        
        cursor.execute("UPDATE users SET current_day = 1, completed_tasks = 0")
        
        conn.commit()
        conn.close()
        
        print("Word history cleared")
        print("User progress reset")
        
    except Exception as e:
        print(f"Error: {e}")

def full_reset():
    print("\n" + "🔴" * 30)
    print("FULL DATA RESET")
    print("🔴" * 30)
    
    reset_all_lessons_complete()
    
    reset_words_and_progress()
    
    print("\n" + "=" * 60)
    print("FULL RESET COMPLETED")
    print("=" * 60)
    print("\nNow:")
    print("  - No lessons exist")
    print("  - No word history")
    print("  - User progress reset")
    print("\nOn next run, lessons will be generated via AI")

if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("WARNING! This will delete ALL lessons without recovery")
    print("=" * 60)
    
    choice = input("\nSelect action:\n1 - Delete ALL lessons (keep history)\n2 - Full reset (lessons + history)\n3 - History only\n\nYour choice (1-3): ")
    
    if choice == "1":
        confirm = input("\nDelete ALL lessons? (yes/no): ")
        if confirm.lower() == "yes":
            reset_all_lessons_complete()
        else:
            print("Cancelled")
    elif choice == "2":
        confirm = input("\nFULL RESET? All lessons and history will be deleted! (yes/no): ")
        if confirm.lower() == "yes":
            full_reset()
        else:
            print("Cancelled")
    elif choice == "3":
        confirm = input("\nClear word history? (yes/no): ")
        if confirm.lower() == "yes":
            reset_words_and_progress()
        else:
            print("Cancelled")
    else:
        print("Invalid choice")