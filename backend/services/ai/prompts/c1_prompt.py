from backend.services.ai.prompts.base import get_base_prompt_structure, get_task_examples

def get_c1_prompt(day, task_count, topic=None):
    base = get_base_prompt_structure()
    
    multiple_choice_examples = get_task_examples('multiple_choice', 'c1')
    grammar_examples = get_task_examples('grammar', 'c1')
    text_input_examples = get_task_examples('text_input', 'c1')
    
    requirements = f'''
Ты учитель немецкого языка для продвинутого уровня C1.

Требования к уровню C1:
- Специализированная лексика (право, медицина, IT)
- Идиомы и фразеологизмы
- Стилистические фигуры
- Региональные варианты немецкого
- Литературный немецкий
- Сложные грамматические конструкции
- Нюансы формальной и неформальной речи
- Количество заданий: {task_count}
- Тема: {topic or 'сложные тексты и нюансы языка'}

Используй следующие типы заданий:

1. MULTIPLE_CHOICE (идиомы, стилистика):
{multiple_choice_examples}

2. GRAMMAR (сложные конструкции, Konjunktiv I):
{grammar_examples}

3. TEXT_INPUT (перевод сложных текстов, стилизация):
{text_input_examples}

Сгенерируй {task_count} разнообразных заданий.
'''
    
    prompt = requirements + base % (day, "C1")
    return prompt