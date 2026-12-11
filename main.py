#!/usr/bin/env python3
"""Write the 3-ingredient recipe line to /output/entry.txt."""

import os

LINE = (
    "Chicken thighs seared skin-down in a ripping-hot dry pan 12 min "
    "untouched, baste in foaming brown butter, squeeze lemon off-heat: "
    "crackling skin, glossy jus."
)


def main() -> None:
    line = LINE.strip()
    if not line:
        raise ValueError("entry line is blank")
    if any(ch in line for ch in "\n\r\t"):
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(line.encode("utf-8"))


if __name__ == "__main__":
    main()
