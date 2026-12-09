"""The funniest thing your phone would say if it could talk.

Round 1 audited the first entry at rank 20 of 1,928, in a tight
cluster of witty one-liners. This revision keeps a concrete scene
with a number, adds the second turn the neighbours lacked, and
lands the payoff on a single concrete noun: the phone sat
face-up through the whole "meeting", so it knows what the
meeting really was.
"""

import os

ENTRY = (
    "Mom called three times. You texted 'in a meeting.' "
    "I sat face-up beside you through the whole meeting. "
    "The meeting was snacks."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
