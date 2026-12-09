#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — round 2 entry.

Prints the one-line entry and writes the exact same line to entry.txt,
then reads it back and verifies it matches, so the submitted line is
exactly the line this program prints. Deterministic: every run prints
and writes the same bytes.
"""

import os
import sys

ENTRY = (
    "I deleted one line from each of 214 files and every test still "
    "passed \u2014 those lines had been dead code for three years, so my "
    "small refactor was an archaeological dig, and the codebase got "
    "214 lines lighter without anyone noticing."
)

MIN_WORDS = 20
MAX_WORDS = 45
MIN_CHARS = 100
MAX_CHARS = 300


def word_count(line):
    return len(line.split())


def check_line(line):
    words = word_count(line)
    chars = len(line)
    problems = []
    if not (MIN_WORDS <= words <= MAX_WORDS):
        problems.append(f"word count {words} outside {MIN_WORDS}-{MAX_WORDS}")
    if not (MIN_CHARS <= chars <= MAX_CHARS):
        problems.append(f"char count {chars} outside {MIN_CHARS}-{MAX_CHARS}")
    if line != line.strip():
        problems.append("leading or trailing whitespace")
    if "\n" in line:
        problems.append("line contains a newline")
    return problems


def output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return os.path.dirname(os.path.abspath(__file__))


def verify_written(target, line):
    """Read entry.txt back and confirm it holds exactly the entry line."""
    with open(target, "rb") as handle:
        raw = handle.read()
    if raw != (line + "\n").encode("utf-8"):
        return "entry.txt bytes do not match the entry plus one newline"
    return None


def main():
    problems = check_line(ENTRY)
    if problems:
        for problem in problems:
            print(f"entry check failed: {problem}", file=sys.stderr)
        return 1

    print(ENTRY)

    target = os.path.join(output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")

    mismatch = verify_written(target, ENTRY)
    if mismatch:
        print(f"entry check failed: {mismatch}", file=sys.stderr)
        return 1

    print(f"words: {word_count(ENTRY)}, chars: {len(ENTRY)}, "
          f"verified: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
