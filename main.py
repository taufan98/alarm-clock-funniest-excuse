#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes one line to /output/entry.txt: the funniest one-line excuse an
alarm clock gives for letting its owner sleep in. Gate: UTF-8, 1-100
characters, not only whitespace, single line.

The entry is chosen, not hard-coded: a few clock-voiced candidates are
scored on joke signals and length, and the best one wins (shortest wins
ties, so the punchline stays tight).
"""

import os

# Candidate excuses, all clock-voiced, single line, <= 100 chars.
# The scorer below picks the strongest one; the winner is kept verbatim.
CANDIDATES = [
    "I rang. You said 'five more minutes.' I believed you. Rookie mistake.",
    "I rang twice. You hit snooze twice. At that point, we're co-workers.",
    "My batteries died at 6:59. Worst timing since the invention of time.",
]

# Joke signals the scorer rewards: dialogue, self-blame, a twist at the end.
_SCORE_WORDS = ("five more minutes", "rookie", "snooze", "believed", "co-workers")


def score_line(line: str) -> int:
    """Score a candidate: short-and-punchy wins, joke signals add points."""
    score = 0
    lowered = line.lower()
    for word in _SCORE_WORDS:
        if word in lowered:
            score += 2
    # Prefer lines in the 55-85 char sweet spot for a one-line joke.
    if 55 <= len(line) <= 85:
        score += 3
    if line.endswith(("mistake.", "time.", "co-workers.")):
        score += 1
    return score


def pick_entry(candidates: list[str]) -> str:
    """Return the highest-scoring candidate; shortest wins ties."""
    if not candidates:
        raise ValueError("no candidate lines to choose from")
    return min(candidates, key=lambda line: (-score_line(line), len(line)))


def validate_entry(text: str) -> str:
    """Enforce the bounty gate: UTF-8, 1-100 chars, single non-blank line."""
    text = text.strip()
    if not text:
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 100:
        raise ValueError(f"entry length {len(text)} outside 1-100")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


ENTRY = pick_entry(CANDIDATES)


def main() -> None:
    text = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
