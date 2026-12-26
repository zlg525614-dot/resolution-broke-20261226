"""Broken resolution one-liner entry: write the final line to disk."""

import os

ENTRY = "I vowed to stop people-pleasing, so when the barista handed me Greg's oat matcha, I thanked her, drank it, and briefly considered legally becoming Greg."
OUTPUT_FILE = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
