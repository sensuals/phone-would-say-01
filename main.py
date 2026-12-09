"""The funniest thing your phone would say if it could talk.

At 11:58 p.m. the owner shakes the phone for his last 200 steps.
The phone has walked nowhere, and it knows the step count is a
fiction both of them maintain. The entry is one line in the
phone's own voice: a concrete scene only the phone can witness,
a deadpan confession, and a payoff that lands last.
"""

import os

ENTRY = (
    "At 11:58 p.m. he shakes me for his last 200 steps. "
    "I have walked nowhere. We are both lying to his doctor."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
