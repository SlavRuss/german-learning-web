from backend.services.ai.fallbacks.a1_fallback import get_a1_fallback
from backend.services.ai.fallbacks.a2_fallback import get_a2_fallback
from backend.services.ai.fallbacks.b1_fallback import get_b1_fallback
from backend.services.ai.fallbacks.b2_fallback import get_b2_fallback
from backend.services.ai.fallbacks.c1_fallback import get_c1_fallback

def get_fallback_for_level(level: str, day: int, task_count: int = 5) -> dict:
    fallbacks = {
        'A1': get_a1_fallback,
        'A2': get_a2_fallback,
        'B1': get_b1_fallback,
        'B2': get_b2_fallback,
        'C1': get_c1_fallback
    }
    func = fallbacks.get(level, get_b1_fallback)
    return func(day, task_count)