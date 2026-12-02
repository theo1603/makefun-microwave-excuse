#!/usr/bin/env python3
"""The Microwave's Best Excuse: one line, 280 characters or fewer.

Writes one original deadpan excuse from a microwave that stopped
heating the food but kept spinning to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).
Python 3.13 standard library only; no network, no randomness.

Draft line: the microwave did everything visible — spun the plate,
beeped on time, even warmed the handle — and blames the heat itself,
which called in sick, leaving the microwave to do the cardio. The
joke is the split of labour: the part you can see worked perfectly,
the part you can't quietly quit.

Revision 2: the handle detail was the wrong specific — nobody checks
the handle, and it let the actual failure (cold food) go unstated.
Rewrote around the cold spot itself: the soup spun for two minutes
and its middle stayed ice cold, which is the exact thing a microwave
is caught doing, and the excuse now lands harder because the
microwave admits the evidence before blaming the heat. Kept the
cardio punchline but tightened it to "left me doing the cardio" —
the heat didn't just call in sick, it abandoned its co-worker
mid-shift. One sentence, first-person microwave, concrete kitchen
detail on the first read.
"""

import os

LINE = (
    "I spun your soup for two minutes, beeped like I meant it, and the "
    "middle stayed ice cold — the heat called in sick and left me doing "
    "the cardio."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} characters"
    assert "\n" not in text, "entry must be one line"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
