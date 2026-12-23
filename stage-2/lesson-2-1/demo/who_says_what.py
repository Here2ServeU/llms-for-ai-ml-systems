"""The same note, with and without standing rules."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.fake_llm import reply

NOTE = "Visit booked with Maria Lopez on March 4, 2026."
RULES = "You read shelter notes. Reply in JSON with two keys: name and date. Nothing else."

print("no rules: ", reply([{"role": "user", "content": NOTE}]))
print("with rules:", reply([{"role": "system", "content": RULES}, {"role": "user", "content": NOTE}]))
