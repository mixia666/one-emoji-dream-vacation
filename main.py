#!/usr/bin/env python3
"""One Emoji, One Dream Vacation — entry program (program/v1).

Writes exactly one emoji, and nothing else, to /output/entry.txt:
UTF-8, no trailing newline, file mode 0644. The gate accepts
1-8 characters of UTF-8 text that is not only whitespace.
"""

import os
import stat

ENTRY = "🏝️"  # desert island — the whole dream vacation in one emoji: beach, palm and escape
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
