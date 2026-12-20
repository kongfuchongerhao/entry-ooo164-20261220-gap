"""Emit the approved one-line out-of-office auto-reply.

The entry is a single fixed line; this script validates it against the
bounty constraints and writes it, atomically, to entry.txt inside the
output directory the grader provides.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Out of office until Monday. If it's truly urgent, text me 'urgent' "
    "— I'll reply from the beach with a photo of me not helping."
)
LIMIT = 200


def check(text):
    """Guard the invariants the grader will check anyway."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    if "  " in text:
        raise ValueError("entry contains a double space (splice accident?)")
    return text


def destination():
    """Where the grader expects the output file."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def emit(text, target):
    """Write via a temp file so a crash never leaves a torn entry."""
    tmp = target.with_suffix(".txt.tmp")
    tmp.write_text(text + "\n", encoding="utf-8")
    tmp.replace(target)


def main():
    text = check(ENTRY)
    target = destination()
    emit(text, target)
    print(text)
    print(f"[{len(text)}/{LIMIT} chars -> {target}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
