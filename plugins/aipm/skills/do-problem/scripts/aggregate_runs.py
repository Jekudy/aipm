#!/usr/bin/env python3
"""aggregate_runs.py — merge independent audit runs into one verdict.

Usage: aggregate_runs.py <checklist.md> <source.md> <run1.md> <run2.md> [<run3.md>]
       aggregate_runs.py --self-test <checklist.md>

All runs must be on the same document. Protocol:
- Two runs. If both give the same answer to every question, that answer is the result.
- If one question differs, the merge stops with «НУЖЕН ТРЕТИЙ ПРОГОН» and no verdict.
  Then do a third run on all questions.
- Three runs: each question gets the answer of at least 2 of 3 runs. A split
  answer is marked «спорно» with the per-run answers; with three different
  answers the result is «нет (спорно)».
- Before the merge, each run goes through check_quotes.py: a «да» that it flags
  (BAD or DUPQUOTE after the repair pass) becomes «нет».
- After the merge, a parent «нет» makes its child «н/п».
- If all runs give the same verdict and the merge gives another one, the merge
  stops with «НУЖЕН РАЗБОР» and no verdict (for example, each run has a
  different MVP gap and 2 of 3 say «да» for each of them).
- An answer other than «да» / «нет» / «н/п» aborts with ValueError.
- «н/п» is valid only for a child whose parent is «нет» in the same run;
  any other «н/п» aborts with ValueError (it would hide a gap).
- A run that lacks an ID makes the merge abort with exit code 1.
- Verdict: any MVP «нет» -> «Готово к решению: нет»; otherwise
  «Готово к решению: да». Both lists are printed: what is missing for MVP
  and what to close before scaling (POST-MVP «нет»).

Exit code: 0 on success, 1 on incomplete input, 2 when a third run is needed, 3 when a review is needed. Verdict is the last line.
"""
import os
import re
import subprocess
import sys

ROW = r"^\| ([A-Z]+-\d+) \|[^|]*\|[^|]*\|[^|]*\| (MVP|POST-MVP|ПОСЛЕ-MVP) \| ([A-Z]+-\d+|—) \|"  # ПОСЛЕ-MVP: legacy checklists


def parse_checklist(text):
    ids = re.findall(r"^\| ([A-Z]+-\d+) \|", text, re.M)
    rows = re.findall(ROW, text, re.M)
    assert len(ids) == len(set(ids)) > 0, "checklist IDs not parsed"
    assert len(rows) == len(ids), "checklist rows without level or parent"
    levels = {qid: lvl for qid, lvl, _ in rows}
    parents = {qid: p for qid, _, p in rows if p != "—"}
    return ids, levels, parents


def parse_run(text):
    answers = {}
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or not re.match(r"^[A-Z]+-\d+$", cells[0]):
            continue
        ans = cells[2].lower().strip("*` ")
        if ans not in ("да", "нет", "н/п"):  # «no» must not pass as н/п
            raise ValueError(f"{cells[0]}: unknown answer «{cells[2]}», expected да / нет / н/п")
        answers[cells[0]] = ans
    return answers


class NeedThirdRun(Exception):
    """Two runs differ: the protocol needs a third run on all questions."""


class NeedReview(Exception):
    """All runs give one verdict, the merge gives another."""


def apply_quote_check(run_path, source_path, checklist_path, answers):
    """Return answers where each «да» flagged by check_quotes.py is «нет»."""
    script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_quotes.py")
    out = subprocess.run([sys.executable, script, run_path, source_path, checklist_path],
                         capture_output=True, text=True).stdout
    if "VERDICT" not in out:
        raise ValueError(f"{run_path}: check_quotes.py gave no verdict:\n{out}")
    flagged = set(re.findall(r"^(?:BAD|DUPQUOTE) ([A-Z]+-\d+):", out, re.M))
    return {q: ("нет" if q in flagged else a) for q, a in answers.items()}


def check_na(parents, run):
    """Raise ValueError for «н/п» without a parent «нет» in the same run."""
    bad = [q for q, a in run.items() if a == "н/п" and run.get(parents.get(q)) != "нет"]
    if bad:
        raise ValueError(f"«н/п» без родителя «нет»: {', '.join(bad)}")


