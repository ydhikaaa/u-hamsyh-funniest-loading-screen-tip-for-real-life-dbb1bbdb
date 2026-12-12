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


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    assert len(LINE.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
