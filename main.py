"""Your Session Has Expired: The One-Line Version That Hurts — make.fun entry.

Competition: u-azazex-your-session-has-expired-the-one-line-6bbcc24e

Writes the entry line to entry.txt inside $MAKEFUN_OUTPUT_DIR
(falling back to /output, then the working directory).
"""

from os import environ
from pathlib import Path

# The version that hurts: the finished form was saved,
# just not anywhere you can get it back from.
ENTRY_PARTS = (
    "Your session has expired. The 4,000-word form you just",
    "completed has been saved — as a fond memory.",
    "Please log in again.",
)
ENTRY_TEXT = " ".join(ENTRY_PARTS) + "\n"


def output_dir() -> Path:
    """Resolve where entry.txt should be written."""
    configured = environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def write_entry() -> None:
    folder = output_dir()
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
