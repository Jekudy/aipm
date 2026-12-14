# Solution audit checklist

This is a binary checklist for the audit of a solution description. The questions are the same for all products and all teams. The document changes only the answers and the quotes.

Answers in the run table are in Russian: «да» (yes), «нет» (no) or «н/п» (not applicable). In this file, "yes" and "no" mean «да» and «нет».

Levels: **MVP** — if the answer is not "yes", the team cannot start the work. **POST-MVP** — the team needs this before the release or for the next iteration.

Dependencies: if the parent question gets "no", the child question gets «н/п». Do not check the child question. The column "Depends on" gives the parent.

A question about "each" item gets "yes" only if every item passes. If one item fails, the answer is "no"; name the item.

Quotes from the document are in the language of the document. Examples in «…» are Russian document text.

This draft checklist has not passed an evaluation.

## Block PROB — link to the problem

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| PROB-1 | Does the document link to the problem statement that the solution addresses? | there is a link to the problem document, or the problem statement is a section of this document | the problem is only named, without a link or a section; or the link opens a different problem | MVP | — | — | add the link to the problem statement |
| PROB-2 | Does the document say which pain of which segment the solution addresses? | the text names the pain and the segment from the problem statement; or a causal sentence names the metric, the segment and the cause | the solution is described without the pain or without the segment; or only «улучшаем опыт пользователей» | MVP | — | PROB-1 | write which pain of which segment the solution addresses |
| PROB-3 | Is the problem written as one causal sentence? | one sentence names the metric and its cause: «<метрика> появляется из-за того, что <причина>» | the problem is a metric goal («снизить долю ошибок загрузки»); or it has no cause; or it retells the parent problem | POST-MVP | — | PROB-2 | write the problem as «<метрика> появляется из-за того, что <причина>» |

## Block HYP — hypothesis and assumptions

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| HYP-1 | Does the document have a hypothesis with the change, the metric and the expected effect? | one sentence «Если мы научимся <что>, то <метрика> изменится на X», with or without the part «без <какого вреда>»; X can be «?» with a link to an open question | there is no hypothesis; or the change, the metric or the effect is missing; or there is only a goal without a change | MVP | — | — | write the hypothesis: «Если мы научимся <что>, без <какого вреда>, то <метрика> изменится на X» |
| HYP-2 | Does each assumption hold one condition? | the assumptions are lines «A1. Мы умеем …»; each line has one condition and one moment of the flow | there are no assumptions; or at least one line has two conditions or two moments (before and after a start) | POST-MVP | HYP-1 | — | split the assumptions: one condition per line |

## Block STO — user stories

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| STO-1 | Does the document have at least one user story with a role, an action and a value? | there is a story with all three parts: «как <роль>, я хочу <действие>, чтобы <ценность>» or the same content in other words | there are no stories; or a story has no role, no action or no value; or there is only a list of features | MVP | — | — | write the user stories: role, action, value |
| STO-2 | Does each user story have its own acceptance criteria? | each story from STO-1 has criteria under it, or criteria refer to the story by its ID | at least one story has no criteria; or the criteria are common for the whole solution and you cannot see which story they check | MVP | STO-1 | — | write acceptance criteria for each user story |
| STO-3 | Does each user story name a specific role, not only «пользователь»? | each story names a role or a party: «оператор», «аналитик», «администратор», or a role of the segment | at least one story has only «пользователь» or «клиент», and the segment has more than one role | POST-MVP | STO-1 | — | replace «пользователь» with the specific role |
| STO-4 | Is each user story written in the format «Как [роль] / я хочу [действие] / чтобы [ценность]»? | each story from STO-1 has the three parts in this order, and they start with «Как», «я хочу», «чтобы» | at least one story has a different form: a feature list, «Пользователь может…», a different order, or a missing part | POST-MVP | STO-1 | — | rewrite the stories as «Как [роль пользователя] / я хочу [действие / возможность] / чтобы [ценность / зачем это нужно]» |

## Block FIT — the solution addresses the problem

This is the only question that judges the content of the solution, and only at the level of common sense. It does not judge if the solution is the best option or if it will move a metric. Compare the user stories with the pain of the segment: from PROB-2, or from the linked problem statement if PROB-2 is «нет». Quote the story that addresses the pain.

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| FIT-1 | At the level of common sense, does the solution address the pain or the problem? | at least one user story gives the segment an action that, if it works as described, removes or reduces the pain; a reader sees the link without an assumption that is not in the document | the stories address a different pain or a different segment; or the link needs an assumption that is not in the document; or the stories give only data, a report or a process to the team, and the pain of the segment stays; or there is no pain to compare with | MVP | STO-1 | — | show how the user stories remove or reduce the pain, or change the stories |

