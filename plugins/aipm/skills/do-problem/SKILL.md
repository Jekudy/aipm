---
name: do-problem
description: Check if a product problem description is ready for a decision, with a fixed binary checklist and a yes/no verdict. Close its MVP gaps from the sources of the document. Rewrite it in the bundled problem template or a template supplied by the PM. Use when the PM asks to check, improve or template a problem or signal description. Triggers - проверь проблему, аудит проблемы, доработай описание проблемы, перепиши по шаблону. Not for a solution, PRD or requirements.
metadata:
  scope: public
---

# do-problem

Help the PM to find out if a problem description is sufficient for a decision. Then help the PM to close the gaps or to rewrite the document in the template. The skill checks if the problem is described completely. It does not check if the problem is a good problem.

# When to use

The PM gives a problem description (a local file or an accessible document link). The PM asks you to check it, to improve it, or to rewrite it in the template.

# When not to use

Do not use this skill for the audit of a solution, a PRD or requirements. They have a different contract. Do not use it to judge the idea. The skill checks the completeness of the description, not the value of the problem.

# Modes

| Mode | When | What to do | Result |
|---|---|---|---|
| Audit | The PM asks for a check, or the PM does not name a mode | Part 1 | audit report |
| Improvement | The PM asks you to close the gaps | Part 2; if there is no audit report, do Part 1 first | list of edits |
| Template | The PM asks you to rewrite the document in the template | Part 3 | document in the template |

If the PM does not name a mode, do the audit. Do not change or publish the source document if the PM does not ask for it.

# Language of the output

Write all PM-facing output in Russian, text-simple 100% (УТР). PM-facing output is the audit report, the verdict, the improvement text, the template document and the «нужно от PM» markers. Use the `text-simple` skill and read its necessary reference. If you cannot call the skill, read its `SKILL.md` and apply it directly. If you cannot load the skill, do not say that you applied it.

The run tables and the scripts use fixed Russian words: «да», «нет», «н/п», «не найдено: …», «родитель ID = нет», «Готово к решению: да/нет». Do not translate them.

# Hard rules

- Do not change, add or remove checklist questions for a specific document. One checklist applies to all problems of all teams.
- Give «да» only with a verbatim quote from the document. A retelling is not a quote.
- A conditional question starts with "If". If its condition is not in the document, the answer is «да» with the text «условие отсутствует; проверены разделы: <sections>» instead of a quote. Use this text only for conditional questions.
- There is no «частично». The answer is binary: «да», «нет», or «н/п» because of a dependency.
- If a case is disputable, the answer is «нет». If parts of the document contradict each other, do not select the part that is easy to use.
- Keep the quote short: one or two lines, verbatim. If there is no evidence, write «не найдено: <sections that you checked>».
- Dependencies: if the parent question gets «нет», all its child questions get «н/п». Do not check them.
- The quote must show the problem. Some sections are about the solution: the selection of a solution, the work plan, the estimate of options, draft or sandbox blocks. A quote from these sections counts only if it describes the pain, not the solution.
- A child question checks the artifact of its parent, not any similar artifact. For example, the value belongs to the metric from MET-1. The unit and the source belong to the number from VOL-1.

# Part 1. Audit

The protocol has two independent runs by subagents in a fresh context. Then the scripts merge the runs. One run does not give a verdict: one document can get different answers in different runs. If the two runs give the same answer to each question, the merge is done. If one answer is different, do a third run on all questions. Then each question gets the answer of 2 of 3 runs.

1. Open the local file or read the link through an authorized document connector. If a table or linked source is unavailable, record the gap in the audit scope.
2. Read [checklist.md](references/checklist.md). Start two independent runs. Each run is a subagent in a fresh context. Each run answers all questions in order, from top to bottom. Do not change the order. Save the artifacts (run1.md, run2.md, run3.md if necessary, and the final report) near the source document. If the user names a folder, use that folder.
   Before answering, each run reads the whole document and records four anchors with verbatim quotes and source line numbers:
   - Main problem: the problem selected by the document. If it lists problems without selecting one, record that ambiguity; do not select a subproblem yourself.
   - Segment: the group identified for SEG-1. Every SEG child checks this group, not another scenario or the selection of data for analysis.
   - Metrics: before MET-2, MET-3 and MET-6, record the complete set of indicators that measure the pain itself. Search the whole document, including its opening statement and goals. Quote each indicator with its source line. A goal can name a pain indicator without supplying its method or current value. MET-2 checks every indicator in this set. Before MET-3, identify the main pain indicator from the documented main problem and quote its source. Do not choose it because its value is available. MET-3 checks only this main indicator. If the document does not single out a main indicator, record that ambiguity; then MET-3 checks every indicator in the set. Add missing current values of the other pain indicators to «Закрыть до масштабирования» as POST-MVP follow-ups, without new checklist IDs. Do not select only indicators with a method or value. Business and top-level indicators (CR, revenue, activation) stay outside this set; they belong to MET-6. For example, «доля загрузок с ошибкой» measures the pain of failed file uploads, even when it appears in a goal.
   A pain indicator measures the loss of the side identified in PROB-1. A desired product or solution outcome, such as «рост числа скачиваний отчёта», belongs to MET-6, not the pain set.
   - Volume: the number selected for VOL-1, including what it counts. Every VOL child checks this number, not a nearby calculation.
   Apply the checklist to each parent and use only its recorded anchor for its children. Do not replace the parent artifact with an easier one. If a parent gets «нет», list all document sections read and quote the closest candidate with the reason for rejecting it. Keep the normal «не найдено: …» prefix. Children still follow the dependency rule.
   For MET-2, check all definitions of the anchored metric. If any definition gives a measurement method, answer «да» with its quote. Record conflicting definitions in EVI-9 (POST-MVP). That conflict alone does not make MET-2 «нет».
   For EVI-9, list every contradiction found across the whole document, with verbatim quotes and source lines. Answer «да» only if every contradiction is resolved or explicitly recorded as open. One resolved contradiction does not establish that the others are resolved.
   For PROB-9, check only a current control that works on the anchored main problem. For example, a file-size limit that causes failed uploads is not a control for failed uploads. If no control of the anchored pain is present, use the conditional-absence rule. A description of how a control works is not its result.
   For a disputable case, answer «нет»: if two passages give different segment thresholds and neither resolves the conflict, do not select the threshold that permits «да».
