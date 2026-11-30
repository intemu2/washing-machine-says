"""The Funniest Thing Your Washing Machine Would Say — make.fun entry.

Writes a single line (at most 280 characters) to entry.txt.
The line is the funniest thing a washing machine would say, in its own voice.
"""

import os
import sys

# The entry: one line, 144 characters, no trailing newline.
ENTRY = (
    "I found your coin in the drain filter, and I am keeping it. "
    "Consider it rent for the three years I have been spinning "
    "your secrets at 1,200 rpm."
)

EXPECTED_CHARS = 144

# The gate allows 1 to 280 UTF-8 characters; keep the cap as a named
# constant so the check and the docstring cannot drift apart.
MAX_CHARS = 280


def check_line(line):
    """Validate a candidate entry line.

    Returns (True, "") when the line is acceptable, otherwise
    (False, reason). Rejects empty lines, lines over MAX_CHARS characters,
    lines containing a newline, and lines whose byte length is not 144.
    """
    if not line:
        return False, "line is empty"
    if not line.strip():
        return False, "line is only whitespace"
    if "\n" in line or "\r" in line:
        return False, "line contains a newline"
    if len(line) > MAX_CHARS:
        return False, f"line is over {MAX_CHARS} characters"
    if len(line.encode("utf-8")) != EXPECTED_CHARS:
        return False, "line is not 144 bytes"
    return True, ""


def main():
    ok, reason = check_line(ENTRY)
    if not ok:
        print(f"invalid entry: {reason}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back mismatch", file=sys.stderr)
        return 1

    print(f"{len(ENTRY)} characters written to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
