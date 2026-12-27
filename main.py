#!/usr/bin/env python3
"""Witness Protection Inbox, one line.

Writes a single one-line excuse for a late reply to entry.txt in the
output directory. The line is fixed, so every run is deterministic.
"""

import os
from pathlib import Path

# One line, comfortably inside the 160-character cap: a specific,
# everyday procrastination ritual with a twist at the tail.
LINE = (
    "Sorry \u2014 I filed your message under 'reply properly later,' "
    "which in my inbox is basically witness protection."
)


def output_dir() -> Path:
    """Return the grader output directory, falling back to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    )
    return Path(configured) if configured else Path("/output")


def main() -> None:
    """Write the excuse line to entry.txt and echo it to stdout."""
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
