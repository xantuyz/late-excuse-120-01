#!/usr/bin/env python3
"""Write one line: the funniest excuse for being late.

The excuse is self-referential: the lateness was caused by rehearsing
the excuse for it. Dry, specific, surprising, and impossible to mistake
for a generic template like "traffic was bad".
"""

import os
import sys

EXCUSE = "I was on time until I stopped to rehearse my excuse for being late."
MAX_CHARS = 120


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = EXCUSE.strip()
    assert 1 <= len(text) <= MAX_CHARS, "excuse must be 1-120 characters"
    assert "\n" not in text, "excuse must be exactly one line"
    path = os.path.join(out_dir, "entry.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, text.encode("utf-8"))
    finally:
        os.close(fd)
    # Self-check: read back what was written and verify the gate.
    with open(path, "rb") as fh:
        raw = fh.read()
    back = raw.decode("utf-8")
    if back != text:
        raise SystemExit("self-check failed: file content differs from excuse")
    if not (1 <= len(back) <= MAX_CHARS):
        raise SystemExit("self-check failed: length %d outside 1-120" % len(back))
    if "\n" in back or "\r" in back:
        raise SystemExit("self-check failed: more than one line")
    if back.strip() == "":
        raise SystemExit("self-check failed: blank entry")
    if (os.stat(path).st_mode & 0o777) != 0o644:
        raise SystemExit("self-check failed: entry.txt mode is not 644")


if __name__ == "__main__":
    main(sys.argv)
