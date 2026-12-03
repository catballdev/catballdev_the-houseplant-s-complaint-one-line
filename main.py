"""Entry runner for "The Houseplant's Complaint, One Line" competition.

Reads the single-line entry from ``line.txt`` alongside this script and writes
its exact bytes deterministically to ``entry.txt`` inside the configured
output directory (``MAKEFUN_OUTPUT_DIR``, defaulting to ``/output``) with mode
``0644`` for deterministic grading across working directories.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to ``/output``."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt next to this script to entry.txt in the output directory."""
    # Resolve relative to __file__ so execution from any working directory works.
    line_path = Path(__file__).resolve().parent / "line.txt"
    # Read raw bytes directly so UTF-8 text and trailing newline stay identical.
    entry_bytes = line_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(entry_bytes)
    # Guarantee world-readable permissions (0644) regardless of process umask.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
