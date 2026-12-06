import random
import json
from pathlib import Path

PASSAGES = {
 'Easy': ['The sun is bright and the sky is blue. A small bird sings in the garden.', 'We learn new things every day. Practice helps us improve our skills.'],
 'Medium': ['Consistent practice builds confidence. Focus on accuracy before increasing your typing speed.', 'Python makes it possible to create useful applications with readable and maintainable code.'],
 'Hard': ['Reliable software requires thoughtful architecture, comprehensive testing, and precise documentation.', 'Efficient algorithms transform complex requirements into predictable, reproducible results.']}

def passage(level):
    return ' '.join(random.choices(PASSAGES[level], k=12))

def metrics(target, typed, seconds):
    correct = sum(a == b for a,b in zip(target, typed))
    return {'wpm': round(correct / 5 * 60 / seconds, 1) if seconds > 0 else 0.0,
            'accuracy': round(100 * correct / len(typed), 1) if typed else 0.0,
            'correct': correct, 'incorrect': len(typed)-correct}

def load_history(path):
    try:
        data = json.loads(Path(path).read_text(encoding='utf-8'))
        return data if isinstance(data,list) else []
    except (OSError, ValueError):
        return []

def save_history(path, history):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix('.tmp'); temp.write_text(json.dumps(history[-100:], indent=2), encoding='utf-8'); temp.replace(path)
