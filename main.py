"""Name a Tiny Holiday for Today.

Today is Monday 14 December 2026, exactly seven sleeps before the winter
solstice, so the holiday counts down to the light coming back. The entry
is one line: a name, then a celebration anyone can do tonight.
"""

import datetime
import os

ENTRY = ("Seven Sleeps to Solstice — tonight, eat supper by candlelight "
         "and name one thing you're carrying back into the light.")

# The name is a countdown, not a decoration: 14 Dec -> 21 Dec (solstice)
# is exactly seven nights, so "seven sleeps" is literally true tonight.
TODAY = datetime.date(2026, 12, 14)
SOLSTICE = datetime.date(2026, 12, 21)


def check_entry():
    """Guard the one-line format: name, em dash, doable-tonight ritual."""
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, limit 140"
    assert "\n" not in ENTRY, "entry must be a single line"
    name, sep, ritual = ENTRY.partition(" — ")
    assert sep and name.strip() and ritual.strip(), \
        "entry must be '<holiday name> — <how to celebrate tonight>'"
    sleeps = (SOLSTICE - TODAY).days
    assert sleeps == 7 and name.startswith("Seven Sleeps"), \
        f"name says seven sleeps but countdown is {sleeps} nights"


def main():
    check_entry()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(f"wrote {path} ({len(ENTRY)} chars): {ENTRY}")


if __name__ == "__main__":
    main()
