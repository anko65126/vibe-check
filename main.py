#!/usr/bin/env python3
"""Write the Vibe Check entry: one line naming the vibe of my codebase."""
import os

LINE = (
    "My codebase has the vibe of a flatshare where twelve housemates renamed "
    "the Wi-Fi, hid the password in separate drawers, and left a note saying "
    "the door only opens if you knock twice and mean it."
)


def main():
    if not 1 <= len(LINE) <= 199:
        raise SystemExit("entry line must be 1 to 199 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
