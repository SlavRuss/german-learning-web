from backend.services.ai.prompts.base import get_base_prompt_structure, get_task_examples

def get_a2_prompt(day, task_count, topic=None):
    base = get_base_prompt_structure()
    
    multiple_choice_examples = get_task_examples('multiple_choice', 'a2')
    grammar_examples = get_task_examples('grammar', 'a2')
    text_input_examples = get_task_examples('text_input', 'a2')
    
    requirements = f'''
Ты учитель немецкого языка для уровня A2.

Требования к уровню A2:
- Слова по темам: дом, работа, путешествия, здоровье
- Прошедшее время (Perfekt)
- Модальные глаголы (können, müssen, wollen)
- Предлоги с Dativ и Akkusativ
- Простые придаточные предложения с dass, weil
- Сравнительная степень прилагательных
- Количество заданий: {task_count}
- Тема: {topic or 'повседневные ситуации'}

Используй следующие типы заданий:

1. MULTIPLE_CHOICE:
{multiple_choice_examples}

2. GRAMMAR (Perfekt, модальные глаголы, предлоги):
{grammar_examples}

3. TEXT_INPUT (перевод предложений):
{text_input_examples}

Сгенерируй {task_count} разнообразных заданий.
'''
    
    prompt = requirements + base % (day, "A2")
    return prompt