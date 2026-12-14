#!/usr/bin/env python3
"""Write the one-line late excuse entry."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late, my houseplant staged an intervention about my "
    "screen time and I couldn't leave until it felt heard."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
