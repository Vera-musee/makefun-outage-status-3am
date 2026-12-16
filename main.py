#!/usr/bin/env python3
"""outage-status-3am — one-line entry."""
import os
from pathlib import Path
LINE = "We're down, we're caffeinated, and the fix is already being typed by someone who also wants to go back to bed."
# Gate: exactly one non-empty line, within the limit, no stray padding.
assert 0 < len(LINE) <= 140 and "\n" not in LINE
assert LINE == LINE.strip() and LINE.endswith(".")
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
