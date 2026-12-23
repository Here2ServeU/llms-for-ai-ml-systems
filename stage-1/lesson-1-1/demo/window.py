"""What happens when the text is longer than the window?"""
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.tokens import split

WINDOW = 30
TEXT = "Rule: never share a home address. Hello, I am calling about Pepper."

tokens = split(TEXT)
kept = tokens[-WINDOW:]
print(f"{len(tokens)} tokens sent, {len(kept)} kept")
print("the model sees:", " ".join(kept))