## Block AC — acceptance criteria

Each AC question checks all criteria of all user stories from STO-2.

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| AC-1 | Does each acceptance criterion state the initial conditions? | each criterion names the state before the steps: the user, the object, the platform or the data state («оператор открыл отчёт с ошибками») | at least one criterion starts with an action and does not say in which state | MVP | STO-2 | — | write the initial conditions of each criterion |
| AC-2 | Does each acceptance criterion give the steps of the user in order? | each criterion lists the actions of the user or the system in order | at least one criterion has only a result, without steps | MVP | STO-2 | — | write the steps of each criterion |
| AC-3 | Does each acceptance criterion give a visible result? | each criterion says what the user sees or gets: a screen, a text, a status, a notification | at least one result is not observable: «работает корректно», «удобно», «быстро» without a number | MVP | STO-2 | — | write what the user sees after the steps |
| AC-4 | Does each acceptance criterion describe its branches, or say that there are none? | the criterion names the other paths and the condition of each («если отчёт в архиве — …»), or it says «ветвлений нет» | the criterion has only the main path and does not say if there are other paths | MVP | STO-2 | — | write the branches and their conditions, or «ветвлений нет» |
| AC-5 | Does each acceptance criterion describe failures and exceptions? | the criterion names at least one failure or exception (error, empty state, no network, no rights, timeout) and what the user sees then; or it says «отказов нет» with a reason | the criterion describes only the success path | MVP | STO-2 | — | write the failures and exceptions and what the user sees then |
| AC-6 | Does the document say what the solution does not do? | there is a list «не делаем», per criterion or for the whole solution, with an object: a scenario, a platform, a segment or a behavior | there is no «не делаем»; or it is only «всё остальное не делаем» | MVP | STO-2 | — | write what the solution does not do |
| AC-7 | Can a tester check each criterion without a question to the author? | each result has a value that the tester can compare: a text, a state, a number with a unit | at least one result needs an interpretation: «понятный текст», «корректная сумма» without a rule | POST-MVP | STO-2 | — | replace the vague result with a value that a tester can check |

## Block UX — mockups

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| UX-1 | If the solution changes what the user sees: does the document link to mockups? | there is a link to mockups (Figma or another tool); or the solution does not change a screen, a text or a notification | the solution changes the interface, and there is no mockup link; or the mockups are «в работе» without a link | MVP | — | — | add links to the mockups |
| UX-2 | If the document has mockups: is each mockup linked to its user story or criterion? | each mockup link stands next to its story or criterion, or names its ID; or the document has no mockups | the mockups are one general link, and you cannot see which story each screen shows | POST-MVP | UX-1 | — | link each mockup to its user story |

## Block PLT — platforms

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| PLT-1 | Does the document name the platforms in scope from Android, iOS, Mobile Web and Desktop Web? | the document says for each of the four platforms if it is in scope; or it says «все платформы» | there are no platforms; or there is a word that can mean more than one set: «мобилка», «приложение» | MVP | — | — | write for each of Android, iOS, Mobile Web and Desktop Web if it is in scope |
| PLT-2 | If the behavior differs between platforms: does the document describe the difference? | the document describes the difference per platform; or it says that the behavior is the same; or only one platform is in scope | the document mentions a difference and does not describe it | POST-MVP | PLT-1 | — | describe the behavior on each platform |

## Block LOG — event logging

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| LOG-1 | Does the document have a list of clickstream events for analytics? | there is a list or a table of events with names | there are no events; or only «добавить аналитику» without events | MVP | — | — | add the list of clickstream events |
| LOG-2 | Does each event have a trigger? | each event from LOG-1 names the user action or the system state that sends it | at least one event has no trigger | MVP | LOG-1 | — | write the trigger of each event |
| LOG-3 | Does each event have its parameters? | each event from LOG-1 lists its parameters, or says «без параметров» | at least one event has no parameters and no «без параметров» | MVP | LOG-1 | — | write the parameters of each event |
| LOG-4 | Is each event linked to a user story or a step of a criterion? | each event names its story or criterion, or stands in its section | at least one event has no link to a story | POST-MVP | LOG-1 | — | link each event to its user story |
| LOG-5 | Does the document say for each event if it is new or already exists? | each event is marked «новое» or «есть», or the table has such a column | at least one event has no mark | POST-MVP | LOG-1 | — | mark each event as new or existing |

