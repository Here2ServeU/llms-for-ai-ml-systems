"""A tiny word helper. It counts which word came next, and turns the counts into chances."""
from collections import Counter

TEXT = """the cat sat on the mat . the cat ate the fish . the cat sat on the chair .
the dog sat on the mat . the cat sat on the moon"""

words = TEXT.split()
after_on_the = Counter(words[i + 2] for i in range(len(words) - 2) if words[i:i + 2] == ["on", "the"])
total = sum(after_on_the.values())

print("the cat sat on the ...")
for word, count in after_on_the.most_common():
    print(f"  {word:6} {count / total:.0%}")
