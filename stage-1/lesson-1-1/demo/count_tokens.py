import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.tokens import split

for text in ["The cat sat.", "Unbelievable!", "Vaccinations are important."]:
    pieces = split(text)
    print(f"{len(pieces):2} tokens  {' | '.join(pieces)}")
