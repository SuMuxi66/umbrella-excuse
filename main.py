"""Entry for the make.fun bounty "The Funniest One-Line Excuse Your Umbrella
Gave for Vanishing in the Rain".

Writes one line -- the umbrella's own excuse -- to /output/entry.txt.
Standard library only.
"""

import os

LINE = (
    "You lent me to your cousin in 2019 and never asked again, "
    "so I've been in witness protection ever since."
)


def main() -> None:
    # The gate reads UTF-8 text of 1-280 characters; keep the line exact.
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
