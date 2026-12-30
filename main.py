#!/usr/bin/env python3
"""One-sentence excuse from the bus itself.

The bus rolled right past a waiting rider's wave. Its excuse:
all 38 aboard saw the wave, and stopping would have ruined
the passengers' only moment of teamwork all week. Standard
library only, no
network, deterministic output.
"""

import os
from pathlib import Path


def build_entry() -> str:
    """Return the single-sentence excuse, spoken by the bus."""
    opening = "All 38 of us saw you wave,"
    middle = "and stopping would have ruined"
    ending = "my passengers' only moment of teamwork all week."
    return f"{opening} {middle} {ending}"


def check_entry(entry: str) -> None:
    """Fail loudly if the entry breaks the one-sentence gate."""
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(entry)}")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if not entry.strip():
        raise ValueError("entry must not be only white space")


def output_dir() -> Path:
    """Directory the harness collects entry.txt from."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    entry = build_entry()
    check_entry(entry)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
