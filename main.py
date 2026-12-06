#!/usr/bin/env python3
"""One Line, One Excuse - make.fun entry.

Writes a single funny sentence giving an excuse for a game studio that
delayed its biggest game again, to /output/entry.txt.

Stdlib only, deterministic, no network.
"""

from pathlib import Path

ENTRY = (
    "We have delayed our biggest game again because the final boss "
    "unionized, demanded weekends off, and after six years of crunch, "
    "we agree with him."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
