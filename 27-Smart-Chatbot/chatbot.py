import re
import json
from datetime import datetime
from pathlib import Path

RULES = [(r'\b(hi|hello|hey)\b', 'Hello! How can I help you?'), (r'\bpython\b', 'Python is a general-purpose programming language.'), (r'\b(variable|variables)\b', 'A variable is a name associated with a value.'), (r'\b(loop|loops)\b', 'Loops repeat instructions. Python supports for and while loops.'), (r'\b(function|functions)\b', 'A function is a reusable block of code defined with def.'), (r'\b(thanks|thank you)\b', 'You are welcome!'), (r'\b(bye|goodbye)\b', 'Goodbye!')]

def reply(message, now=None):
    text = message.strip().lower()
    if not text: return 'Please enter a message.'
    now = now or datetime.now()
    if re.search(r'\btime\b', text): return now.strftime('Local time: %H:%M')
    if re.search(r'\b(date|today)\b', text): return now.strftime('Local date: %Y-%m-%d')
    for pattern, answer in RULES:
        if re.search(pattern, text): return answer
    return 'I do not know that yet. Try Python, variables, loops, functions, date or time.'

def load(path):
    try:
        data = json.loads(Path(path).read_text(encoding='utf-8'))
        return [x for x in data if isinstance(x, dict) and x.get('role') in ('You','Bot') and isinstance(x.get('text'),str)][-200:] if isinstance(data,list) else []
    except (OSError, ValueError): return []

def save(path, messages):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix('.tmp'); temp.write_text(json.dumps(messages[-200:], ensure_ascii=False), encoding='utf-8'); temp.replace(path)
