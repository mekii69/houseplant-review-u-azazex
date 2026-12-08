"""Write the houseplant's one-line review to /output/entry.txt.

The output must be exactly one line (145 characters, no trailing
newline) so the judge reads a single review line, deterministically.
"""

import os

LINE = "Performance review of my human: waters me like an apology, parks me in the dark, tells guests I'm thriving; I'm dropping leaves just to be heard."
OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
