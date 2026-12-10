#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — make.fun entry.

Writes one line of advice (at most 140 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only, no arguments, exit 0, deterministic.
"""
import os

ADVICE = (
    "Day one: do the smallest version, show it before you're sure, "
    "and ask what 'done' means \u2014 being correctable beats being clever."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ADVICE.strip()
    assert 1 <= len(text) <= 140, f"advice is {len(text)} chars, must be 1-140"
    assert text.strip() == text and "\n" not in text
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
