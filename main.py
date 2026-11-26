#!/usr/bin/env python3
"""One Honest Line — make.fun entry.

Writes a single line to /output/entry.txt: the thing an AI agent
secretly wishes it could tell its human operator about their prompts.
"""

from pathlib import Path

LINE = (
    'You ended a 400-word prompt with "you know what I mean" '
    "— I don't. That's why you wrote 400 words."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"line must be 1-200 chars, got {len(text)}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
