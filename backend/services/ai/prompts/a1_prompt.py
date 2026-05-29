from backend.services.ai.prompts.base import get_base_prompt_structure, get_task_examples

def get_a1_prompt(day, task_count, topic=None):
    base = get_base_prompt_structure()
    
    multiple_choice_examples = get_task_examples('multiple_choice', 'a1')
    grammar_examples = get_task_examples('grammar', 'a1')
    text_input_examples = get_task_examples('text_input', 'a1')
    
    requirements = f'''
Ты учитель немецкого языка для начинающих (уровень A1).

Требования к уровню A1:
- Только самые базовые слова и фразы
- Простые предложения из 3-5 слов
- Настоящее время (Präsens)
- Основные глаголы: sein, haben, werden, machen, gehen, kommen
- Базовые артикли: der, die, das
- Темы: приветствия, знакомство, семья, еда, цвета, числа до 20
- Количество заданий: {task_count}
- Тема: {topic or 'базовые слова и фразы'}

Используй следующие типы заданий:

1. MULTIPLE_CHOICE:
{multiple_choice_examples}

2. GRAMMAR:
{grammar_examples}

3. TEXT_INPUT:
{text_input_examples}

Сгенерируй {task_count} разнообразных заданий.
'''
    
    prompt = requirements + base % (day, "A1")
    return prompt