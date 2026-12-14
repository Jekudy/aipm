#!/usr/bin/env python3
"""check_quotes.py — mechanical quote verification for do-problem audit runs.

Usage: check_quotes.py <run-report.md> <source.md> <checklist.md>

Every ID from checklist.md must appear in the report exactly once.
A missing or duplicated ID aborts with exit code 1 — no verdict is printed.
A skipped question must never silently become «нет».

For every answer «да» in the report table (except a conditional "If …" question
answered «условие отсутствует; проверены разделы …»), each quoted fragment (inside «...»
or "...") must appear verbatim in the source after normalization
(whitespace collapsed, markdown markup stripped). Fragments separated by
ellipsis (…, ..., ...) are checked independently.

A «да» whose quote is not found is counted as «нет» for verdict recomputation.
Prints flagged rows and the recomputed verdict: any MVP «нет» -> «Готово к решению: нет».

Exit code: 0 always; verdict line is the last output line.
"""
import re
import sys

def normalize(text):
    # Encode empty-label URLs so text normalization cannot change their identity.
    text = re.sub(r"!?\[([^\]]*)\]\(([^)]*)\)",
                  lambda m: m.group(1) if m.group(1).strip()
                  else "url" + m.group(2).encode().hex() + "endurl"
                  if m.group(2).strip() else "", text)
    text = re.sub(r"[*_~`#|]+", " ", text)
    text = re.sub(r"[«»\"'“”„]", "", text)
    text = re.sub(r"[–—−→]", "-", text)
    text = re.sub(r"[^\w\s%]", " ", text)  # punctuation -> space
    text = re.sub(r"\s+", " ", text)
    return text.strip().lower()

def fragments(cell):
    # locators: "(стр. 12)", "(с 5)", "(lines 10-20)" — keyword must be
    # followed by a digit, otherwise "(сделать меньше)" and "(с-гордостью)"
    # are eaten too
    cell = re.sub(r"\((?:стр|с|lines?|строки?)\.?\s*\d[^)]*\)", " ", cell)
    cell = cell.strip()
    if cell.startswith(("не найдено", "родитель")):
        return []
    # pair-aware: an apostrophe inside «…», "…" or “…” is part of the quote
    quoted = re.findall(r"«([^«»]+)»|“([^“”]+)”|\"([^\"]+)\"|'([^']+)'", cell)
    parts = [g for tup in quoted for g in tup if g] if quoted else [cell]
    out = []
    for p in parts:
        for frag in re.split(r"…|\.\.\.| — ", p):
            frag = normalize(frag)
            if len(frag) >= 3:  # short verbatim quotes (numbers, codes) count too
                out.append(frag)
    return out

ABSENT = "условие отсутствует"


def condition_absent(qid, quote, conditional):
    """True: a «да» without a quote is allowed, because the condition of an If-question is absent."""
    return qid in conditional and normalize(quote).startswith(ABSENT) and "проверены разделы" in quote


def parse_answer(qid, cell):
    answer = cell.lower().strip("*` ")
    if answer not in ("да", "нет", "н/п"):  # «no» must not pass as «да» or «нет»
        raise ValueError(f"{qid}: unknown answer «{cell}», expected да / нет / н/п")
    return answer

