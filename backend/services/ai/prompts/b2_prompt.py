from backend.services.ai.prompts.base import get_base_prompt_structure, get_task_examples

def get_b2_prompt(day, task_count, topic=None):
    base = get_base_prompt_structure()
    
    multiple_choice_examples = get_task_examples('multiple_choice', 'b2')
    grammar_examples = get_task_examples('grammar', 'b2')
    text_input_examples = get_task_examples('text_input', 'b2')
    
    requirements = f'''
Ты учитель немецкого языка для уровня B2 (выше среднего).

Требования к уровню B2:
- Темы: экономика, наука, искусство, политика
- Страдательный залог (Passiv)
- Конъюнктив II (Konjunktiv II) для вежливых форм и условий
- Сложные союзы: trotzdem, zwar...aber, je...desto
- Фразовые глаголы
- Нюансы значений синонимов
- Аргументация и дискуссия
- Количество заданий: {task_count}
- Тема: {topic or 'сложные темы для обсуждения'}

Используй следующие типы заданий:

1. MULTIPLE_CHOICE (сложная лексика, идиомы):
{multiple_choice_examples}

2. GRAMMAR (Passiv, Konjunktiv II, сложные союзы):
{grammar_examples}

3. TEXT_INPUT (аргументация, выражение мнения):
{text_input_examples}

Сгенерируй {task_count} разнообразных заданий.
'''
    
    prompt = requirements + base % (day, "B2")
    return prompt