"""Checks that never change their mind: a form check, and a fact check."""
import json

GOLDEN = {row["id"]: row for row in map(json.loads, open("data/golden.jsonl", encoding="utf-8"))}

for row in map(json.loads, open("data/answers_v2.jsonl", encoding="utf-8")):
    try:
        form = set(json.loads(row["reply"])) == {"answer", "source"}
    except ValueError:
        form = False
    fact = GOLDEN[row["id"]]["must_include"] in row["reply"]
    print(f"{row['id']:10} form {'ok ' if form else 'BAD'}  fact {'ok' if fact else 'BAD'}")
