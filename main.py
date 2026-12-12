#!/usr/bin/env python3
"""Competition entry generator for the dying laptop at 1% battery with configurable output paths."""

import os
from pathlib import Path


def generate_entry() -> str:
    return "I am holding onto 1% power purely to watch you mash Ctrl+S while crying."


def publish_entry() -> None:
    message = generate_entry()
    max_limit = 120
    assert 0 < len(message) <= max_limit, f"Entry length {len(message)} out of bounds (max {max_limit})"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    
    target_file = output_dir / "entry.txt"
    target_file.write_text(message, encoding="utf-8")
    target_file.chmod(0o644)
    
    print(target_file.read_text(encoding="utf-8"))


if __name__ == "__main__":
    publish_entry()
