---
name: do-solution
description: Check if a product solution description is ready to give to the team, with a fixed binary checklist and a yes/no verdict. Help the PM to write the solution step by step from an existing problem statement - user stories, acceptance criteria, mockups, platforms, clickstream events, rollout. Use when the PM asks to check, write or improve a solution description. Triggers - проверь решение, аудит решения, готово ли решение, помоги сформулировать решение, опиши решение, проработай решение по шагам. Not for a problem statement (do-problem) or for the PRD document itself (do-prd).
metadata:
  scope: public
---

# do-solution

Help the PM to describe a solution for a problem statement that already exists. The skill checks if the solution is described completely, or it helps the PM to write the description step by step. It checks only at the level of common sense that the solution addresses the pain (question FIT-1). It does not judge if the solution is the best option. It does not invent answers: the PM gives each decision.

# When to use

- The PM gives a solution description (a local file or an accessible document link) and asks you to check it.
- The PM gives a problem statement (a local file or an accessible document link) and asks you to help to write the solution for it.

# When not to use

- The PM has no problem statement yet, or asks to check the problem: use `do-problem`.
- The PM asks to check, write or revise the PRD document itself: use `do-prd`.
- The PM asks if the idea is valuable or which solution option is better. The skill does not compare options. Say so.

# Modes

| Mode | When | What to do | Result |
|---|---|---|---|
| Audit | The PM gives a solution and asks for a check, or the PM does not name a mode | Part 1 | audit report |
| Step by step | The PM asks to write the solution, or to close the gaps after the audit | Part 2 | solution document with «нужно от PM» next to each open item |

If the PM gives a solution and does not name a mode, do the audit. If the PM gives only a problem statement, do Part 2. Do not change or publish the source document if the PM does not ask for it.

# What a solution description contains

A complete solution description has these sections. The audit checks them. Part 2 writes them in this order.

1. **Problem.** A link to the problem statement and one causal sentence: «<метрика> появляется из-за того, что <причина>». The sentence names the pain and the segment. Under it, a short list of facts from code or data. Do not retell the parent problem or the neighbour subproblems. Do not add a separate metric section: the metric lives in the hypothesis.
2. **Hypothesis («Гипотеза»).** One sentence: «Если мы научимся <что>, без <какого вреда>, то <метрика> изменится на X». If X is unknown, write «?» and add an open question.
3. **Assumptions («Что должно быть правдой»).** Plain lines under the hypothesis, not a table: «A1. Мы умеем …». One line holds one condition. Each step of the flow and each moment (before or after a start) is a separate line.
4. **User stories.** Each story has three lines in this format:

   ```
   Как [роль пользователя]
   я хочу [действие / возможность]
   чтобы [ценность / зачем это нужно]
   ```

   Example:

   ```
   Как оператор
   я хочу видеть ошибку в файле
   чтобы исправить её до создания отчёта
   ```
5. **Acceptance criteria for each user story.** Each criterion has six parts:
   - initial conditions: the state of the user, the object and the platform before the steps;
   - steps: the actions of the user in order;
   - visible results: what the user sees after the steps;
   - branches: the other paths and the condition of each;
   - failures and exceptions: errors, empty states, no network, no rights, and what the user sees then;
   - what we do not do: the behavior that is out of scope.
6. **Mockups.** Links to mockups, if the solution changes what the user sees. Each mockup is linked to its user story.
7. **Platforms.** For each of Android, iOS, Mobile Web and Desktop Web: in scope or not. Differences between platforms, if they exist.
8. **Event logging.** A list of clickstream events for analytics in the format «триггер → событие (параметры)». Each event is linked to its user story.
9. **Rollout.** «по готовности», «A/B-тест» or another method with a description. For an A/B test, name the test and its metrics on one line. The analyst owns the test design: the groups, the split and the exposure.
10. **Approvals («Согласования»).** This section can be empty. Rows: approval with the lawyers, approval with finance, approval with related teams (each team by name), notification of support, operations or communications teams. Each filled row has a status: «согласовано», «уведомили», «ожидается» or «не нужно». «Согласовано» and «уведомили» also have a link, a date or a person.
11. **Risks («Риски»).** Risks attack the hypothesis and each assumption: what can fail? Add the residual risk: what keeps the metric above the goal after the project.

    Columns: ID, Риск, Вероятность, Критичность, Если сработает, Митигация. A team template can add columns or call the mitigation column «План действий». Write «?» where there is no estimate.

    For a decided risk, the mitigation cell holds the decision itself, without the words «Статус» and «План». For an open risk, it holds the ways of mitigation that we research.
