"""Entry for "The Worst Sentence in a Code Review" on make.fun.

Writes one sentence to /output/entry.txt: the worst sentence a
reviewer can write. The gate accepts 1 to 280 characters of UTF-8 text.
"""

LINE = "LGTM — I skimmed the diff on my phone over lunch, the tests pass on my machine, and if this breaks prod on a Friday night, I will just pretend the alert went to spam."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