## Block ROL — rollout

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| ROL-1 | Does the document name the rollout method? | the text names «по готовности», «A/B-тест» or another method with its description | there is no rollout method; or only «раскатим» without a method | MVP | — | — | write how the solution is rolled out |
| ROL-2 | If the rollout is an A/B test: is it one short line that names the metrics? | the A/B test is one short line that names the metrics; or the rollout is not an A/B test | the A/B test names no metric; or the document describes the test design (groups, split, exposure) instead of one short line | POST-MVP | ROL-1 | — | write one short line with the method and the metrics; leave the test design to the analyst |
| ROL-5 | If the rollout is gradual or another method: does the document give the steps and the condition to go to the next step? | each step has a share or a segment and a condition; or the rollout is «по готовности» or an A/B test | the rollout is gradual, and the steps or the conditions are missing | POST-MVP | ROL-1 | — | write the steps of the rollout and the condition of each step |

## Block RSK — risks

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| RSK-1 | Does the document have a risk table with the risk, its probability, its criticality, what we do if it happens, and the mitigation? | the table has the columns Риск, Вероятность, Критичность, Если сработает and a mitigation column («Митигация» or «План действий»); «Если сработает» stands before the mitigation column; other columns are allowed | there is no risk table; or one of these columns is missing; or «Если сработает» stands after the mitigation column | MVP | — | — | add the risk table with the columns ID, Риск, Вероятность, Критичность, Если сработает, Митигация |
| RSK-2 | If the document has assumptions: does each assumption have at least one risk that attacks it? | each assumption from the anchor «Assumptions» is named in at least one risk; or the document has no assumptions | at least one assumption has no risk; name it | POST-MVP | RSK-1 | — | add a risk for each assumption that has none |
| RSK-3 | If a mitigation cell holds a decision: is it written as the decision itself? | no mitigation cell with a decision starts with «Статус:» or «План:»; or no mitigation cell holds a decision | at least one mitigation cell with a decision starts with «Статус:» or «План:» | POST-MVP | RSK-1 | — | write each decided risk as the decision itself |

## Block OPN — open questions

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| OPN-1 | Are open questions separate from decisions? | open questions are in a list or a section, or the text marks them («нужно от PM», «открыто», «решается») | uncertain items are given as decisions | POST-MVP | — | — | move the open questions into a section or a table |
| OPN-2 | Are the open questions a table with the columns №, Вопрос, Кто отвечает, Статус? | the open questions are such a table | the open questions are a list; or a column is missing | POST-MVP | OPN-1 | — | write the open questions as a table: №, Вопрос, Кто отвечает, Статус |

## Block APR — approvals («Согласования»)

The approvals section can be empty. An empty section is not a gap: each question is conditional. If the document mentions an approval or a notification, it must give its status. Approval statuses: «согласовано», «ожидается», «не нужно». Notification statuses: «уведомили», «ожидается», «не нужно». «Согласовано» and «уведомили» also need a link, a date or a person.

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| APR-1 | If the document mentions an approval with the lawyers: does it give the status? | the approval has a status; «согласовано» has a link, a date or a person; or the document does not mention the lawyers | the lawyers are mentioned without a status, or «согласовано» without a link, a date or a person | POST-MVP | — | — | write the status of the approval with the lawyers |
| APR-2 | If the document mentions an approval with finance: does it give the status? | the approval has a status; «согласовано» has a link, a date or a person; or the document does not mention finance | finance is mentioned without a status, or «согласовано» without a link, a date or a person | POST-MVP | — | — | write the status of the approval with finance |
| APR-3 | If the document mentions an approval with related teams: does it give the status for each team? | each named team has a status; «согласовано» has a link, a date or a person; or the document does not mention related teams | at least one team has no status; or «смежники согласовали» without the names of the teams | POST-MVP | — | — | name each related team and the status of its approval |
| APR-4 | If the document mentions a notification of support: does it give the status? | the notification has a status: «уведомили» with a link, a date or a person, «ожидается» or «не нужно»; or the document does not mention support | support is mentioned without a status | POST-MVP | — | — | write the status of the support notification |
| APR-5 | If the document mentions a notification of operations: does it give the status? | the notification has a status: «уведомили» with a link, a date or a person, «ожидается» or «не нужно»; or the document does not mention operations | operations is mentioned without a status | POST-MVP | — | — | write the status of the operations notification |
| APR-6 | If the document mentions a notification of communications: does it give the status? | the notification has a status: «уведомили» with a link, a date or a person, «ожидается» or «не нужно»; or the document does not mention communications | communications is mentioned without a status | POST-MVP | — | — | write the status of the communications notification |

Total: 40 questions — 19 MVP, 21 POST-MVP.
