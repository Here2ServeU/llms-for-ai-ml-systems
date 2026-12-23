"""Count tokens, then find out which temperature gives the steadiest answers."""
import json
import sys; sys.path.insert(0, ".")  # find the lab folder
from collections import Counter

from lab.tokens import split

prompts = json.load(open("data/prompts.json", encoding="utf-8"))
saved = json.load(open("data/answers_by_temperature.json", encoding="utf-8"))

# Gap 1: how many tokens are in the text? Use split.
tokens = {name: len(split(text)) for name, text in prompts.items()}


def steadiness(answers):
    """The share of answers that match the most common one. 1.0 means they are all the same."""
    top_count = Counter(answers).most_common(1)[0][1]
    # Gap 2: divide the top count by how many answers there are.
    return top_count / len(answers)


steady = {temperature: steadiness(answers) for temperature, answers in saved.items()}

# Gap 3: which temperature has the highest steadiness?
steadiest = max(steady, key=steady.get)

with open("my-work/steady.json", "w", encoding="utf-8") as file:
    json.dump({"tokens": tokens, "steadiness": steady, "steadiest": steadiest}, file, indent=2)

for name, count in tokens.items():
    print(f"{name}: {count} tokens")
for temperature, value in steady.items():
    print(f"temperature {temperature}: {value:.0%} the same")
print(f"steadiest: {steadiest}")
