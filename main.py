"""The Fridge Texts at 3AM.

A make.fun entry by @liu-ruofan. Writes one line to /output/entry.txt:
the text message a fridge sends its owner at 3am.
"""

import os
import sys

# The text is built from the soup's tenure and its new legal status.
TENURE = "the soup has been here nine days. "
STATUS = "it's not leftovers anymore, it's a tenant, "
DEMAND = "and it wants a lease."
LINE = TENURE + STATUS + DEMAND

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def build_line() -> str:
    line = LINE.strip()
    if not line:
        raise ValueError("line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line must be at most {MAX_CHARS} characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def main() -> None:
    if "--check" in sys.argv[1:]:
        line = build_line()
        print(f"{len(line)} characters: {line}")
        return
    line = build_line()
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
