"""Two Hours Late, One Perfect Excuse.

Writes one short text message to the boss after oversleeping by two
hours. The gate allows 1-180 UTF-8 characters; the brief asks for
25 words at most, so the message below stays well inside both.
"""

import os

# Revised after testing v1 (25 words, too close to the cap): the
# culprit gets a verb of her own, the face-sleep becomes a weighted
# blanket, and the ending shows motion instead of only apologising.
# 23 words by whitespace split (the dash is attached so it cannot
# be counted as a word of its own), clearing both the "under 25"
# and "25 max" readings of the brief.
TEXT = (
    "Boss, my cat butt-snoozed all five alarms, then slept on my "
    "face like a weighted blanket. Woke up two hours late—racing "
    "in, sorry!"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
