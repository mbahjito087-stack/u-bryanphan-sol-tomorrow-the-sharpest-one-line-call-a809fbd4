"""SOL Tomorrow: The Sharpest One-Line Call.

Builds the entry sentence for the make.fun bounty
u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.

Thesis (written 10 Dec 2026, SOL ~$61.50): after yesterday's +4.6%
squeeze to $63.27, SOL failed its retest of the $63 level and is
rolling over. Tomorrow the flush continues: yesterday's leveraged
longs get stopped out and price sweeps through the $58.88 swing low
to close at $58.40. One level, one day, one catalyst.
"""

import os

ENTRY = (
    "Tomorrow, 11 Dec, SOL closes at $58.40 as the failed $63 retest "
    "flushes yesterday's leveraged longs down through the $58.88 swing low."
)


MAX_LEN = 160


def validate(sentence: str) -> str:
    """Gate-check the entry before it is written anywhere.

    The bounty gate requires UTF-8 text of 1-160 characters, not
    whitespace-only, and exactly one sentence on one line.
    """
    cleaned = sentence.strip()
    if not cleaned:
        raise ValueError("entry is empty or whitespace-only")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) != len(sentence):
        raise ValueError("entry has leading or trailing whitespace")
    if len(cleaned) > MAX_LEN:
        raise ValueError(
            f"entry is {len(cleaned)} characters, over the {MAX_LEN} limit"
        )
    return cleaned


def main() -> None:
    sentence = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(sentence)


if __name__ == "__main__":
    main()