def merge(ids, levels, parents, runs):
    """Return (per-ID lines, verdict line). Raise NeedThirdRun for 2 runs that differ."""
    if len(runs) not in (2, 3):
        raise ValueError(f"need 2 or 3 runs, got {len(runs)}")
    for run in runs:
        check_na(parents, run)
    if len(runs) == 2:
        diff = [q for q in ids if runs[0][q] != runs[1][q]]
        if diff:
            raise NeedThirdRun(", ".join(diff))
    merged = {}
    for qid in ids:
        votes = [r[qid] for r in runs]
        top = max(set(votes), key=votes.count)
        if votes.count(top) == len(votes):
            merged[qid] = top
        elif votes.count(top) >= 2:
            merged[qid] = f"{top} (спорно)"
        else:
            merged[qid] = "нет (спорно)"
    # dependency collapse AFTER merge: parent «нет» -> child «н/п»
    for qid in ids:
        p = parents.get(qid)
        if p and merged.get(p, "").startswith("нет"):
            merged[qid] = "н/п"
    assert not any(merged[c].startswith("да") and merged.get(p, "").startswith("нет")
                   for c, p in parents.items()), "child да under parent нет"
    mvp_no, post_no, lines = [], [], []
    for qid in ids:
        if merged[qid].startswith("нет"):
            (mvp_no if levels[qid] == "MVP" else post_no).append(
                f"{qid}{' (спорно)' if 'спорно' in merged[qid] else ''}")
        lines.append(f"{qid}: {merged[qid]}  <- [{' / '.join(r[qid] for r in runs)}]")
    run_verdicts = {any(r[q] == "нет" for q in ids if levels[q] == "MVP") for r in runs}
    if len(run_verdicts) == 1 and run_verdicts != {bool(mvp_no)}:
        raise NeedReview("все прогоны дали один вердикт, сведение — другой")
    verdict = (f"VERDICT Готово к решению: {'нет' if mvp_no else 'да'} | "
               f"Не хватает (MVP): {', '.join(mvp_no) or '—'} | "
               f"Закрыть до масштабирования: {', '.join(post_no) or '—'}")
    return lines, verdict


