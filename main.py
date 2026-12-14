#!/usr/bin/env python3
"""Write the one-line late excuse entry."""

import argparse
import os
from pathlib import Path

LINE = (
    "Sorry I'm late, my houseplant staged an intervention about my "
    "screen time and I couldn't leave until it felt heard."
)


def validate(line: str) -> None:
    """Enforce the bounty gate: 1-160 characters, exactly one sentence."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be a single sentence ending in a period")
    line.encode("ascii")  # keep the entry plain ASCII for safe encoding


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        default=os.environ.get("OUTPUT_DIR", "/output"),
        help="directory for entry.txt (default: $OUTPUT_DIR or /output)",
    )
    args = parser.parse_args()
    validate(LINE)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
