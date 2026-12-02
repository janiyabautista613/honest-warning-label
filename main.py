#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes one line — the warning label that should come printed on the
box of a human being — to /output/entry.txt, then reads the file back
and verifies the bytes on disk are exactly the line, so a truncated
write, wrong encoding or stray byte can never reach the judge silently.

Candidate labels drafted (pass 1):
  1. "WARNING: Contents will insist they are fine while visibly
     falling apart. Do not ask twice."
  2. "WARNING: This human will read the instructions only after
     breaking something, then blame the instructions."
  3. "WARNING: Contains a human. It will ignore the instructions,
     argue with the facts, and blame the box."  <-- picked, then
     revised in pass 2 (see below): reads exactly like a real
     warning label, three-beat escalation, and every beat is
     something everyone recognises in themselves.
  4. "WARNING: Human. Side effects include opinions, feelings, and
     unsolicited advice."
  5. "WARNING: Do not shake. Contents are already anxious enough."

Pass 2 revision of the picked line: "Contains a human" -> "Human
inside" (shorter, label-style); "ignore the instructions, argue
with the facts" -> "knows exactly what it should do, will do the
opposite" (the more painfully true observation — everyone knows the
right thing and does the other thing anyway); kept "will blame the
box" as the punchline, since the label is printed on a box.
Final: "WARNING: Human inside. It knows exactly what it should do,
will do the opposite, and will blame the box." (19 words, 105 chars.)
"""

import os
import sys

LINE = "WARNING: Human inside. It knows exactly what it should do, will do the opposite, and will blame the box."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    expected = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(expected)
    # Read-back verification: the file on disk must be exactly the line.
    with open(path, "rb") as f:
        written = f.read()
    if written != expected:
        raise SystemExit(
            "entry.txt verification failed: written bytes do not match "
            f"the line ({len(written)} bytes on disk, {len(expected)} expected)"
        )
    text = written.decode("utf-8")
    body = text[:-1] if text.endswith("\n") else text
    if not 1 <= len(body) <= 180 or not body.strip():
        raise SystemExit(
            f"entry.txt gate failed: {len(body)} characters, must be 1-180 non-blank"
        )
    if len(body.split()) > 25:
        raise SystemExit(
            f"entry.txt gate failed: {len(body.split())} words, must be at most 25"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
