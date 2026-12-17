#!/usr/bin/env python3
"""Generate the deterministic Make Fun burnt-rice rescue entry."""

from __future__ import annotations

import hashlib
import os
from pathlib import Path

SLUG = "u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea"
GATE = 600
TARGET_MIN = 430
TARGET_MAX = 560

ENTRY = (
    "1. Turn off the heat and leave the pot uncovered for 5 minutes so steam escapes; "
    "keep a 2 cm buffer of pale rice above the scorch.\n"
    "2. Lift the saved top layer with a wide spoon onto a cold tray, spread it thin, "
    "and pick out dark, crispy bits with damp chopsticks; put vinegar, onion, or lemon "
    "in a separate bowl beside it, never in the rice.\n"
    "3. If the smell remains, loosely cover and re-steam briefly over hot water, without "
    "adding water to the grains, then serve immediately.\n"
)


def main() -> None:
    lines = ENTRY.splitlines()
    assert len(lines) == 3, f"expected exactly 3 lines, got {len(lines)}"
    assert all(line.startswith(f"{index}. ") for index, line in enumerate(lines, 1))
    assert all(line for line in lines), "steps must not be empty"
    assert len(ENTRY) <= GATE, f"entry exceeds gate: {len(ENTRY)} > {GATE}"
    assert TARGET_MIN <= len(ENTRY) <= TARGET_MAX, (
        f"entry outside target band: {len(ENTRY)} not in {TARGET_MIN}-{TARGET_MAX}"
    )

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")

    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    words = len(ENTRY.split())
    print(f"slug={SLUG}")
    print(f"chars={len(ENTRY)} words={words} sha256={digest}")
    print(f"wrote={output_path}")


if __name__ == "__main__":
    main()