def self_test(checklist_path):
    ids, levels, parents = parse_checklist(open(checklist_path, encoding="utf-8").read())
    mvp = [q for q in ids if levels[q] == "MVP" and q not in parents]
    post = [q for q in ids if levels[q] != "MVP" and q not in parents.values()]
    assert mvp and post, "self-test needs a root MVP and a leaf POST-MVP question"
    yes = {q: "да" for q in ids}
    no = lambda qid: {**yes, qid: "нет"}
    for n in (2, 3):
        _, v = merge(ids, levels, parents, [yes] * n)
        assert v.startswith("VERDICT Готово к решению: да | Не хватает (MVP): — | "
                            "Закрыть до масштабирования: —"), v
    m, p = mvp[0], post[0]
    _, v = merge(ids, levels, parents, [no(m)] * 2)
    assert f"Готово к решению: нет | Не хватает (MVP): {m} |" in v, v
    _, v = merge(ids, levels, parents, [no(p)] * 2)
    assert v.startswith("VERDICT Готово к решению: да") and v.endswith(f"масштабирования: {p}"), v
    try:  # two runs that differ give no verdict
        merge(ids, levels, parents, [yes, no(m)])
        raise AssertionError("2 runs that differ must need a third run")
    except NeedThirdRun as e:
        assert str(e) == m, e
    lines, v = merge(ids, levels, parents, [yes, yes, no(m)])
    assert v.startswith("VERDICT Готово к решению: да") and f"{m}: да (спорно)" in "\n".join(lines), v
    _, v = merge(ids, levels, parents, [yes, no(m), no(m)])
    assert f"MVP): {m} (спорно)" in v, "2 of 3 «нет» must stay a gap marked спорно"
    try:  # «н/п» on a root question would hide the gap
        merge(ids, levels, parents, [yes, no(m), {**yes, m: "н/п"}])
        raise AssertionError("«н/п» without a parent «нет» must fail")
    except ValueError:
        pass
    ch, par = next((c, p) for c, p in parents.items() if levels[c] == "MVP")
    try:  # «н/п» on an MVP child with parent «да» must not give «да»
        merge(ids, levels, parents, [{**yes, ch: "н/п"}] * 2)
        raise AssertionError("«н/п» under parent «да» must fail")
    except ValueError:
        pass
    three = [yes, {**yes, par: "нет", ch: "н/п"}, {**yes, ch: "нет"}]
    lines, v = merge(ids, levels, parents, three)
    assert f"{ch}: нет (спорно)" in "\n".join(lines), "three different answers must give нет (спорно)"
    child, parent = next(iter(parents.items()))
    lines, _ = merge(ids, levels, parents, [no(parent)] * 2)
    assert f"{child}: н/п  <- [да / да]" in lines, "parent нет must collapse child"
    lines, _ = merge(ids, levels, parents, [{**no(parent), child: "н/п"}] * 2)
    assert f"{child}: н/п  <- [н/п / н/п]" in lines, "valid «н/п» under parent «нет» must pass"
    for bad in ([yes], [yes] * 4):
        try:
            merge(ids, levels, parents, bad)
            raise AssertionError("only 2 or 3 runs are allowed")
        except ValueError:
            pass
    # each run has another MVP gap, 2 of 3 say «да» for each: no verdict
    m2 = [q for q in ids if levels[q] == "MVP" and q not in parents][:3]
    assert len(m2) == 3, "self-test needs three root MVP questions"
    try:
        merge(ids, levels, parents, [no(m2[0]), no(m2[1]), no(m2[2])])
        raise AssertionError("3 runs «нет» must not merge to «да»")
    except NeedReview:
        pass
    # a «да» with a quote that is not in the source becomes «нет» before the merge
    import tempfile
    d = tempfile.mkdtemp()
    src, run_p = os.path.join(d, "source.md"), os.path.join(d, "run.md")
    open(src, "w", encoding="utf-8").write("в источнике есть только этот текст\n")
    rows = [f"| {q} | q | {'да' if q == 'PROB-1' else 'нет'} | "
            f"{'«выдуманная цитата»' if q == 'PROB-1' else 'не найдено: всё'} | {levels[q]} |" for q in ids]
    open(run_p, "w", encoding="utf-8").write("\n".join(rows) + "\n")
    checked = apply_quote_check(run_p, src, checklist_path, parse_run(open(run_p, encoding="utf-8").read()))
    assert checked["PROB-1"] == "нет", "a missing quote must turn «да» into «нет»"
    lines, _ = merge(ids, levels, parents, [checked, checked])
    assert "PROB-1: нет  <- [нет / нет]" in lines, lines[:3]
    try:
        parse_run(f"| {m} | q | no | — | MVP |")
        raise AssertionError("unknown answer must fail")
    except ValueError:
        pass
    print(f"self-test OK: {len(ids)} IDs, {len(parents)} dependencies")


def main():
    if sys.argv[1] == "--self-test":
        self_test(sys.argv[2])
        return
    ids, levels, parents = parse_checklist(open(sys.argv[1], encoding="utf-8").read())
    source, paths = sys.argv[2], sys.argv[3:]
    runs = [parse_run(open(p, encoding="utf-8").read()) for p in paths]
    incomplete = [p for p, r in zip(paths, runs) if any(i not in r for i in ids)]
    if incomplete:
        print(f"INCOMPLETE: прогоны без всех ID: {incomplete} — сведение отменено")
        sys.exit(1)
    runs = [apply_quote_check(p, source, sys.argv[1], r) for p, r in zip(paths, runs)]
    try:
        lines, verdict = merge(ids, levels, parents, runs)
    except NeedThirdRun as e:
        print(f"НУЖЕН ТРЕТИЙ ПРОГОН: разошлись {e} — сделай третий прогон по всем вопросам, вердикта нет")
        sys.exit(2)
    except NeedReview as e:
        print(f"НУЖЕН РАЗБОР: {e} — покажи прогоны пользователю, вердикта нет")
        sys.exit(3)
    print("\n".join(lines))
    print(verdict)


if __name__ == "__main__":
    main()
