"""Write the loading screen tip for the make.fun bounty.

The program emits exactly one sentence (21 words, well under the
160-character gate) to /output/entry.txt, creating the directory
when it is missing.
"""

import os

LINE = (
    "Tip: clear the laundry off the chair today, or it evolves "
    "into a wardrobe that only holds clothes you almost wore."
)

MAX_CHARS = 160
MAX_WORDS = 25


def validate(line: str) -> None:
    """Fail loudly if the tip ever drifts outside the bounty gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"tip is {len(line)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in line:
        raise ValueError("tip must stay a single line")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"tip is {len(line.split())} words, gate is <={MAX_WORDS}")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
