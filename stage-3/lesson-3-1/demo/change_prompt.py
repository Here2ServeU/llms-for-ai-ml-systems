"""Test a prompt against the golden set. Then delete one rule, and see which score drops."""
import json
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.shelter_bot import reply

PROMPT = """You help visitors of Happy Paws Shelter.
Reply in JSON.
Always name the source.
"""

golden = [json.loads(line) for line in open("data/golden.jsonl", encoding="utf-8")]
form = facts = 0
for case in golden:
    answer = reply(PROMPT, case["question"])
    form += answer.startswith("{") and set(json.loads(answer)) == {"answer", "source"}
    facts += case["must_include"] in answer
print(f"form:  {form} / {len(golden)}")
print(f"facts: {facts} / {len(golden)}")
