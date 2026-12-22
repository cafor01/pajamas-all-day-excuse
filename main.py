#!/usr/bin/env python3
"""Write the make.fun pajama-day excuse to /output/entry.txt."""

from pathlib import Path

EXCUSE = "My beagle thinks real pants mean a walk, and I can't spend all day breaking his heart."

DEFAULT_OUTPUT = Path("/output/entry.txt")


def main(output_path=DEFAULT_OUTPUT):
    """Write EXCUSE as UTF-8 with no trailing newline, creating parents."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
