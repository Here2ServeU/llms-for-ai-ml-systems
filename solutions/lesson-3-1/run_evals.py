"""Score two versions of the shelter helper, and say which scores dropped."""
import json


def read_lines(path):
    with open(path, encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def fits_the_form(reply):
    """True when the reply is JSON with exactly two boxes: answer and source."""
    try:
        found = json.loads(reply)
    except ValueError:
        return False
    # Gap 1: which boxes must it have?
    return isinstance(found, dict) and set(found) == {"answer", "source"}


def score(path):
    golden = {row["id"]: row for row in read_lines("data/golden.jsonl")}
    rows = read_lines(path)
    form = sum(fits_the_form(row["reply"]) for row in rows)
    # Gap 2: the golden row for this id says what the reply must include. Is it in the reply?
    facts = sum(golden[row["id"]]["must_include"] in row["reply"] for row in rows)
    quality = sum(row["judge"] for row in rows) / 3  # the judge gives 1, 2 or 3
    return {"form": round(form / len(rows), 2), "facts": round(facts / len(rows), 2),
            "quality": round(quality / len(rows), 2)}


if __name__ == "__main__":
    v1, v2 = score("data/answers_v1.jsonl"), score("data/answers_v2.jsonl")
    # Gap 3: keep the names where v2 is lower than v1.
    dropped = [name for name in v1 if v2[name] < v1[name]]
    with open("my-work/scores.json", "w", encoding="utf-8") as file:
        json.dump({"v1": v1, "v2": v2, "dropped": dropped}, file, indent=2)
    print("v1:", v1)
    print("v2:", v2)
    print("dropped:", ", ".join(dropped) or "nothing")
    print("ship v2?", "no" if dropped else "yes")
