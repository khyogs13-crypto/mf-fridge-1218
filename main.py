"""One Line: The Fridge at Midnight.

Construction of the line:
- The fridge itself narrates in first person ("I'm the fridge"), so the
  midnight scene is told by its only awake witness.
- A named person (Dimas) and two exact times (12:03, then 12:09) ground it.
- Escalation / outbid beat: the first visit is innocent (water); six
  minutes later he returns with a fork and lower standards, which
  quietly admits defeat without naming what he is about to eat.
- Deadpan final beat of four words ("The leftovers saw everything") lets
  the contents deliver the verdict instead of explaining the joke.
"""

import os

LINE = (
    "I'm the fridge: at 12:03 Dimas opens me for water; "
    "at 12:09 he's back with a fork and lower standards. "
    "The leftovers saw everything."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    words = LINE.split()
    assert 15 <= len(words) <= 30, len(words)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
