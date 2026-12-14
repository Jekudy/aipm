# Writing examples: structure, stories, scenarios and requirements

These Russian excerpts teach the form of a PRD block in this skill's default format. The examples use a fictional file reporting tool. Copy the reasoning and layout, not the actors, policies, IDs or priorities. The negative examples deliberately show defects. A team template overrides this layout; use the PM's accepted format and language profile when working on a real document.

## Shared teaching brief

For this example only, assume the PM has selected:

- Two scenarios: file validation with report creation, and report download.
- An operator validates a file and creates a report to find errors before handing the result to an analyst. The analyst downloads the selected report to share its result with colleagues.
- A valid file can be used to create a report. An invalid file cannot; the operator sees the row number and error description for each error.
- A successfully created report contains its creation date and the selected file's row count. A downloaded file contains the selected completed report. A created report appears in the analyst's report list; the deadline for this is not agreed.
- Both scenarios show dates in the format ДД.ММ.ГГГГ.
- D-01–D-05 and G-01 have priority 1.
- Requirement statuses are unknown. Each requirement has a status and a comment field; `—` means the field is empty.
- Report-creation failure behavior and report retention are open. No delivery deadline, architecture or other product result has been selected.

## 1. Structure

### Good: one connected fragment

The scenarios and requirements below come from the brief. Each scenario has its requirements directly under it. The shared date rule is written once and referenced by ID. This is a block example, not a replacement for every section of a full PRD.

```markdown
## UF-01. Проверка файла и создание отчёта

Роль: оператор.
Исходные условия: оператор выбрал файл для проверки.
User story: оператор хочет проверить файл и создать отчёт, чтобы найти ошибки до передачи результата аналитику.
Основной путь: оператор загружает файл → система показывает результат проверки → если ошибок нет, оператор создаёт отчёт.
Другие ветки и сбои: если найдены ошибки, оператор видит их, и отчёт создать нельзя. Если отчёт не удалось создать, поведение не согласовано (D-03). Даты — по G-01.

| ID | Требование | Критерий приёмки | Приоритет | Статус | Комментарий |
| --- | --- | --- | --- | --- | --- |
| D-01 | Файл, который прошёл проверку, доступен для создания отчёта. | — | 1 | Не указан | — |
| D-02 | Если проверка находит ошибки, оператор видит номер строки и описание каждой ошибки. Такой файл недоступен для создания отчёта. | Дано: ошибки в двух строках. Когда: оператор запускает проверку. Тогда: видны обе строки с описанием. | 1 | Не указан | — |
| D-03 | Созданный отчёт содержит дату создания и число строк в выбранном файле. | — | 1 | Не указан | Не согласовано: что видит оператор, если отчёт не удалось создать. |

## UF-02. Скачивание отчёта

Роль: аналитик.
Исходные условия: доступен готовый отчёт.
Основной путь: аналитик выбирает готовый отчёт → скачивает его.
Другие ветки и сбои: срок хранения отчётов не согласован. Даты — по G-01.

| ID | Требование | Критерий приёмки | Приоритет | Статус | Комментарий |
| --- | --- | --- | --- | --- | --- |
| D-04 | Скачанный файл содержит выбранный готовый отчёт. | Дано: готовы два отчёта. Когда: аналитик скачивает второй. Тогда: файл содержит второй отчёт. | 1 | Не указан | Не согласовано: срок хранения отчётов. |
| D-05 | Готовый отчёт появляется в списке отчётов аналитика. | Когда: оператор создал отчёт. Тогда: отчёт появляется у аналитика. Срок — Не согласовано: за какое время. | 1 | Не указан | — |

## Общие требования

| ID | Требование | Критерий приёмки | Приоритет | Статус | Комментарий |
| --- | --- | --- | --- | --- | --- |
| G-01 | В UF-01 и UF-02 даты показаны в формате ДД.ММ.ГГГГ. | — | 1 | Не указан | — |
```

D-01, D-03 and G-01 have no criterion: the requirement already shows pass and fail. D-02 has one because the brief selects «each error», and two errors are the boundary that shows it. D-04 has one because the choice between two reports is the data variant that shows «selected». D-05 is an asynchronous result, so its criterion needs a deadline; the deadline is not agreed and stays «Не согласовано» in the criterion. Open behavior, such as the failure in D-03, goes into the comment. The open failure branch limits acceptance of D-03; the fragment does not promise a report for every request.

### Bad for this requested block: disconnected collections

```markdown
## Все пользовательские истории

Оператор хочет проверить файл и создать отчёт, чтобы найти ошибки до передачи результата аналитику.
Аналитик хочет скачать выбранный отчёт, чтобы поделиться результатом с коллегами.

## Все сценарии

UF-01. Оператор загружает файл → система показывает результат проверки → оператор создаёт отчёт.
UF-02. Аналитик выбирает готовый отчёт → скачивает его.

## Все требования

| ID | Требование | Приоритет | Статус | Комментарий |
| --- | --- | --- | --- | --- |
| D-01 | Файл, который прошёл проверку, доступен для создания отчёта. | 1 | Не указан | — |
| D-02 | Если проверка находит ошибки, оператор видит номер строки и описание каждой ошибки. Такой файл недоступен для создания отчёта. | 1 | Не указан | — |
| D-03 | Оператор может создать отчёт по файлу, который прошёл проверку. Отчёт содержит дату создания и число строк в выбранном файле. | 1 | Не указан | — |
| D-04 | Скачанный файл содержит выбранный готовый отчёт. | 1 | Не указан | — |
| G-01 | Даты показаны в формате ДД.ММ.ГГГГ. | 1 | Не указан | — |
```

