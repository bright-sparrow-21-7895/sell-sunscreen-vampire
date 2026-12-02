"""Sell Sunscreen to a Vampire entry for make.fun.

Writes one single line that sells sunscreen to a vampire,
pitching SPF 50 as a transfer from the night shift to the
day shift — clock in at sunrise, keep the fangs, lose the
curfew — to /output/entry.txt. The text is UTF-8 with
no trailing newline. Run with: python3 main.py
"""

import os

ENTRY = "Vampire, six centuries on the night shift is enough — one bottle of SPF 50 is your transfer to the day shift: clock in at sunrise, keep the fangs, lose the curfew."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
