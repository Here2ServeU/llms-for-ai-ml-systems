"""Same test, three sizes of model. Pick the cheapest one that passes. All numbers are practice numbers."""
MODELS = [("large", 0.98, 0.0105), ("medium", 0.96, 0.0036), ("small", 0.81, 0.0006)]
BAR = 0.95

for name, score, price in MODELS:
    print(f"{name:7} score {score:.0%}   one call ${price:.4f}   {'passes' if score >= BAR else 'too weak'}")
good = [model for model in MODELS if model[1] >= BAR]
print("pick:", min(good, key=lambda model: model[2])[0])