3. Each run gives this table:

   | ID | Вопрос | Ответ | Цитата / где искал | Уровень |

   The answer is «да», «нет» or «н/п». For «да», give a verbatim quote. For «нет», write «не найдено: <sections that you checked>». For «н/п», write «родитель ID = нет».

4. Do a mechanical check of each run: `scripts/check_quotes.py <report.md> <source.md> <checklist.md>`. The script makes sure that each ID occurs exactly one time. A missing row cancels the verdict. The script shows each «да» with a quote that is not verbatim in the source (BAD). It also shows each «да» with the same quote as a different question in the same run (DUPQUOTE). Do not give a verdict before you run the script.
5. Do one repair pass. For each BAD or DUPQUOTE row, copy a verbatim part of the source, or change the answer to «нет». For DUPQUOTE, compare the quote with the "Yes if" column of its own question. It is not sufficient to find a part of the text. Run the script again. After this pass, the script changes each flagged row to «нет».
6. Merge the runs only with `scripts/aggregate_runs.py <checklist.md> <source.md> <run1> <run2>`. The script runs `check_quotes.py` on each run and changes each flagged «да» to «нет» before the merge. If the script writes «НУЖЕН ТРЕТИЙ ПРОГОН», it gives no verdict. Then start a third independent run on all questions, check it with `check_quotes.py`, and run `scripts/aggregate_runs.py <checklist.md> <source.md> <run1> <run2> <run3>`. If the script writes «НУЖЕН РАЗБОР», all runs give one verdict and the merge gives another. Then give no verdict: show the runs to the user. Each question gets the answer of 2 of 3 runs. A question without the same answer in all runs has the mark «спорно». Show the user which run is different and how. If the runs are verbatim the same, the independence is only formal. Write this in the output, because identical tables decrease the value of the merge.
7. `aggregate_runs.py` gives the verdict:

   - At least one «нет» at the MVP level → **«Готово к решению: нет»**. Add what is missing: the list of failed MVP questions with their "What to add if no" text from the checklist.
   - No «нет» at the MVP level → **«Готово к решению: да»**.
   - In both cases, add the list «закрыть до масштабирования»: the POST-MVP questions with «нет» and their "What to add if no" text. Also add the other pain indicators whose current values are missing, even when MET-3 is «да». List these follow-ups without checklist IDs; they do not change the MVP verdict.

8. The final report has the verdict, «Не хватает (MVP)», «Закрыть до масштабирования» and the section «Остановить / отложить». The audit agent writes this section. The scripts do not count it, and it does not change the verdict.

   - If the document has no decision to stop or to defer the work, write one line: «Решения остановить / отложить в документе нет».
   - If the document has such a decision, the section has these fields:
     - **Решение:** «остановить» or «отложить», and the verbatim quote.
     - **Причина:** one of four: «не подтвердилось», «ниже порога внимания», «решение о приоритете», «решение руководителя». Add the quote.
     - **Дата решения:** the date from the text of the decision. The date of the page does not replace it.
     - **Триггер возврата** (only for «отложить»): the threshold, date, event or change of a limit that starts the work again.
   - If a field is not in the document, write «нет в документе». Do not guess.
   - If you infer a field and do not quote it, add the mark «вывод агента».

9. The verdict is about the completeness of the problem description. It does not judge the solution. It does not promise success. It does not replace the review of the solution.

# Part 2. Improvement

Beta: improvement and template did not pass the eval yet. Check every fact against its locator before you use the text. Start the output for the PM with the line «Бета: проверьте каждый факт по ссылке».

After the verdict, offer the user to close the gaps. Start only if the user clearly agrees.

