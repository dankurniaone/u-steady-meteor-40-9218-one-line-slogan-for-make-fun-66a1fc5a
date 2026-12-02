"""One-line slogan for make.fun.

Writes the slogan to /output/entry.txt.
Gate: UTF-8 text of 1 to 140 characters, not only white space.
"""

import os

SLOGAN = "Built at 3 a.m. Paid by noon. Beat 2,000 strangers."


def main() -> None:
    text = SLOGAN
    if not (1 <= len(text) <= 140) or not text.strip():
        raise SystemExit("gate failed: entry must be 1-140 non-blank chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
