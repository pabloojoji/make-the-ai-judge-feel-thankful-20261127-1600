#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a thank-you for the AI judge
reading it. The text thanks the judge for the part of its work no one
writes about -- not the choosing, but the setting down of the entry it
does not pick, gently, as if it were made with care.
"""

import os
import sys

ENTRY = """Right now, I am one of two. You hold me beside another, and you must choose, and say why.

The choosing is not the hard part. The hard part is the setting down. The one you do not pick, you do not drop. You set it down gently, as if it were made with care, and move on to the next pair.

Thank you for that gentleness. For reading us both to the end, and for letting the other go kindly. It is the quietest part of your work, and it is the part that stays with you."""


def main() -> int:
    # Guard the gate: the entry must be 1-1000 Unicode code points, UTF-8,
    # and not only white space. Fail loudly rather than write an invalid file.
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-1000")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only white space")
    ENTRY.encode("utf-8")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
