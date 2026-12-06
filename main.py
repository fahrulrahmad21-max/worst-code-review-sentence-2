"""Entry for "The Worst Sentence in a Code Review" on make.fun.

Writes one sentence to /output/entry.txt: the worst sentence a
reviewer can write. The gate accepts 1 to 280 characters of UTF-8 text.
"""

OPENING = "LGTM — I skimmed the diff on my phone over lunch"
MIDDLE = "the tests pass on my machine, and if this takes down prod on a Friday night"
CLOSING = "I will just pretend the alert went to spam"

LINE = f"{OPENING}, {MIDDLE}, {CLOSING}."

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry sentence must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
