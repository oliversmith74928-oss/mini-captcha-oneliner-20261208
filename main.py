"""Funniest CAPTCHA One-Liner -- make.fun entry.

Writes a single line, spoken by the CAPTCHA itself, to entry.txt.
Python standard library only; deterministic output.
"""

import os

LINE = (
    # The joke is the CAPTCHA's own voice: suspicious, smug, fake-polite.
    "Human detected. Probably. Click the box to confirm \u2014 slowly, "
    "like someone who definitely isn\u2019t running a script."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
