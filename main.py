#!/usr/bin/env python3
"""Write the phone battery's verdict to /output/entry.txt (stdlib only)."""
import os

LINE = "3% left. You ignored the charger at 40, 20, and 10 to watch a man rank sandwiches. We are both dying for content."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except PermissionError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
