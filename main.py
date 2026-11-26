"""Self-checkout entry: one funny line in the voice of a judgmental
self-checkout machine.

Reads the remark from entry.txt next to this file, validates it against
the competition caps (a single line, 1-200 characters, not only
whitespace), writes it to /output/entry.txt for the grader, and prints it.
"""

from pathlib import Path

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")


def _validate_line(line):
    """Check one remark against the competition caps; return it unchanged."""
    if not line:
        raise SystemExit("entry.txt is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars, over the 200 limit")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    return line


def _write_output(line):
    """Write the validated line to /output/entry.txt and confirm it stuck."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    if OUTPUT_PATH.read_text(encoding="utf-8") != line:
        raise SystemExit("/output/entry.txt did not round-trip")


def main():
    entry_path = Path(__file__).with_name("entry.txt")
    line = _validate_line(entry_path.read_text(encoding="utf-8").strip())
    _write_output(line)
    print(line)


if __name__ == "__main__":
    main()
