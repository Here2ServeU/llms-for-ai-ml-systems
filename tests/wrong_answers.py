"""Common mistakes, and the score each one should get: (lesson, file, old text, new text, points)."""
WRONG = [
    ("1.1", "steady.py", "len(split(text))", "len(text)", [False, True, True]),
    ("1.1", "steady.py", "max(steady, key=steady.get)", '"0.0"', [True, True, False]),
    ("2.1", "extract.py", 'f"<text>{text}</text>"', "text", [False, False, True]),
    ("2.1", "extract.py", 'set(form) != {"name", "date"}', '{"name", "date"} - set(form)', [True, True, False]),
    ("2.2", "plan_cost.py", "tokens_out * PRICE_OUT", "tokens_out * PRICE_IN", [False, True, True]),
    ("2.2", "client.py", "prompt, TIMEOUT)", "prompt, None)", [True, False, True]),
    ("2.2", "client.py", "2 ** attempt + random.random()", "1", [True, False, True]),
    ("2.2", "client.py", 'models=("main", "backup")', 'models=("main",)', [True, True, False]),
    ("3.1", "run_evals.py", "v2[name] < v1[name]", "True", [True, True, False]),
    ("3.1", "run_evals.py", '== {"answer", "source"}', '== {"answer"}', [False, False, False]),
]
