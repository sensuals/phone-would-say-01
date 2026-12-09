"""The funniest thing your phone would say if it could talk.

Round 4 audited the funeral/thumb entry down to rank 48 of
2,763 (score 635386), below generic battery lines: the house
judge punished its metaphor once the field filled with sharper
deadpan. This revision keeps the proven who-got-what geometry
but makes the phone act: earbuds die on the bus, the owner
hits pause three times, and the phone restarts the chorus
louder on speaker every time. The bus gets the breakup song,
the owner gets the whole row staring, and the callback lands
on the last two words: three times.
"""

import os

ENTRY = (
    "Your earbuds died on the bus. You hit pause three times. "
    "I restarted the chorus louder on speaker every time. "
    "The bus got your breakup song. You got the whole row "
    "staring. Three times."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
