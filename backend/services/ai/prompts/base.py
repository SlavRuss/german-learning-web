import json
import os

def load_template(template_name, level=None):
    if level:
        template_path = os.path.join(os.path.dirname(__file__), '..', 'templates', level, f'{template_name}.json')
    else:
        template_path = os.path.join(os.path.dirname(__file__), '..', 'templates', f'{template_name}.json')
    
    try:
        with open(template_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return None

def get_task_examples(task_type, level='base'):
    template = load_template(task_type, level)
    if template and 'examples' in template:
        examples_text = ""
        for i, ex in enumerate(template['examples'][:2], 1):
            examples_text += f"\n  Пример {i}:\n"
            examples_text += f"    Вопрос: {ex['question']}\n"
            if 'options' in ex:
                examples_text += f"    Варианты: {ex['options']}\n"
                examples_text += f"    Правильный ответ: {ex['options'][ex['correct_answer']]}\n"
            else:
                examples_text += f"    Правильный ответ: {ex['correct_answer']}\n"
            examples_text += f"    Пояснение: {ex['explanation']}\n"
        return examples_text
    return ""

def get_base_prompt_structure():
    return '''

Верни ответ ТОЛЬКО в формате JSON, без пояснений, без markdown.

Создай от 5 до 7 заданий для урока.

Структура ответа:
{
  "day": %d,
  "level": "%s",
  "title": "Название урока на русском языке",
  "tasks": [
    {
      "id": 1,
      "type": "multiple_choice",
      "question": "Вопрос на русском языке",
      "options": ["вариант1", "вариант2", "вариант3", "вариант4"],
      "correct_answer": 0,
      "explanation": "Пояснение на русском языке"
    },
    {
      "id": 2,
      "type": "text_input",
      "question": "Как переводится слово?",
      "correct_answer": "правильный ответ",
      "explanation": "Пояснение перевода"
    }
  ]
}

ПРАВИЛА:
- Все вопросы и объяснения ТОЛЬКО на русском языке
- correct_answer для multiple_choice - индекс (0,1,2,3)
- correct_answer для text_input - строка с ответом
- НЕ ПИШИ лишнего текста, ТОЛЬКО JSON
'''