import random
from typing import Dict, Any, List

def shuffle_multiple_choice_task(task: Dict[str, Any]) -> Dict[str, Any]:
    if task.get("type") not in ["multiple_choice", "grammar", "image_choice"]:
        return task
    
    options = task.get("options", [])
    if not options or len(options) < 2:
        return task
    
    correct_answer = task.get("correct_answer")
    
    if correct_answer is None:
        return task
    
    if isinstance(correct_answer, int):
        if correct_answer < 0 or correct_answer >= len(options):
            return task
        correct_option = options[correct_answer]
    elif isinstance(correct_answer, str):
        if correct_answer not in options:
            return task
        correct_option = correct_answer
    else:
        return task
    
    new_options = options.copy()
    random.shuffle(new_options)
    new_correct_index = new_options.index(correct_option)
    
    task["options"] = new_options
    task["correct_answer"] = new_correct_index
    
    return task

def shuffle_all_tasks_in_lesson(lesson: Dict[str, Any]) -> Dict[str, Any]:
    if "tasks" not in lesson:
        return lesson
    
    for task in lesson["tasks"]:
        if task.get("type") in ["multiple_choice", "grammar", "image_choice"]:
            task = shuffle_multiple_choice_task(task)
    
    return lesson

def shuffle_lesson_after_generation(lesson: Dict[str, Any]) -> Dict[str, Any]:
    lesson = shuffle_all_tasks_in_lesson(lesson)
    
    tasks = lesson.get("tasks", [])
    random.shuffle(tasks)
    
    for i, task in enumerate(tasks):
        task["id"] = i + 1
    
    lesson["tasks"] = tasks
    
    return lesson