1. Use one subagent for one failed MVP question. List the POST-MVP gaps, but do not start subagents for them if the user does not ask for it.
2. The subagent writes the missing text only from these sources: the document, the pages that it links, the data that it points to. Do not do your own discovery: no new research, calculations or interviews.
3. Each sentence of the subagent text must have a locator in the form `[file:line]` or `[file:line–line]`, for example `[source.md:47]`. The file path is relative to the folder of the source. A sentence without a locator becomes `нужно от PM: <what exactly>`. Do not write a rule, a threshold or a criterion that the sources do not state (for example, a selection rule for SEG-2). Write `нужно от PM: <what exactly>`. Run `scripts/check_locators.py <text.md> <folder of the source>`. For each phrase that it shows, give a locator that is in the sources, or replace the phrase with `нужно от PM: <what exactly>`. Run the script again. Do not give the text to the user before the script shows `FINDINGS 0`.
4. The subagent does not invent what only the PM can give: a decision, a priority, an access or an agreement. It marks each such item with `нужно от PM: <what exactly>`.
5. A different agent in a fresh context does the acceptance. It is not the author of the text. It reads the sources and checks the text with the same checklist question. Use the source check below. Record the question ID, the checklist answer with evidence, and one acceptance result:
   - «пробел закрыт»: the answer is «да» with a verbatim quote from the edit, and every factual sentence passes the source check.
   - «принято как запрос к PM»: the answer stays «нет». The edit names each missing input as `нужно от PM: <exact question or missing input>`. The checker confirms that the sources do not supply it, or that it needs a PM decision. Every factual sentence still passes the source check. A general marker such as `нужно от PM: уточнить` is not enough.
   - «отклонено»: neither result applies. Name what must change. A PM marker does not excuse an unsupported fact elsewhere in the edit.
6. Put the accepted edits and PM requests into one list, in the structure of the document. Keep the question ID and acceptance result for each item. A PM request leaves the audit gap open and does not change the verdict. Do not put the list into the document if the user does not clearly ask for it.

## Source check for improvement and template

`check_locators.py` checks files and line numbers. `FINDINGS 0` does not prove that a source supports a fact.
A different agent in a fresh context must check the meaning before delivery. Give it the output and the sources, without the author's reasoning.
For each factual sentence or table claim, save a row: output line, exact phrase, source locator, verbatim source evidence, pass or fail with reason.
Check every claim, including claims in headings and lines with a PM marker. A PM marker excuses only the missing input it names.
Keep the source's scope, actor, time, uncertainty and causal strength. A hypothesis is not a fact; an estimate is not a measured result.
For each PM request, record the exact missing input and confirm that the sources do not supply it or that it needs a PM decision.
If a claim fails, remove it, narrow it to the source, or replace it with an exact PM request. Then repeat both checks.
Deliver only after the script reports `FINDINGS 0` and the independent agent reports zero unsupported claims and zero invalid PM requests.

# Part 3. Template

Beta: improvement and template did not pass the eval yet. Check every fact against its locator before you use the text. Start the output for the PM with the line «Бета: проверьте каждый факт по ссылке».

Rewrite the source using the user's template or the bundled [problem template](references/problem-template.md). Save the result near the source or in the folder the user selects.

1. Read the full source, the relevant pages it links to, and the selected template. Record which template you used. If the user named one you cannot read, ask for an accessible copy.
2. Put the content of the document into the sections of the template. Keep the order and the names of the sections. Replace the template hints with sourced content.
3. Do not add new facts. Each sentence comes from the document or from a page that it links. Each sentence has a locator in the form `[file:line]`, as in Part 2. A sentence without a locator becomes `нужно от PM: <what exactly>`. Do not do your own discovery, as in Part 2. Run `scripts/check_locators.py <text.md> <folder of the source>`. For each phrase that it shows, give a locator that is in the sources, or replace the phrase with `нужно от PM: <what exactly>`. Run the script again. Do not give the text to the user before the script shows `FINDINGS 0`.
4. Do not fill an empty template field with a guess. Write `нужно от PM: <what exactly>`. Only the PM gives the decision, the owner, the priority and the status.
5. Keep observations, hypotheses and solution ideas separate. Keep a solution idea as a proposal. A solution idea does not confirm the problem.
6. Write the document in Russian, text-simple 100% (УТР), as the section "Language of the output" tells.
7. If an audit report exists, refer to it at the start of the document in one line with the verdict. Add the accepted parts from Part 2 only if the PM clearly asks for it.
8. Apply the independent source check from Part 2. The checker also compares the sections with the selected template. The template supplies structure, not facts about the problem.

# Definition of done

- Audit: the runs answered all checklist questions in order. No question is missing or changed. Each «да» has a verbatim quote. Each «нет» has «не найдено: <where you looked>». The verdict follows the rules of Part 1. The report has the section «Остановить / отложить».
- Improvement: it started only after the user agreed. One subagent worked on one MVP gap. A different agent used the same question and checked each fact against its source. Each item records «пробел закрыт» or «принято как запрос к PM». PM requests leave audit gaps open.
- Template: all sections of the selected template are in the document. Each factual sentence has a supporting locator. The gaps have exact «нужно от PM» requests. The independent source check passed.
