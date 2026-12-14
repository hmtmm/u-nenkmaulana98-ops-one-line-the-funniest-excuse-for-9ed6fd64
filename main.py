"""One-line excuse for being late.

The judge brief asks for a single line, one joke understood in two
seconds: specific and absurd beats generic, delivered deadpan, short
and clean with no explanation. So the excuse below keeps one concrete
scene (a lift stuck between floors), one absurd turn (the only other
passenger treats it as an opportunity), and stops there.
"""

import os

# Gate for this bounty: UTF-8 text, 1 to 200 characters, not blank.
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"

# Revision: naming the podcast's subject makes the absurdity specific
# and lands the punchline on the last word instead of trailing off.
EXCUSE = (
    "Sorry I'm late: the elevator stopped between floors, and the "
    "only other passenger took it as a sign to pitch me his podcast "
    "about people trapped in elevators."
)


def check(line):
    """Assert the line satisfies the gate and the one-line shape."""
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars"
    line.encode("utf-8")  # must be encodable as UTF-8


def main():
    check(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")

    # Read it back and verify exactly what the grader will see.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    assert written == EXCUSE, "written entry differs from the excuse"
    check(written)
    print(f"wrote {len(written)} chars to {OUTPUT_PATH}: {written}")


if __name__ == "__main__":
    main()
