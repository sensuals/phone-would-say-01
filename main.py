"""The funniest thing your phone would say if it could talk.

The phone is the only witness to both halves of the exchange:
the nine-second smile the owner gives the screen, and the single
letter he actually sends. The phone keeps the real reaction and
hands over the edited one. The entry is one line in the phone's
own voice: a scene only the screen can see, then the split.
"""

import os

ENTRY = (
    "You read his text and smiled for nine seconds. "
    "Then you typed 'k.' I got the smile. He got the k."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