def main():
    report = open(sys.argv[1], encoding="utf-8").read()
    source = normalize(open(sys.argv[2], encoding="utf-8").read())
    cl_text = open(sys.argv[3], encoding="utf-8").read()
    expected = re.findall(r"^\| ([A-Z]+-\d+) \|", cl_text, re.M)
    assert len(expected) == len(set(expected)), "duplicate IDs in checklist"
    # declared "must not reuse a quote from" pairs: column «Не опирается на цитату из»
    # conditional questions: the question text starts with "If"
    conditional = set(re.findall(r"^\| ([A-Z]+-\d+) \| If ", cl_text, re.M))
    noquote = {}
    for cl in cl_text.splitlines():
        cc = [x.strip() for x in cl.strip().strip("|").split("|")]
        if len(cc) >= 7 and re.match(r"^[A-Z]+-\d+$", cc[0]):
            noquote[cc[0]] = cc[6] if re.match(r"^[A-Z]+-\d+$", cc[6]) else None
    seen, bad, rows, qfrags = [], [], [], {}
    dupq = []
    for line in report.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 5 or not re.match(r"^[A-Z]+-\d+$", cells[0]):
            continue
        qid, answer, quote, level = cells[0], parse_answer(qid=cells[0], cell=cells[2]), cells[3], cells[4]
        seen.append(qid)
        rows.append((qid, answer, level))
        if answer != "да" or condition_absent(qid, quote, conditional):
            continue
        frags = fragments(quote)
        qfrags[qid] = frags
        missing = [f for f in frags if f not in source]
        if missing or not frags:
            bad.append((qid, quote[:80], missing[:1]))
    for qid, frags in qfrags.items():
        other = noquote.get(qid)
        if other and other in qfrags and set(frags) & set(qfrags[other]):
            dupq.append((qid, other))
    missing = [q for q in expected if q not in seen]
    dup = [q for q in seen if seen.count(q) > 1]
    extra = [q for q in seen if q not in expected]
    if missing or dup or extra:
        print(f"INCOMPLETE: пропущены {missing or '—'} | дубли {dup or '—'} | "
              f"лишние {extra or '—'} — вердикт не выдан")
        sys.exit(1)
    for qid, other in dupq:
        print(f"DUPQUOTE {qid}: цитата совпадает с {other} — уходит в ремонтный "
              f"проход: своя цитата под «Да, если» или «нет»")
    for qid, quote, miss in bad:
        print(f"BAD {qid}: «{quote}» — не найдено дословно: {miss or ['<нет цитаты>']}")
    flagged = {b[0] for b in bad} | {d[0] for d in dupq}
    mvp_no = [qid for qid, a, lvl in rows if lvl == "MVP"
              and (a == "нет" or qid in flagged)]
    post_flagged = [qid for qid, a, lvl in rows
                    if lvl != "MVP" and (a == "нет" or qid in flagged)]
    print(f"VERDICT Готово к решению: {'нет' if mvp_no else 'да'} | "
          f"Не хватает (MVP): {', '.join(mvp_no) or '—'} | "
          f"Закрыть до масштабирования: {', '.join(post_flagged) or '—'} | "
          f"битых цитат: {len(bad)} | одинаковых цитат: {len(dupq)}")
    # self-test
    assert normalize("« Доля  заказов»") == normalize("\"доля заказов\""), "normalize"
    assert fragments('«кот»') == ["кот"], "short quote must be checked, not dropped"
    assert fragments('(сделать меньше)') == ["сделать меньше"], \
        "non-locator parenthesis must survive"
    assert fragments('«текст» (стр. 12)') == ["текст"], "locator must be stripped"
    assert fragments("'фрагмент в одинарных'") == ["фрагмент в одинарных"], \
        "single-quoted quote"
    assert fragments("«l'objet trouvé»") == ["lobjet trouvé"], \
        "apostrophe inside «…» must not split the quote"
    assert fragments('(с-гордостью)') == ["с гордостью"], \
        "hyphenated word is not a locator"
    url = "https://example.test/assets/chart.png?size=small"
    image = f'![]({url})'
    assert fragments(f'«{image}» (стр. 146)') == [normalize(image)], \
        "an image without a label must retain its URL"
    assert normalize(f'[ ]({url})') == normalize(image), \
        "a blank link label must retain its URL"
    assert not fragments('«![]( )»'), "an empty destination is not a quoted locator"
    for changed in (url.replace("chart", "Chart"), url.replace("chart.png", "chart/png"),
                    url.replace("size=small", "size/small"), url.split("?")[0]):
        assert normalize(f'![]({changed})') not in normalize(image), \
            "a different URL, including a prefix, must not match"
    assert normalize(f'![График]({url})') == normalize("График"), \
        "a named image must keep its label as before"
    assert normalize(f'[Эксперимент]({url})') == normalize("Эксперимент"), \
        "a named link must keep its label as before"
    assert len(expected) > 0, "checklist IDs not parsed"
    assert condition_absent("EVI-6", "условие отсутствует; проверены разделы: Гипотеза, Вопросы", {"EVI-6"})
    assert not condition_absent("SEG-1", "условие отсутствует; проверены разделы: Гипотеза", {"EVI-6"}), \
        "only a conditional question may skip the quote"
    assert not condition_absent("EVI-6", "условие отсутствует", {"EVI-6"}), "the checked sections are required"
    assert parse_answer("X-1", "**Да**") == "да", "markup around the answer is allowed"
    try:
        parse_answer("X-1", "no")
        raise AssertionError("unknown answer must fail")
    except ValueError:
        pass

if __name__ == "__main__":
    main()
