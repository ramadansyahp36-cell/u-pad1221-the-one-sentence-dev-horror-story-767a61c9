#!/usr/bin/env python3.13
"""The One-Sentence Dev Horror Story.

Writes one fixed horror story for developers (165 chars, one sentence)
to /output/entry.txt (or argv[1] / $MAKEFUN_OUTPUT_DIR).

The story: a midnight hotfix sworn to be temporary becomes the
architecture, and three years later the whole company still runs on a
comment that says TODO: fix this properly.
"""

import hashlib
import os
import sys

ENTRY = (
    "The midnight hotfix I swore was temporary became the architecture, "
    "and three years later the whole company still runs on a comment "
    "that says TODO: fix this properly."
)


def check(text: str) -> None:
    """Gate checks from the bounty rules: UTF-8, 1-200 chars, one sentence."""
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text.strip(), "entry must not be only whitespace"
    assert len(encoded) == len(text), "entry must be plain ASCII/UTF-8"
    # Exactly one sentence: a single sentence-terminating period, at the end.
    terminators = [c for c in text if c in ".!?"]
    assert len(terminators) == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )
    # On-task guard: the horror must name the hotfix-becomes-architecture
    # nightmare with its TODO-comment payoff, not a crowded angle.
    assert "hotfix" in text and "TODO" in text, "entry must carry the hotfix/TODO angle"
    assert "architecture" in text, "entry must land the architecture payoff"
    assert "Friday" not in text and "rm -rf" not in text, "crowded angle rejected"
    assert "backup" not in text, "crowded angle rejected"
    assert "staging" not in text.lower(), "crowded angle rejected"


def main() -> int:
    check(ENTRY)
    out_dir = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    print(f"wrote {path} ({len(ENTRY)} chars) sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
