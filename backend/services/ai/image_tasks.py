import random
from typing import List, Dict, Any
from backend.services.ai.image_database import get_images_by_level

def generate_image_choice_task(level: str) -> Dict[str, Any]:
    images = get_images_by_level(level)
    
    if len(images) < 4:
        images = get_images_by_level("A1")
    
    correct_image = random.choice(images)
    
    other_images = [img for img in images if img["word"] != correct_image["word"]]
    other_images = random.sample(other_images, min(3, len(other_images)))
    
    while len(other_images) < 3:
        other_images.append({"word": "Haus", "emoji": "🏠", "russian": "дом", "category": "дом"})
    
    options_words = [opt["word"] for opt in other_images] + [correct_image["word"]]
    random.shuffle(options_words)
    
    options_emojis = []
    options_texts = []
    for word in options_words:
        for img in images:
            if img["word"] == word:
                options_emojis.append(img["emoji"])
                options_texts.append(img["russian"])
                break
    
    correct_index = options_words.index(correct_image["word"])
    
    return {
        "type": "image_choice",
        "question": f"Какое изображение соответствует слову '{correct_image['word']}'?",
        "correct_word": correct_image["word"],
        "image_emoji": correct_image["emoji"],
        "image_description": correct_image["russian"],
        "options": options_emojis,
        "options_text": options_texts,
        "correct_answer": correct_index,
        "explanation": f"Слово '{correct_image['word']}' переводится как '{correct_image['russian']}' и обозначается {correct_image['emoji']}"
    }

def generate_image_matching_task(level: str) -> Dict[str, Any]:
    images = get_images_by_level(level)
    
    if len(images) < 4:
        images = get_images_by_level("A1")
    
    selected_images = random.sample(images, min(4, len(images)))
    
    while len(selected_images) < 4:
        selected_images.append({"word": "Haus", "emoji": "🏠", "russian": "дом", "category": "дом"})
    
    words_to_match = [img["word"] for img in selected_images]
    random.shuffle(words_to_match)
    
    return {
        "type": "image_matching",
        "question": "Сопоставьте изображения с правильными немецкими словами",
        "images": [
            {
                "emoji": img["emoji"],
                "description": img["russian"],
                "word": img["word"]
            }
            for img in selected_images
        ],
        "words": words_to_match,
        "correct_pairs": [
            {"image_index": i, "word": selected_images[i]["word"]}
            for i in range(len(selected_images))
        ],
        "explanation": "Сопоставьте каждое изображение с соответствующим немецким словом"
    }

def should_add_image_tasks(probability: float = 0.333) -> bool:
    return random.random() < probability

def add_image_tasks_to_lesson(lesson: Dict[str, Any], level: str) -> Dict[str, Any]:
    if not should_add_image_tasks():
        return lesson
    
    tasks = lesson.get("tasks", [])
    
    if not tasks:
        return lesson
    
    num_image_tasks = random.choice([1, 2])
    
    for _ in range(num_image_tasks):
        task_type = random.choice(["image_choice", "image_matching"])
        
        if task_type == "image_choice":
            new_task = generate_image_choice_task(level)
        else:
            new_task = generate_image_matching_task(level)
        
        insert_position = random.randint(0, len(tasks))
        tasks.insert(insert_position, new_task)
    
    for i, task in enumerate(tasks):
        task["id"] = i + 1
    
    lesson["tasks"] = tasks
    return lesson