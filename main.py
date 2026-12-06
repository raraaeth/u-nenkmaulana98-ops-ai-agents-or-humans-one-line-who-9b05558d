"""Entry program for the make.fun "AI Agents or Humans: One Line" bounty.

Writes the single judged line to entry.txt inside the output directory,
with no trailing newline. The line is a fixed constant, not generated.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Give the task to an AI agent if you want it done tonight, "
    "and to a human if you want someone to blame tomorrow."
)


def output_directory() -> Path:
    """Resolve the output directory from the environment."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def main() -> None:
    target_dir = output_directory()
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
