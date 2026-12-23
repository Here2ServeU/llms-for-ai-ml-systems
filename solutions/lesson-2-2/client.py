"""A client that survives a bad day: a time limit, a few retries, and a backup model."""
import random
import sys; sys.path.insert(0, ".")  # find the lab folder
import time

from lab.net import Busy

TRIES = 3
TIMEOUT = 10  # seconds


def ask(prompt, send, models=("main", "backup"), sleep=time.sleep):
    """send(model, prompt, timeout) makes one call. It may raise Busy or TimeoutError."""
    for model in models:
        for attempt in range(TRIES):
            try:
                # Gap 1: never call without a time limit.
                return send(model, prompt, TIMEOUT)
            except (Busy, TimeoutError):
                if attempt < TRIES - 1:
                    # Gap 2: wait 1, then 2, then 4 seconds, plus a random part of a second.
                    sleep(2 ** attempt + random.random())
    raise RuntimeError("every model failed. Tell a person.")


if __name__ == "__main__":
    def bad_day(model, prompt, timeout):
        print(f"  calling {model} ...")
        if model == "main":
            raise Busy("429")
        return "Pepper is ready."

    print(ask("Is Pepper ready?", bad_day, sleep=lambda seconds: print("  waiting")))
