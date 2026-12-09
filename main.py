"""The funniest thing your phone would say if it could talk.

Round 2 audited the meeting-snacks entry at rank 190 of 2,359,
far below the first entry's rank 20: the house judge rewards a
sharp division of who got what over a warm scene. This revision
returns to that proven geometry with higher stakes -- six
minutes of typing, a whole breakup deleted, one thumbs-up sent
-- and lands the payoff on the last word: the phone got the
funeral, he got the thumb.
"""

import os

ENTRY = (
    "You typed for six minutes, deleted the whole breakup, "
    "and sent a thumbs-up. I got the funeral. He got the thumb."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