12. **Open questions.** A table: №, Вопрос, Кто отвечает, Статус. It holds all «нужно от PM» items; each item also stays next to its section. Mark which questions require a team decision.

# Language of the output

Write all PM-facing output in Russian, text-simple 100% (УТР). PM-facing output is the audit report, the verdict, the questions to the PM, the solution document and the «нужно от PM» markers. Use the `text-simple` skill. If you cannot call it, read its `SKILL.md` and apply it directly. If you cannot load the skill, do not say that you applied it.

When you first use a term from code («исключение», «правило»), explain it with a simple example.

The run tables and the scripts use fixed Russian words: «да», «нет», «н/п», «не найдено: …», «родитель ID = нет», «Готово к решению: да/нет», «нужно от PM». Do not translate them.

# Hard rules

- Do not invent a decision, a role, a behavior, a platform, an event, a parameter, a mockup or a rollout method. Each fact comes from a source: the solution document, the problem statement, the pages that they link, or an answer of the PM in this conversation.
- A missing fact becomes `нужно от PM: <what exactly>`. Put the marker next to the item that needs it. A general marker such as `нужно от PM: уточнить` is not sufficient.
- You can offer options to the PM as a question. An option goes into the document only after the PM confirms it.
- Do not change, add or remove checklist questions for a specific document. One checklist applies to all solutions of all teams.
- Give «да» only with a verbatim quote from the document. A retelling is not a quote.
- A conditional question starts with "If". If its condition is not in the document, the answer is «да» with the text «условие отсутствует; проверены разделы: <sections>» instead of a quote. Use this text only for conditional questions.
- There is no «частично». The answer is binary: «да», «нет», or «н/п» because of a dependency.
- If a case is disputable, the answer is «нет». If parts of the document contradict each other, do not select the part that is easy to use.
- A question about "each" item gets «да» only if every item passes. Quote the weakest item that passes. If one item fails, the answer is «нет»; name the item.
- Dependencies: if the parent question gets «нет», all its child questions get «н/п». Do not check them.
- The problem statement is an input. Do not audit it here. If it is missing, ask for it. If the PM wants to check it, name `do-problem`.

# Part 1. Audit

Use the same protocol as `do-problem`: two independent runs, a mechanical quote check, a merge by script. One run does not give a verdict: one document can get different answers in different runs.

1. Open the local file or use an authorized document connector. Read the links for the problem and mockups. Record any missing sources or lost table structure in the audit scope.
2. Read [checklist.md](references/checklist.md). Start two independent runs. Each run is a subagent in a fresh context. Each run answers all questions in order, from top to bottom. Do not change the order. Save the artifacts (run1.md, run2.md, run3.md if necessary, and the final report) near the source document. If the user names a folder, use that folder.
   Before answering, each run reads the whole document and records five anchors with verbatim quotes and source line numbers:
   - User stories: the complete list. Every STO, FIT, AC and LOG child checks this list.
   - Pain: the pain and the segment that the solution addresses, from the document or from the linked problem statement. FIT-1 compares the user stories with this pain.
   - Acceptance criteria: for each user story, its criteria. Every AC question checks all of them.
   - Events: the complete list of clickstream events. Every LOG child checks this list.
   - Assumptions: the complete list A1, A2… RSK-2 checks that each one has a risk.
3. Each run gives this table:

   | ID | Вопрос | Ответ | Цитата / где искал | Уровень |

   The answer is «да», «нет» or «н/п». For «да», give a verbatim quote. For «нет», write «не найдено: <sections that you checked>», or name the item that fails. For «н/п», write «родитель ID = нет».

