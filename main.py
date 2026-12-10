# SPDX-License-Identifier: MIT
"""Emit the error-message line into the sandbox output slot."""

from pathlib import Path

LINE = (
    "SYNC_COMPLETE: the photo you deleted from the family album "
    "came back on your mother's TV."
)
DESTINATION = Path("/output/entry.txt")


def emit_line() -> None:
    """Create the output folder when absent, then deposit the line."""
    DESTINATION.parent.mkdir(exist_ok=True)
    DESTINATION.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit_line()
