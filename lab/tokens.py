"""A practice tokenizer. Real ones learn their pieces from huge amounts of text, so their counts differ from ours."""
import re

SHORT = 5


def split(text):
    """Short words stay whole. Long words become pieces of 4 letters. Punctuation counts too."""
    pieces = []
    for word in re.findall(r"\w+|[^\w\s]", text):
        if len(word) <= SHORT:
            pieces.append(word)
        else:
            pieces += [word[i:i + 4] for i in range(0, len(word), 4)]
    return pieces
