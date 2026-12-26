"""Does the judge model agree with a person? 3 is good, 2 is so-so, 1 is wrong."""
import json

sample = json.load(open("data/judge_sample.json", encoding="utf-8"))
agree = [row for row in sample if row["person"] == row["judge"]]
print(f"they agree on {len(agree)} of {len(sample)}")
for row in sample:
    if row not in agree:
        print(f"look again: {row['id']} (person {row['person']}, judge {row['judge']})")
