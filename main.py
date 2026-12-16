"""The Printer's Defence.

Writes the office printer's one-line excuse to /output/entry.txt.
Deterministic, standard library only.
"""

import os

LINE = (
    "In my defence, I jammed five minutes before your deadline because "
    "FINAL_v9_REALLY_FINAL was the ninth lie you had asked me to print today."
)


def main() -> None:
    # Gate: one line, 1-200 characters, not only white space.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
