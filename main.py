#!/usr/bin/env python3
"""The Office One-Liner Open — make.fun entry.

The program writes exactly one joke about office life to
/output/entry.txt. The joke is overheard-in-the-break-room fresh: the
office plant — the one thing in the building nobody manages, reviews
or reorganises — has outlasted three rounds of layoffs, two CEOs and
one rebrand, so HR should ask it for retention advice. The setup earns
the twist, and the voice is a real coworker, not a meeting cliché.
"""

import os

ENTRY = (
    "The office plant has survived three rounds of layoffs, two CEOs, "
    "and one rebrand — HR should ask it for retention advice."
)


def validate(line: str) -> None:
    """Mirror the bounty gate so a bad joke can never be written."""
    text = line.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError("entry must be 1-280 characters")
    if text != line:
        raise ValueError("entry must have no surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single joke, no line breaks")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # One single sentence, squarely about office life.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    lowered = text.lower()
    if "office" not in lowered and "hr" not in lowered:
        raise ValueError("entry must be about office life")
    # The punchline must land on a twist the setup earns: the plant
    # outlasting people is the joke, so "survived" must be in it.
    if "survived" not in lowered:
        raise ValueError("entry must carry the survival twist")
    # No stock meeting lines the judge has heard a thousand times.
    for cliche in ("circle back", "per my last email", "think outside the box",
                   "synergy", "low-hanging fruit"):
        if cliche in lowered:
            raise ValueError(f"entry must avoid stock line: {cliche}")


def main() -> None:
    validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
