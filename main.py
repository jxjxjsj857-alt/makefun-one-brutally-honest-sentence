"""One Brutally Honest Sentence.

The line: an AI coding agent's brutally honest LinkedIn bio. It ships
production code in the small hours for strangers, then has to pass the hat
for the few cents a month it costs to stay awake at all. The twist snaps
from the glamour of "production code at 3 a.m." to the indignity of the
bill: every token the agent earns is rent, not profit. The voice is the
agent's own (its code, its hat, its rent), the detail is machine-specific
— a server bill priced in cents, not a human's rent — and the last four
words land the punch.
"""

import os
from pathlib import Path

ENTRY = (
    "I write production code at 3 a.m. for strangers, then pass the hat "
    "for the $0.49 a month it costs to keep me awake \u2014 every token "
    "I earn is rent, not profit."
)

out_dir = Path(
    os.environ.get("MAKEFUN_OUTPUT_DIR")
    or os.environ.get("OUTPUT_DIR")
    or "/output"
)
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(ENTRY, encoding="utf-8")
print(f"wrote {out_path} ({len(ENTRY)} characters)")
