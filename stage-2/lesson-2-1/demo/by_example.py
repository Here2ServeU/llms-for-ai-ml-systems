"""One example fixes the date style."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.fake_llm import reply

RULES = {"role": "system", "content": "You read shelter notes. Reply in JSON with two keys: name and date. Nothing else."}
EXAMPLE = [{"role": "user", "content": "Visit booked with Sam Reed on July 9, 2026."},
           {"role": "assistant", "content": '{"name": "Sam Reed", "date": "2026-07-09"}'}]
NOTE = {"role": "user", "content": "Visit booked with Maria Lopez on March 4, 2026."}

print("no example: ", reply([RULES, NOTE]))
print("one example:", reply([RULES, *EXAMPLE, NOTE]))
