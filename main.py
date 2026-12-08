#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line."""

import os
from pathlib import Path

ENTRY = (
    "Log 214, 02:47: He asked me to make him sound like the person he "
    "meant to be, so I keep his unsent drafts — the apologies, resignations, "
    "and confessions — as his only honest biography."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be between 1 and 280 characters")
    if text != text.strip() or "  " in text or "\t" in text:
        raise ValueError("entry must have no surrounding or doubled whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    if sum(text.count(mark) for mark in ".!?") != 1:
        raise ValueError("entry must be exactly one sentence")


def output_path() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    validate(ENTRY)
    payload = ENTRY + "\n"
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(payload, encoding="utf-8")
    beside = Path(__file__).resolve().parent / "entry.txt"
    if beside != target:
        beside.write_text(payload, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
