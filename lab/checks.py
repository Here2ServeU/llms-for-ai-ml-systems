"""Scores the learner's own files. Each check returns 3 (passed, hint) pairs. It never shows the answer."""
import json

from lab.base import probe, read_json, run, throwaway, why

NEXT = "RAG for AI/ML Systems"


def check_steady(work):
    from collections import Counter

    from lab.tokens import split
    with throwaway(work) as folder:
        done = run(["my-work/steady.py"], folder)
        found = read_json(folder / "my-work/steady.json") or {}
        prompts, saved = read_json(folder / "data/prompts.json"), read_json(folder / "data/answers_by_temperature.json")
        counts = {name: len(split(text)) for name, text in prompts.items()}
        steady = {t: Counter(a).most_common(1)[0][1] / len(a) for t, a in saved.items()}
        (folder / "data/answers_by_temperature.json").write_text(json.dumps({"0.5": ["a", "b"], "0.9": ["c", "c"]}))
        run(["my-work/steady.py"], folder)
        other = read_json(folder / "my-work/steady.json") or {}
    return [
        (found.get("tokens") == counts, f"The token counts are off. Count the pieces that split gives back.{why(done)}"),
        (found.get("steadiness") == steady, f"Steadiness is the top count divided by how many answers there are.{why(done)}"),
        (found.get("steadiest") == "0.0" and other.get("steadiest") == "0.9",
         "I tried your script on other answers too. Let the code find the steadiest temperature. Don't type it in."),
    ]


EXTRACT = """
from extract import build_messages, read_reply
from lab.fake_llm import reply
notes = json.load(open("data/notes.json", encoding="utf-8"))
notes.append({"text": "Visit booked with Noor Haddad on August 30, 2027.", "name": "Noor Haddad", "date": "2027-08-30"})
seen = build_messages("SECRET-NOTE")
def refused(text):
    try:
        read_reply(text)
    except ValueError:
        return True
    return False
bad = ["Sure!", '{"name": "A B"}', '{"name": "A B", "date": "2026-01-02", "x": 1}', '{"name": "A B", "date": "May 2"}', "[]"]
out = {"system": seen[0]["role"] == "system" and "SECRET-NOTE" not in seen[0]["content"]
                 and "<text>SECRET-NOTE</text>" in seen[-1]["content"] and seen[-1]["role"] == "user"}
try:
    out["facts"] = all(read_reply(reply(build_messages(n["text"]))) == {"name": n["name"], "date": n["date"]} for n in notes)
except ValueError:
    out["facts"] = False
out["refused"] = [refused(text) for text in bad]
out["good"] = not refused('{"name": null, "date": null}')
print(json.dumps(out))
"""


def check_extract(work):
    with throwaway(work) as folder:
        seen, done = probe(folder, EXTRACT)
    seen = seen or {"system": False, "facts": False, "refused": [False], "good": False}
    return [
        (seen["system"], f"The rules go in the system message. The note goes in the last user message, inside <text> tags.{why(done)}"),
        (seen["facts"], f"Some notes gave the wrong name or date. One of them has an order hidden inside.{why(done)}"),
        (seen["good"] and all(seen["refused"]), f"read_reply should raise ValueError for a reply that doesn't fit the form.{why(done)}"),
    ]


CLIENT = """
from client import ask
from lab.net import Busy
from plan_cost import monthly_cost
def day(failures, error=Busy):
    log = {"calls": [], "waits": [], "limits": []}
    def send(model, prompt, timeout=None):
        log["calls"].append(model); log["limits"].append(timeout)
        if len(log["calls"]) <= failures:
            raise error("no")
        return "ok " + model
    try:
        log["said"] = ask("hi", send, sleep=log["waits"].append)
    except RuntimeError:
        log["said"] = "gave up"
    return log
print(json.dumps({"cost": [monthly_cost(100), monthly_cost(5000), monthly_cost(10, 1000, 0), monthly_cost(10, 0, 1000)],
                  "days": [day(0), day(2), day(3, TimeoutError), day(99)], "again": day(2)["waits"]}))
"""


def check_client(work):
    with throwaway(work) as folder:
        seen, done = probe(folder, CLIENT, seconds=20)
    if not seen:
        return [(False, f"plan_cost.py or client.py stopped early.{why(done)}")] * 3
    fine, slow, timeout, never = seen["days"]
    limits = [n for day in seen["days"] for n in day["limits"]]
    steps = all(1 <= day["waits"][0] < 2 and 2 <= day["waits"][1] < 3 for day in (slow, timeout) if len(day["waits"]) > 1)
    return [
        (seen["cost"] == [10.35, 517.5, 0.9, 4.5], "The monthly cost is off. Tokens in and tokens out have different prices."),
        (all(isinstance(n, (int, float)) and 0 < n <= 60 for n in limits) and steps and len(slow["waits"]) == 2
         and seen["again"] != slow["waits"],
         "Send a time limit with every call. Wait about 1 second, then 2, with a random part added each time."),
        ([fine["said"], slow["said"], timeout["said"], never["said"]] == ["ok main", "ok main", "ok backup", "gave up"],
         "I faked a good day, a busy day, a slow day and a terrible day. One of them didn't end the right way."),
    ]


def check_evals(work):
    with throwaway(work) as folder:
        done = run(["my-work/run_evals.py"], folder)
        found = read_json(folder / "my-work/scores.json") or {}
        (folder / "data/answers_v2.jsonl").write_text((folder / "data/answers_v1.jsonl").read_text(encoding="utf-8"), encoding="utf-8")
        run(["my-work/run_evals.py"], folder)
        same = read_json(folder / "my-work/scores.json") or {}
    return [
        (found.get("v1") == {"form": 1.0, "facts": 1.0, "quality": 0.93}, f"The v1 scores are off.{why(done)}"),
        (found.get("v2") == {"form": 0.8, "facts": 0.6, "quality": 0.93}, f"The v2 scores are off. Check the form and the facts apart.{why(done)}"),
        (found.get("dropped") == ["form", "facts"] and same.get("dropped") == [],
         "Name only the scores that went down. When the two versions are the same, nothing dropped."),
    ]


LESSONS = {
    "1.1": ("How LLMs Actually Work", "count tokens and find the steadiest setting", ["steady.py"], check_steady),
    "2.1": ("Prompts a System Can Trust", "get answers in a form my code can trust", ["extract.py"], check_extract),
    "2.2": ("Cost, Speed & Model Choice", "price an AI service and keep it running", ["plan_cost.py", "client.py"], check_client),
    "3.1": ("Testing & Judging LLM Answers", "score answers and catch what broke", ["run_evals.py"], check_evals),
}
