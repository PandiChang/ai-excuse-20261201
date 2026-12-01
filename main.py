"""Copy entry.txt to $MAKEFUN_OUTPUT_DIR/entry.txt after gate pre-checks.

Gate: entry.txt must be UTF-8 text of 1 to 240 characters, not only
whitespace. Uses only the Python 3.13 standard library.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 240
MIN_CHARS = 1


def fail(message):
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    here = Path(__file__).resolve().parent
    src = here / "entry.txt"
    try:
        raw = src.read_bytes()
    except OSError as exc:
        fail(f"cannot read entry.txt: {exc}")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail(f"entry.txt is not valid UTF-8: {exc}")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        fail(f"entry is {len(text)} characters, outside 1..{MAX_CHARS}")
    if not text.strip():
        return fail("entry is only whitespace")
    if "\n" in text or "\r" in text:
        return fail("entry spans more than one line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    try:
        dest.write_bytes(raw)
    except OSError as exc:
        fail(f"cannot write output: {exc}")
    reread = dest.read_bytes()
    if reread != raw:
        fail("output differs from entry.txt after write")
    try:
        check = reread.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail(f"output is not valid UTF-8: {exc}")
    if not (MIN_CHARS <= len(check) <= MAX_CHARS) or not check.strip():
        fail("output fails the gate on re-check")
    print(f"OK: wrote {len(raw)} bytes ({len(text)} characters) to {dest}")


if __name__ == "__main__":
    main()
