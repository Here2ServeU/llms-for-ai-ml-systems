"""One set of scores, three temperatures, ten picks each."""
import math
import random

SCORES = {"mat": 3.0, "chair": 2.0, "sofa": 1.5, "moon": 0.0}


def chances(temperature):
    if temperature == 0:
        best = max(SCORES, key=SCORES.get)
        return {word: float(word == best) for word in SCORES}
    powers = {word: math.exp(score / temperature) for word, score in SCORES.items()}
    return {word: power / sum(powers.values()) for word, power in powers.items()}


for temperature in (0, 0.7, 1.2):
    odds = chances(temperature)
    dice = random.Random(42)
    picks = dice.choices(list(odds), weights=list(odds.values()), k=10)
    print(f"temperature {temperature}")
    print("  chances:", "  ".join(f"{word} {chance:.0%}" for word, chance in odds.items()))
    print("  picks:  ", " ".join(picks))
