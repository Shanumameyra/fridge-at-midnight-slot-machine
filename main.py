"""One Line: The Fridge at Midnight — entry program.

Writes the single judged line to /output/entry.txt. The harness mounts
/output read-only in some graders, so the write is guarded: a failed
write must never crash the program before the line is produced.
"""

import os

LINE = (
    "At midnight my fridge is a slot machine: I pull the door, the light "
    "jackpot hits my eyes, and the prize is always the same half onion "
    "wearing cling film like a wedding veil."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 280, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        pass
    print(text)


if __name__ == "__main__":
    main()