4. Check each run: `python3 ../do-problem/scripts/check_quotes.py <run.md> <source.md> references/checklist.md`. Paths are relative to this skill folder. The script makes sure that each ID occurs exactly one time, and it shows each «да» with a quote that is not verbatim in the source (BAD) or that repeats the quote of a different question (DUPQUOTE). Do not give a verdict before you run the script.
5. Do one repair pass. For each BAD or DUPQUOTE row, copy a verbatim part of the source, or change the answer to «нет». Run the script again.
6. Merge the runs only with `python3 ../do-problem/scripts/aggregate_runs.py references/checklist.md <source.md> <run1> <run2>`. If the script writes «НУЖЕН ТРЕТИЙ ПРОГОН», start a third independent run on all questions, check it, and run the merge with three runs. If the script writes «НУЖЕН РАЗБОР», give no verdict: show the runs to the PM.
7. The verdict comes from the script:
   - At least one «нет» at the MVP level → **«Готово к решению: нет»**. The decision is to give the solution to the team. List the failed MVP questions with their "What to add if no" text.
   - No «нет» at the MVP level → **«Готово к решению: да»**.
   - In both cases, list the POST-MVP questions with «нет» and their "What to add if no" text. The script calls this list «Закрыть до масштабирования». In the report, call it «Закрыть до разработки».
8. Write the report in Russian: the verdict, «Не хватает (MVP)», «Закрыть до разработки» (POST-MVP), and the scope of the check (what you read and what was not available).
9. At the end, offer Part 2 for the MVP gaps. Start it only if the PM clearly agrees.

The verdict is about the completeness of the description. It does not judge the solution. It does not promise success.

# Part 2. Step by step

Beta: this mode did not pass an eval yet. Start the output for the PM with the line «Бета: проверьте каждый факт по ссылке».

The PM and you write the solution together, one section at a time. You collect the facts from the sources and ask the PM for the rest. You write only the confirmed part. The open questions stay next to it.

## Before the first step

1. Get the problem statement: a local file or an accessible document link. If the PM has none, stop and name `do-problem`. Read it in full, with the pages that it links.
2. If the PM gives a draft solution, read it too. If the PM asks to close audit gaps and there is no audit report, do Part 1 first.
3. Make the working folder: near the source, or the folder that the PM names. Create `pm-answers.md` in it. Record each answer of the PM there as a new line, with the date and the question. Do not edit old lines. Answers of the PM are a source: a sentence based on an answer has the locator `[pm-answers.md:<line>]`.

## Steps

Do the sections in the order of "What a solution description contains". For each section:

1. Collect the facts for the section from the sources. Write down the locator of each fact.
2. Show the PM what you found, in two or three lines. Ask only about what is missing. Ask at most three questions in one message. If an answer allows options, you can offer them as a question; mark them «вариант, нужно подтверждение».
3. Record the answers in `pm-answers.md`.
4. Write the section in `solution.md`. Each sentence has a locator in the form `[file:line]` or `[file:line–line]`. The file path is relative to the working folder. A sentence without a source becomes `нужно от PM: <what exactly>`.
5. Show the section to the PM. Apply the corrections. Then go to the next section.

If the PM does not know an answer or wants to skip it, write `нужно от PM: <what exactly>` and continue. Do not stop the work because of one open item.

## Section rules

