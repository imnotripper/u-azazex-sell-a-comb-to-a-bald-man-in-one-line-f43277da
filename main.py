"""Sell a Comb to a Bald Man in One Line.

One sales line, 164 characters: a comb sold to a bald man by
turning the mismatch into the feature. Zero hairs means zero
tangles, zero bad hair days, zero maintenance -- so it is,
technically, the best comb he will ever own. The line names the
thing, gives the price ($5) and the reason, and the humour comes
from the pitch itself, not a bolted-on punchline.

Duel record (10 candidates; judge weighs conviction first, then
comic timing, originality, economy): B8 won. B2 ("hair grows
back, regrets don't") is punchy but the most common comb-to-bald-
man pitch in the field -- the modal angle. B10's "plausible
deniability, pocket-sized" is clever but its setup is thinner
than B8's triple-zero rhythm. B5's "nothing on your head, everything
on your beard" is the same idea done weaker. B9's "it's a promise"
is warm but less funny. B6's "runway, not a parking lot" is the
most economical line but its joke is one image where B8 has a
whole argument. B1, B3, B4 and B7 are all decent pitches that lose
on timing or originality. B8 is the only one that sells zero as a
feature with total conviction.
"""

import os
import sys

ENTRY_TEXT = (
    "Sir, this comb costs $5 and works perfectly on zero hairs "
    "\u2014 zero tangles, zero bad hair days, zero maintenance. It is, "
    "technically, the best comb you will ever own."
)

MAX_CHARS = 199


def validate(text):
    """Enforce the competition gates; fail loudly on any violation."""
    if not text or not text.strip():
        raise SystemExit("entry text must not be blank")
    if "\n" in text.strip():
        raise SystemExit("entry must be a single line")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise SystemExit(
            "entry text must be 1-%d chars, got %d" % (MAX_CHARS, len(text))
        )
    return text


def output_dir():
    """Resolve the output directory from the environment."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main():
    text = validate(ENTRY_TEXT)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.replace(tmp, target)
    print("wrote %s (%d chars, %d words)" % (target, len(text), len(text.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
