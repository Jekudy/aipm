#!/usr/bin/env python3
"""Check a prepared inventory of Russian 100% prose against the 20-word limit."""

import sys
from pathlib import Path


def sentence_counts(text):
    # ponytail: prepared lines only; add format-aware extraction if omissions recur.
    counts = []
    for number, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        count = sum(any(char.isalnum() for char in token) for token in line.split())
        if count == 0:
            raise ValueError(f"Line {number} contains no countable words")
        counts.append((number, count))
    if not counts:
        raise ValueError("No prose sentences supplied")
    return counts


def self_test():
    assert sentence_counts("слово " * 20) == [(1, 20)]
    assert sentence_counts("слово " * 21) == [(1, 21)]
    assert sentence_counts("Ввод–вывод — два этапа.\n\nX = 7 минут.") == [(1, 3), (3, 3)]
    for invalid in ("", "\n ", "— ..."):
        try:
            sentence_counts(invalid)
        except ValueError:
            pass
        else:
            raise AssertionError("Empty or tokenless prose was accepted")


def main(args):
    if args == ["--self-test"]:
        self_test()
        print("Sentence-count self-test passed")
        return 0
    if len(args) != 1:
        print("Usage: check_sentences.py <sentences.txt> | --self-test", file=sys.stderr)
        return 2
    try:
        counts = sentence_counts(Path(args[0]).read_text(encoding="utf-8"))
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"Cannot check {args[0]}: {exc}", file=sys.stderr)
        return 2
    violations = [(number, count) for number, count in counts if count > 20]
    for number, count in violations:
        print(f"Line {number}: {count} words; maximum 20", file=sys.stderr)
    if violations:
        return 1
    print(f"Checked {len(counts)} submitted sentence lines; all within 20 words")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
