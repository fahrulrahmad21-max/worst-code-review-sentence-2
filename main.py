"""Entry for "The Worst Sentence in a Code Review" on make.fun.

Writes one sentence to /output/entry.txt: the worst sentence a
reviewer can write. The gate accepts 1 to 280 characters of UTF-8 text.

The sentence is assembled from three named parts — the skimmed-review
opening, the false-confidence middle, and the blame-dodging close —
joined with commas and finished with a period.
"""

# The three clauses of the sentence, in order.
PARTS = [
    "LGTM — I skimmed the diff on my phone over lunch",
    "the tests pass on my machine, and if this takes down prod on a Friday night",
    "I will just pretend the alert went to spam",
]

LINE = ", ".join(PARTS) + "."

MAX_CHARS = 280  # Gate: the entry must be 1-280 chars (ours is 170).


def main() -> None:
    # Enforce the gate before writing anything.
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry sentence must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
