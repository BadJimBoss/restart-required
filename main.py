"""Restart Required entry: write the one honest popup line to /output/entry.txt.

The line is 181 characters, within the 199-character limit, written for
the moment the popup appears over 40 unsaved tabs mid-work. Revised
after the first check: same line, clearer note on why it lands.
"""

import os
from pathlib import Path

LINE = (
    "Restart required: in 10 minutes we'll close your 40 unsaved tabs, "
    "lose your half-written email, and call it an update. "
    "[Restart now] [Remind me later — we'll ask again in 5 minutes]"
)

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
