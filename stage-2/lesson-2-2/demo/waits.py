"""How long to wait before each retry. The random part keeps clients from all coming back at once."""
import random

for client in ("client A", "client B"):
    dice = random.Random(client)
    waits = [2 ** attempt + dice.random() for attempt in range(3)]
    print(client, " ".join(f"{wait:.1f}s" for wait in waits))
