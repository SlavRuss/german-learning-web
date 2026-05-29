import ollama
import json
import re
import random
import time
from datetime import datetime
from backend.services.ai.unified_client import unified_client
from backend.services.ai.prompts import get_prompt_for_level
from backend.services.ai.answer_shuffler import shuffle_lesson_after_generation
from backend.services.ai.fallbacks import get_fallback_for_level

def log_with_time(message):
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] {message}", flush=True)

def validate_and_fix_task(task, index):
    if 'correct_answer' not in task:
        task['correct_answer'] = 0
    
    if task['type'] in ['multiple_choice', 'grammar']:
        options = task.get('options', [])
        if len(options) < 2:
            task['options'] = ['Variant 1', 'Variant 2']
            options = task['options']
        
        correct = task['correct_answer']
        if isinstance(correct, int):
            if correct < 0 or correct >= len(options):
                task['correct_answer'] = 0
        elif isinstance(correct, str):
            try:
                correct_int = int(correct)
                if 0 <= correct_int < len(options):
                    task['correct_answer'] = correct_int
                else:
                    task['correct_answer'] = 0
            except ValueError:
                task['correct_answer'] = 0
    
    elif task['type'] == 'text_input':
        if not task.get('correct_answer') or len(str(task['correct_answer'])) < 1:
            task['correct_answer'] = 'answer'
    
    if not task.get('explanation'):
        task['explanation'] = 'Correct answer!'
    
    task['id'] = index + 1
    return task

def fix_broken_json(text):
    text = re.sub(r'\n\s*\n', '\n', text)
    
    text = re.sub(r',\s*}', '}', text)
    text = re.sub(r',\s*]', ']', text)
    
    text = re.sub(r'([^\\])\'([^\']*)\'', r'\1"\2"', text)
    
    text = re.sub(r'([{,]\s*)([a-zA-Z_][a-zA-Z0-9_]*)\s*:', r'\1"\2":', text)
    
    text = re.sub(r':\s*"([^"]*)"\s*([,}])', r': "\1"\2', text)
    
    text = re.sub(r'"correct_answer":\s*([a-zA-Z_][a-zA-Z0-9_]*)', r'"correct_answer": "\1"', text)
    
    text = re.sub(r'"correct_answer":\s*"(\d+)"', r'"correct_answer": \1', text)
    
    lines = text.split('\n')
    fixed_lines = []
    brace_count = 0
    bracket_count = 0
    
    for line in lines:
        brace_count += line.count('{') - line.count('}')
        bracket_count += line.count('[') - line.count(']')
        fixed_lines.append(line)
    
    if brace_count > 0:
        fixed_lines.append('}' * brace_count)
    if bracket_count > 0:
        fixed_lines.append(']' * bracket_count)
    
    return '\n'.join(fixed_lines)

def extract_json(text):
    patterns = [
        r'```json\s*([\s\S]*?)\s*```',
        r'```\s*([\s\S]*?)\s*```',
        r'(\{[\s\S]*"tasks"[\s\S]*\})',
        r'(\{[\s\S]*\})'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text, re.DOTALL)
        if match:
            json_str = match.group(1)
            json_str = fix_broken_json(json_str)
            return json_str
    return None

def parse_json_with_repair(json_str):
    try:
        return json.loads(json_str)
    except json.JSONDecodeError as e:
        log_with_time(f"   First parse failed: {e}")
        
        json_str = fix_broken_json(json_str)
        
        try:
            return json.loads(json_str)
        except json.JSONDecodeError as e2:
            log_with_time(f"   Second parse failed: {e2}")
            
            lines = json_str.split('\n')
            for i, line in enumerate(lines):
                if 'correct_answer' in line and ':' in line:
                    parts = line.split(':')
                    if len(parts) >= 2:
                        value = parts[1].strip().strip(',').strip('"')
                        if value.isdigit():
                            lines[i] = f'  "correct_answer": {value},'
                        else:
                            lines[i] = f'  "correct_answer": "{value}",'
            
            json_str = '\n'.join(lines)
            json_str = fix_broken_json(json_str)
            
            try:
                return json.loads(json_str)
            except json.JSONDecodeError:
                raise

