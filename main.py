#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes one line to /output/entry.txt: the funniest one-line excuse an
alarm clock gives for letting its owner sleep in. Gate: UTF-8, 1-100
characters, not only whitespace, single line.
"""

import os

ENTRY = "I rang. You said 'five more minutes.' I believed you. Rookie mistake."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 100, f"entry length {len(text)} outside 1-100"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
