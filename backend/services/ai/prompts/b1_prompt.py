from backend.services.ai.prompts.base import get_base_prompt_structure, get_task_examples

def get_b1_prompt(day, task_count, topic=None):
    base = get_base_prompt_structure()
    
    multiple_choice_examples = get_task_examples('multiple_choice', 'b1')
    grammar_examples = get_task_examples('grammar', 'b1')
    text_input_examples = get_task_examples('text_input', 'b1')
    
    requirements = f'''
Ты учитель немецкого языка для уровня B1 (средний).

Требования к уровню B1:
- Темы: образование, культура, медиа, политика (базово)
- Прошедшее время (Präteritum) для модальных глаголов и sein/haben
- Будущее время (Futur I)
- Сложные придаточные: wenn, als, obwohl, damit
- Падежи: Genitiv
- Возвратные глаголы
- Разделяемые и неразделяемые приставки
- Количество заданий: {task_count}
- Тема: {topic or 'общение на бытовые темы'}

Используй следующие типы заданий:

1. MULTIPLE_CHOICE (лексика B1):
{multiple_choice_examples}

2. GRAMMAR (Präteritum, Futur I, придаточные):
{grammar_examples}

3. TEXT_INPUT (построение предложений):
{text_input_examples}

Сгенерируй {task_count} разнообразных заданий.
'''
    
    prompt = requirements + base % (day, "B1")
    return prompt