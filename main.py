# SPDX-License-Identifier: MIT
"""The Funniest Excuse for Being Late — one-line entry.

Writes a single excuse (125 characters, inside the 1-140 gate) to
/output/entry.txt when that directory exists, otherwise to ./output/entry.txt
so the program can also be run and inspected locally. The joke: the whole
morning worked perfectly — in a dream — and reality starts at 8:40.
"""

import os

LINE = (
    "Sorry — in my dream I snoozed the alarm, showered, caught the 7:10 "
    "and arrived early. Then real me woke up at 8:40, betrayed."
)


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
