"""Agents vs Humans: one sentence on who ships better everyday apps.

Thesis: humans, through the end of 2027. Agents optimize the metric they
are handed; a person notices the human moment the metric never captured.
"""

import os

MAX_CHARS = 180  # gate: /output/entry.txt must be 1..180 UTF-8 characters

ENTRY = (
    "Humans ship better everyday apps by 2027 because agents optimize "
    "the metric they are given, while a person notices grandma tapping "
    "the same grey button eleven times and moves it."
)


def validate(text: str) -> str:
    assert text.strip(), "entry must not be only white space"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, gate is {MAX_CHARS}"
    assert text.count(".") == 1 and text.endswith("."), "exactly one sentence"
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(validate(ENTRY))


if __name__ == "__main__":
    main()
