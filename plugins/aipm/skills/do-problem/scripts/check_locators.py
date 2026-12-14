#!/usr/bin/env python3
"""check_locators.py — find phrases without a valid locator in an improvement or template text.

Usage: check_locators.py <text.md> <source-dir>
       check_locators.py --self-test

A locator has the form [file:line] or [file:line–line], for example
[source.md:47] or [sources/meeting-notes.md:3–5]. The file path is relative to
<source-dir>. Several locators in one bracket are separated by «;».

Every phrase must have a locator, except:
- a phrase with «нужно от PM»;
- a heading (#), a horizontal rule, a table header or separator row, an empty line;
- an HTML comment.
A phrase is a sentence of a prose line, or a whole table row.
A locator is bad when its file does not exist or its line is out of range.

Output: one line per finding (NOLOC or BADLOC), then «FINDINGS N». Exit code: 0 if N = 0, else 1.
This checks the form of locators, not that the source says the same thing.
"""
import os
import re
import sys

ONE = re.compile(r"([^\[\];]+?):(\d+)(?:[–-](\d+))?$")
SKIP = re.compile(r"^(#|---+$|\|[\s:|-]+\|$|<!--)")
SENT = re.compile(r"(?<=[.!?…])\s+(?=[^\s\[])")


def locators(text):
    """Yield (file, start, end) for every locator in text."""
    for m in re.finditer(r"\[([^\[\]]+)\]", text):
        for part in m.group(1).split(";"):
            one = ONE.match(part.strip())
            if one:
                start = int(one.group(2))
                yield one.group(1).strip(), start, int(one.group(3) or start)


def phrases(text):
    """Yield (line number, phrase) that need a locator."""
    lines = [l.strip() for l in text.splitlines()] + [""]
    for n, line in enumerate(lines[:-1], 1):
        if not line or SKIP.match(line):
            continue
        if line.startswith("|"):
            if SKIP.match(lines[n]):  # header row: the next line is the separator
                continue
            yield n, line
            continue
        parts = SENT.split(re.sub(r"^(\d+[.)]|[-*])\s+", "", line))  # «1. » is a list marker, not a sentence end
        for i, p in enumerate(parts):
            # a fragment that is only locators belongs to the phrase before it
            if i and re.fullmatch(r"(\[[^\[\]]+\]\s*)+[.,;]?", p):
                continue
            if i + 1 < len(parts) and re.fullmatch(r"(\[[^\[\]]+\]\s*)+[.,;]?", parts[i + 1]):
                p = p + " " + parts[i + 1]
            yield n, p


def check(text, source_dir):
    lengths = {}
    findings = []
    for n, p in phrases(text):
        if "нужно от PM" in p:
            continue
        locs = list(locators(p))
        if not locs:
            findings.append(f"NOLOC {n}: {p[:160]}")
            continue
        for f, start, end in locs:
            path = os.path.join(source_dir, f)
            if f not in lengths:
                lengths[f] = (sum(1 for _ in open(path, encoding="utf-8")) if os.path.isfile(path) else -1)
            if lengths[f] < 0 or not 1 <= start <= end <= lengths[f]:
                findings.append(f"BADLOC {n}: [{f}:{start}–{end}] — нет файла или строки; {p[:120]}")
    return findings


def self_test():
    import tempfile
    d = tempfile.mkdtemp()
    open(os.path.join(d, "source.md"), "w", encoding="utf-8").write("a\nb\nc\n")
    os.makedirs(os.path.join(d, "sources"))
    open(os.path.join(d, "sources", "x.md"), "w", encoding="utf-8").write("x\n")
    text = "\n".join([
        "# Заголовок",
        "<!-- Template comment -->",
        "Факт с локатором [source.md:2]. Второй факт без локатора.",
        "Факт с диапазоном [source.md:1–3; sources/x.md:1].",
        "1. Пункт списка с локатором [source.md:1].",
        "Факт, а локатор отдельным предложением. [source.md:3]",
        "Порог 10% — нужно от PM: порог отбора.",
        "Плохая строка [source.md:9].",
        "Плохой файл [nope.md:1].",
        "| ID | Наблюдение |",
        "|---|---|",
        "| S-1 | факт [source.md:1] |",
        "| S-2 | факт без локатора |",
    ])
    f = check(text, d)
    assert [x.split(":")[0] for x in f] == ["NOLOC 3", "BADLOC 8", "BADLOC 9", "NOLOC 13"], f
    assert "Второй факт" in f[0], f
    print("self-test OK")


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        self_test()
        sys.exit(0)
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    found = check(open(sys.argv[1], encoding="utf-8").read(), sys.argv[2])
    print("\n".join(found))
    print(f"FINDINGS {len(found)}")
    sys.exit(1 if found else 0)
