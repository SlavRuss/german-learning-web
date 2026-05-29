import json
import random
import time
import re
from datetime import datetime
from backend.services.ai.unified_client import unified_client
from backend.services.ai.fallbacks import get_fallback_for_level
from backend.services.ai.image_tasks import generate_image_choice_task, generate_image_matching_task

def log_with_time(message):
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] [BLITZ] {message}", flush=True)

class BlitzGenerator:
    def __init__(self):
        self.last_tasks = []
        self.max_history = 10

    def clean_json_response(self, content):
        content = content.strip()
        content = re.sub(r'^```json\s*', '', content)
        content = re.sub(r'^```\s*', '', content)
        content = re.sub(r'\s*```$', '', content)
        start = content.find('{')
        end = content.rfind('}')
        if start != -1 and end != -1:
            content = content[start:end+1]
        return content

    def generate_task(self, level):
        start_time = time.time()
        log_with_time(f"Генерация задания для уровня {level}")
        
        rand_val = random.random()
        log_with_time(f"rand_val = {rand_val:.2f}")
        
        if rand_val < 0.25:
            log_with_time("Выбран тип image_choice")
            return generate_image_choice_task(level)
        
        if rand_val < 0.5:
            log_with_time("Выбран тип image_matching")
            return generate_image_matching_task(level)
        
        log_with_time("Выбран тип ИИ-генерация")
        
        for attempt in range(3):
            task_type = random.choice(["multiple_choice", "grammar", "text_input"])
            
            if task_type == "multiple_choice":
                prompt = f'''Ты учитель немецкого языка для уровня {level}.

Сгенерируй ОДНО задание типа multiple_choice.

Правила:
- Вопрос ТОЛЬКО на русском языке
- 3-4 варианта ответа
- Только один правильный ответ

Пример:
{{"type": "multiple_choice", "question": "Как переводится 'Guten Morgen'?", "options": ["Доброе утро", "Добрый день", "Добрый вечер", "Спокойной ночи"], "correct_answer": 0, "explanation": "Guten Morgen - доброе утро"}}

Верни ТОЛЬКО JSON.'''

            elif task_type == "grammar":
                prompt = f'''Ты учитель немецкого языка для уровня {level}.

Сгенерируй ОДНО задание типа grammar.

Правила:
- Вопрос на русском языке
- Нужно вставить пропущенное слово или выбрать правильную форму
- 3-4 варианта ответа

Пример:
{{"type": "grammar", "question": "Вставь правильную форму: Ich ___ einen Hund.", "options": ["habe", "hat", "haben", "hast"], "correct_answer": 0, "explanation": "Ich habe - у меня есть"}}

Верни ТОЛЬКО JSON.'''

            else:
                prompt = f'''Ты учитель немецкого языка для уровня {level}.

Сгенерируй ОДНО задание типа text_input.

Правила:
- Вопрос на русском языке
- Нужно написать перевод слова или фразы
- Ответ - одно слово или короткая фраза

Пример:
{{"type": "text_input", "question": "Как переводится 'Haus'?", "correct_answer": "дом", "explanation": "Haus - дом"}}

Верни ТОЛЬКО JSON.'''

            try:
                response = unified_client.generate(
                    prompt,
                    options={
                        'num_ctx': 256,
                        'num_predict': 256,
                        'temperature': 0.7,
                        'top_k': 40,
                        'top_p': 0.9
                    }
                )
                
                content = response['response'].strip()
                clean_content = self.clean_json_response(content)
                task = json.loads(clean_content)
                
                if task.get('type') not in ["multiple_choice", "grammar", "text_input"]:
                    task['type'] = random.choice(["multiple_choice", "grammar", "text_input"])
                
                if task.get('type') in ['multiple_choice', 'grammar']:
                    options = task.get('options', [])
                    if len(options) < 2:
                        continue
                    correct = task.get('correct_answer')
                    if correct is None or not isinstance(correct, int) or correct < 0 or correct >= len(options):
                        continue
                
                if task.get('type') == 'text_input':
                    if not task.get('correct_answer') or len(str(task['correct_answer'])) < 1:
                        continue
                
                if 'question' not in task or len(task['question']) < 3:
                    continue
                
                if 'explanation' not in task:
                    task['explanation'] = "Правильный ответ!"
                
                self.last_tasks.append(task)
                if len(self.last_tasks) > self.max_history:
                    self.last_tasks.pop(0)
                
                total_time = time.time() - start_time
                log_with_time(f"Задание сгенерировано за {total_time:.1f} сек")
                return task
                
            except json.JSONDecodeError as e:
                log_with_time(f"Попытка {attempt + 1}: JSON ошибка - {str(e)[:80]}")
                continue
            except Exception as e:
                log_with_time(f"Попытка {attempt + 1}: ошибка - {str(e)[:80]}")
                continue
        
        total_time = time.time() - start_time
        log_with_time(f"Используем fallback за {total_time:.1f} сек")
        
        fallback_lesson = get_fallback_for_level(level, 999, 1)
        task = fallback_lesson['tasks'][0].copy()
        if 'id' in task:
            del task['id']
        return task

blitz_gen = BlitzGenerator()