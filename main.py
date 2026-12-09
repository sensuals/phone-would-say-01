"""The funniest thing your phone would say if it could talk.

The phone keeps the score nobody else can see: nine snoozes every
morning. So it quietly retaliates in kind, waking its owner nine
minutes early, and lets him believe the morning is going his way.
The entry is one line in the phone's own voice: a measured
complaint, a measured revenge, and a payoff that lands last.
"""

import os

ENTRY = (
    "You snooze me nine times every morning, so I started lying and "
    "waking you nine minutes early. You think you're winning."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