The reader must reconstruct which requirement belongs to which scenario. The scenarios lose their roles, initial conditions and failure branches, so the open creation-failure question disappears. This is not a universal ban on flat tables. Preserve one if the PM or the team template chose it, or if a scoped edit does not authorize restructuring.

## 2. User story

### Good: an actor, a selected goal and its value

> Аналитик хочет скачать выбранный отчёт, чтобы поделиться результатом с коллегами.

This is one sentence, not a requirement or an implementation task. It explains the selected goal without specifying a button, API or delivery method. The value comes from the brief. Add a story only when the need or the goals of the participants are not clear without it.

### Bad

> Как пользователь, я хочу удобный отчёт, чтобы эффективно работать.

The reader cannot name the actor's action or what becomes possible. “Convenient” and “effective” supply no selected result.

> Аналитик хочет скачать отчёт, чтобы повысить доход компании.

The action is clear, but the brief does not support this motive. A well-formed template can still invent intent. Do not add roles or motives merely to fill actor/goal/value fields.

## 3. Scenario and its formatting

### Good

Use UF-01 above as the model. Keep its ID, role, initial conditions, main path, other branches and the requirement table under it. Describe behavior the participants can observe. Do not turn the scenario into a development assignment.

The failed-validation branch ends without report creation. The open creation-failure branch is marked as not agreed next to the requirement it limits.

### Bad

```markdown
### Проверка и отчёт

- Сделать загрузку, проверку и удобную обработку ошибок.
- Файл обрабатывается, затем формируется результат и предоставляется пользователю.
- Пользователь получает отчёт.
```

The bullets mix a development task with an unspecified scenario. They do not name the role, branch on failed validation or explain whether an invalid file can produce a report. The final sentence promises a report despite the open creation-failure branch.

Numbering alone does not repair this. First recover the selected role, conditions, branches and outcome. Then write them in their actual order. Do not invent a failure policy to complete the scenario.

## 4. Requirement and acceptance criterion

### Good

| ID | Требование | Критерий приёмки | Приоритет | Статус | Комментарий |
| --- | --- | --- | --- | --- | --- |
| D-02 | Если проверка находит ошибки, оператор видит номер строки и описание каждой ошибки. Такой файл недоступен для создания отчёта. | Дано: ошибки в двух строках. Когда: оператор запускает проверку. Тогда: видны обе строки с описанием. | 1 | Не указан | — |

The requirement is one product rule: the condition, the visible error details and the prohibition are selected together. The criterion adds only the boundary of two errors. It does not restate the rule. The wording leaves the implementation open.

### Bad

| Text | Why it fails this brief |
| --- | --- |
| Ошибки обрабатываются корректно. | It does not define the selected visible result or prohibition. |
| Если файл не прошёл проверку, оператор видит ошибку. | It omits the selected row number, description and ban on report creation. |
| Любой загруженный файл доступен для создания отчёта. | It contradicts the agreed failed-validation exception. |
| Проверка реализована отдельным сервисом, который отвечает за 10 секунд. | It adds an unchosen architecture and deadline instead of the selected result. |
| Критерий: «Когда: файл прошёл проверку. Тогда: он доступен для создания отчёта». | It repeats D-01 in another form and adds nothing. Leave the cell empty. |
| Тест-кейс: загрузить `test_errors.csv`, вызвать `POST /validate`, проверить код 422. | Test data and technical steps belong to QA and engineers, not to the PRD. |
| Инвариант: файл с ошибкой никогда не попадает в отчёт. | The rule is a requirement. Name it a requirement, and keep it under its scenario or in «Общие требования». |

An unknown value remains open, even if filling it would make the sentence easier to check.

### Selected research uses the same acceptance logic

Additional fictional brief: the PM selected an investigation of an agreed case list. Its deliverable is a report with the evidence checked for each case. The report must state the cause or explicitly record that it remains unknown. No fix or new event has been selected.

**Good:**

| ID | Требование | Критерий приёмки | Статус | Комментарий |
| --- | --- | --- | --- | --- |
| R-01 | Для каждого случая из согласованного списка в отчёте приведены проверенные данные и причина отсутствия события. Неизвестная причина отмечена явно. | — | Не указан | — |

**Bad:** «Разобраться с событиями». It identifies work to do but no agreed deliverable or question answered. «Случаев без события больше нет» would invent a product promise for this research brief. If the PM later selects that product result, describe and accept it as selected work instead.

## Use the examples in review

Ask whether the intended reader can name the selected change and its acceptance without choosing the target result. The literal reviewer checks wording and structure under criteria 1, 3 and 4. The semantic reviewer checks source support and acceptance under criteria 2 and 5. A clearly worded sentence can still invent a choice; a review suggestion is not a PM decision.