class AILessonGenerator:
    def __init__(self, model="jobautomation/OpenEuroLLM-German"):
        self.model = model

    def generate_lesson(self, level, day, topic=None, task_count=None):
        if task_count is None:
            task_count = random.randint(5, 7)
        else:
            task_count = max(1, min(task_count, 10))
        
        start_time = time.time()
        
        if day == 999:
            log_with_time(f"BLITZ mode: level {level}")
        else:
            log_with_time(f"Lesson generation: level {level}, day {day}, tasks {task_count}")
        
        prompt = get_prompt_for_level(level, day, task_count, topic)
        
        if day == 999:
            prompt += '''
Return ONLY valid JSON. No markdown, no explanations.

Example:
{
  "day": 999,
  "level": "A1",
  "title": "Blitz task",
  "tasks": [
    {"id": 1, "type": "multiple_choice", "question": "Question in Russian", "options": ["A", "B", "C"], "correct_answer": 0, "explanation": "Explanation in Russian"}
  ]
}'''
        else:
            prompt += f'''
Return ONLY valid JSON. No markdown, no explanations.

Example:
{{
  "day": {day},
  "level": "{level}",
  "title": "Lesson title in Russian",
  "tasks": [
    {{"id": 1, "type": "multiple_choice", "question": "Question in Russian", "options": ["Option 1", "Option 2"], "correct_answer": 0, "explanation": "Explanation in Russian"}},
    {{"id": 2, "type": "text_input", "question": "Question in Russian", "correct_answer": "answer", "explanation": "Explanation in Russian"}}
  ]
}}'''

        for attempt in range(3):
            if day != 999:
                log_with_time(f"   Attempt {attempt + 1}/3...")
            
            try:
                generate_start = time.time()
                
                response = unified_client.generate(
                    prompt,
                    options={
                        'num_ctx': 512 if day == 999 else 1024,
                        'num_predict': 256 if day == 999 else 512,
                        'temperature': 0.6,
                        'top_k': 30,
                        'top_p': 0.85
                    }
                )
                
                generate_time = time.time() - generate_start
                if day != 999:
                    log_with_time(f"   Response received in {generate_time:.1f}s")
                
                content = response['response'].strip()
                
                json_str = extract_json(content)
                if not json_str:
                    if day != 999:
                        log_with_time(f"   Failed to extract JSON")
                    continue
                
                try:
                    lesson = parse_json_with_repair(json_str)
                except json.JSONDecodeError as e:
                    if day != 999:
                        log_with_time(f"   Still broken after repair: {e}")
                    continue
                
                if 'tasks' not in lesson or len(lesson['tasks']) < 1:
                    if day != 999:
                        log_with_time(f"   No tasks in response")
                    continue
                
                if day == 999 and len(lesson['tasks']) > 1:
                    lesson['tasks'] = lesson['tasks'][:1]
                
                lesson['day'] = day
                lesson['level'] = level
                
                if 'title' not in lesson:
                    lesson['title'] = f"German lesson {level} day {day}"
                
                for i, task in enumerate(lesson['tasks']):
                    task = validate_and_fix_task(task, i)
                    lesson['tasks'][i] = task
                
                lesson = shuffle_lesson_after_generation(lesson)
                
                total_time = time.time() - start_time
                
                if day == 999:
                    log_with_time(f"BLITZ TASK generated in {total_time:.1f}s")
                else:
                    log_with_time(f"SUCCESS! Generated {len(lesson['tasks'])} tasks in {total_time:.1f}s")
                return lesson
                
            except Exception as e:
                if day != 999:
                    log_with_time(f"   Error: {e}")
                continue
        
        total_time = time.time() - start_time
        
        if day == 999:
            log_with_time(f"Failed to generate BLITZ task in {total_time:.1f}s, using fallback")
        else:
            log_with_time(f"All attempts failed in {total_time:.1f}s, using fallback")
        
        return get_fallback_for_level(level, day, 1 if day == 999 else task_count)

generator = AILessonGenerator()