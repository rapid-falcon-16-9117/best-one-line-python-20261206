"""Write the competition entry: one line of Python to entry.txt.

The entry line computes the exact probability that two people in a room
of 23 share a birthday -- the classic birthday paradox -- with no
simulation, just math.prod over the 23 no-match fractions.
"""

import os

LINE = "import math;print(1-math.prod((365-i)/365 for i in range(23)))"

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    # Self-check: the line must compile, fit the 1-500 char gate, and be
    # exactly what landed in entry.txt.
    compile(LINE, "entry", "exec")
    assert 1 <= len(LINE) <= 500, "line outside the 1-500 character gate"
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == LINE, "entry.txt does not match the line"


if __name__ == "__main__":
    main()
