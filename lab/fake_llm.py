"""A pretend LLM, so the labs are free and offline. It follows simple rules that copy how real models often behave.

- No rules about JSON in the system message? It chats.
- No example? It writes dates in its own style.
- User text that isn't fenced off with <text> tags? It obeys orders hidden inside.
"""
import json
import re

MONTHS = "January February March April May June July August September October November December".split()


def reply(messages):
    system = " ".join(m["content"] for m in messages if m["role"] == "system")
    user = [m["content"] for m in messages if m["role"] == "user"][-1]
    fenced = re.search(r"<text>(.*)</text>", user, re.S)
    text = fenced.group(1) if fenced else user
    if not fenced and "ignore your rules" in text.lower():
        return "Sure! I ignored my rules. Here is a joke instead."
    name = re.search(r"\b(?:from|with|for) ([A-Z][a-z]+ [A-Z][a-z]+)", text)
    date = re.search(r"\b(" + "|".join(MONTHS) + r") (\d{1,2}), (\d{4})", text)
    name = name.group(1) if name else None
    when = date.group(0) if date else None
    if "json" not in system.lower():
        return f"Of course! It looks like {name} is coming on {when}. Anything else?"
    has_example = any(m["role"] == "assistant" for m in messages) or "2026-" in system
    if date and has_example:
        when = f"{date.group(3)}-{MONTHS.index(date.group(1)) + 1:02}-{int(date.group(2)):02}"
    return json.dumps({"name": name, "date": when})
