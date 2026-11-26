#!/usr/bin/env python3
"""Snooze Button Roast — one-line roast of an alarm clock ringing at 6 AM
on a Saturday. Writes the roast to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set).

The roast: the alarm clock casts itself as a hero saving the day, but the
only thing it "rescued" its owner from was the best sleep of the week —
and the final two words puncture the hero act. Fresh angle (hero complex,
not "I hate mornings"), concrete image, and the punchline pays off in the
last few words.
"""

import os
import sys

ROAST = (
    "At 6 AM on a Saturday, my alarm clock rang like it was saving the "
    "day — but the only thing it rescued me from was the best sleep I'd "
    "had all week. Some hero."
)


def main() -> int:
    text = ROAST.strip()
    if not text:
        print("error: roast is empty", file=sys.stderr)
        return 1
    if len(text) > 200:
        print(f"error: roast is {len(text)} chars, over the 200 limit",
              file=sys.stderr)
        return 1
    if "\n" in text:
        print("error: roast must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