- **Hypothesis.** Take the change, the harm and the metric only from the sources or from the PM.
- **Assumptions.** Take them only from the sources or from the PM. Give each line an ID: A1, A2. If one line holds two conditions or two moments of the flow, split it.
- **User stories.** Write each story in the three-line format «Как … / я хочу … / чтобы …» from "What a solution description contains". Keep the words «Как», «я хочу», «чтобы» at the start of the lines. Do not translate them. One story is one role and one action. Use the roles of the segment from the problem statement. Give each story an ID: US-1, US-2. After the stories, check at the level of common sense that they remove or reduce the pain from the problem statement. If a story does not address the pain, tell the PM which story and why. Do not change the story yourself; the PM decides. Each line needs a source. If the role, the action or the value has no source, write `нужно от PM: <what exactly>` in that line. Example: «чтобы нужно от PM: зачем оператору нужен отчёт».
- **Acceptance criteria.** Give each criterion an ID: AC-1.1 for the first criterion of US-1. Write all six parts. A part without a source gets `нужно от PM`. A result must be visible to a person: «показываем текст „…“», not «работает корректно».
- **Mockups.** Use only links from the sources or from the PM. Do not describe a screen that has no mockup as if it exists.
- **Platforms.** Write a table with four rows: Android, iOS, Mobile Web, Desktop Web. The value is «да», «нет» or `нужно от PM`.
- **Event logging.** Write a table: Триггер | Событие | Параметры | Новое или есть | User story. Take event names and parameters only from the sources or from the PM. If the PM has no name yet, write `нужно от PM: имя события` and keep the trigger.
- **Rollout.** Write the method: «по готовности», «A/B-тест» or another method in the words of the PM. For an A/B test, write the one short line from "What a solution description contains". Take the metrics from the sources or from the PM. Do not ask the PM for the groups, the split or the exposure: the analyst owns the test design.

  For a gradual rollout, record the steps and the condition of each step.
- **Approvals.** Ask the PM about relevant approvals and notifications in one message. Say that the section can be empty. Write a table: Кто | Тип | Статус | Ссылка, дата или человек. Write only the rows with a source. Do not add empty rows, and do not add `нужно от PM` for a row that the PM skipped. If no row has a source, keep only the heading. Do not invent a status: «согласовано» or «уведомили» needs a link, a date or a person from the sources or from the PM.
- **Risks.** Offer risk candidates to the PM as options. A risk, its estimates, «Если сработает» and the mitigation go into the document only from the sources or after the PM confirms; otherwise write «?» or `нужно от PM: <what exactly>`. Do not offer risks of a harm that the hypothesis already excludes (for example «без влияния на бизнес»). Give each risk an ID: R-01, R-02. Name the assumption that it attacks in the «Риск» cell, for example «(A2)». Write «Если сработает» before the mitigation column. Merge two risks with the same content. Number the risks without gaps.
- **Open questions.** Collect all `нужно от PM` items in the table at the end. Each item also stays next to its section. Take «Кто отвечает» from the sources or from the PM.

## Before you give the document

1. Apply text-simple 100% (УТР) to `solution.md`, as the section "Language of the output" tells. Keep the meaning and the locators of each sentence. Do this before the checks below, because the checks must see the final text.
2. Run `python3 ../do-problem/scripts/check_locators.py <solution.md> <working folder>`. For each phrase that it shows, give a locator that is in the sources, or replace the phrase with `нужно от PM: <what exactly>`. Run the script again. Do not give the document to the PM before the script shows `FINDINGS 0`.
3. A different agent in a fresh context checks the meaning. It is not the author. Give it `solution.md`, the sources and `pm-answers.md`, without your reasoning. For each factual sentence and table row, it records: output line, exact phrase, locator, verbatim source evidence, pass or fail with reason. It checks that each `нужно от PM` names an exact missing input that the sources do not supply.
4. If a claim fails, remove it, narrow it to the source, or replace it with an exact PM request. Then repeat both checks.
5. Offer the audit of Part 1 on the result. The audit shows what is still missing.

Do not publish the document to Confluence if the PM does not clearly ask for it.

# Definition of done

- Audit: the runs answered all checklist questions in order. No question is missing or changed. Each «да» has a verbatim quote, or «условие отсутствует» for a conditional question. Each «нет» has «не найдено: <where you looked>» or the failed item. The verdict comes from `aggregate_runs.py`.
- Step by step: the document has all twelve sections. The approvals section can have only its heading. Each factual sentence has a supporting locator. Each open item has an exact «нужно от PM» request next to it and in the final table. `check_locators.py` shows `FINDINGS 0`. The independent check found zero unsupported claims.
