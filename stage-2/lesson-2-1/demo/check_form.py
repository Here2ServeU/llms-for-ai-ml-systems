"""Four replies. Which ones fit the form?"""
import json
import re

REPLIES = ['{"name": "Maria Lopez", "date": "2026-03-04"}',
           'Sure! Maria is coming in March.',
           '{"name": "Maria Lopez"}',
           '{"name": "Maria Lopez", "date": "March 4, 2026"}']


def problem(reply):
    try:
        form = json.loads(reply)
    except ValueError:
        return "not JSON"
    if set(form) != {"name", "date"}:
        return "wrong boxes"
    if form["date"] is not None and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", form["date"]):
        return "wrong date style"
    return "OK"


for reply in REPLIES:
    print(f"{problem(reply):17} {reply}")
