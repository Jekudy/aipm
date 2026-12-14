# Problem audit checklist

This is a binary checklist for the audit of a problem description. The questions are the same for all products and all teams. The document changes only the answers and the quotes.

Answers in the run table are in Russian: «да» (yes), «нет» (no) or «н/п» (not applicable). In this file, "yes" and "no" mean «да» and «нет».

Levels: **MVP** — if the answer is not "yes", the minimum work cannot start. **POST-MVP** — the team needs this for scale or for the next stage.

Dependencies: if the parent question gets "no", the child question gets «н/п». Do not check the child question. The column "Depends on" gives the parent.

Quotes from the document are in the language of the document. Examples in «…» are Russian document text.

## Block PROB — problem statement

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| PROB-1 | Does the document name who has the pain: a role or a group that loses because of the problem? | the text names the subject of the pain: a specific party, not an abstract "company" | the pain belongs to «нам», «команде» or «бизнесу» without a party, or there is no subject | MVP | — | — | name who loses and what they lose |
| PROB-2 | Does the document describe the situation in which the problem occurs? | there is a context: a process, a flow or a scenario where the pain shows | the problem is stated without the situation in which it shows | MVP | — | — | describe when and where the pain occurs |
| PROB-3 | Does the document name the consequence: what bad thing occurs because of the problem? | there is a link "problem → harm", and the harm is stated clearly | the consequence is not named, or it is only «это проблема» | MVP | — | — | write what breaks or what is lost |
| PROB-4 | Is the problem stated as a pain, not as the absence of a solution? | the text has an artifact of pain: a harm, a loss or a bad state. It exists without the solution (conversion falls, money is lost, the user is stuck) | the only statement is the absence of a tool, data or a feature; the harm is named only as a result of the missing solution | MVP | — | — | state the problem through the harm; move the solution out of the problem description |
| PROB-5 | Does the document describe the mechanism: how the painful state works and continues? | there is a link "condition → result" that shows how the pain continues («пока X, каждый раз Y»); CAU-1 checks why the problem exists | there is only the fact of the pain, without a mechanism | POST-MVP | — | — | add what keeps the problem alive |
| PROB-6 | Does the document describe one problem, not a list of different problems? | the document describes one problem; if there are more problems, the document clearly says which one it solves | the document lists different problems and does not select the subject; a selection of a topic or a list for analysis («выбрали ТОП-N тем») is not a selection of one problem | MVP | — | — | select one problem as the subject of the document |
| PROB-7 | Is the problem stated as a pain of the product side, not as an internal need of the team? | the user, a party or a product metric has the harm | the problem is only «нужны данные», «нужно принять решение» or «нет процесса»: these are needs of the team | MVP | — | — | state the problem through the harm to a party or a metric |
| PROB-8 | If an internal process or system has the pain: does the document name the expected state, commitment or SLO? | the document names the necessary state of the process: a norm, a time limit, an SLO. Or the pain is not in a process or system | for the process or system, the document gives only the current state without a norm | POST-MVP | — | — | write the necessary state of the process |
| PROB-9 | If the document mentions a current control or process that already works on the problem: does it name the result of that control? | the document names the result of the control: what it catches, how much it misses. Or it writes «не знаем». Or it does not mention a control | the document mentions the control without a result and without «не знаем» | POST-MVP | — | — | write the result of the current control or «не знаем» |

## Block SEG — target segment

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| SEG-1 | Does the document name the segment that has the problem? | the text clearly names a group of users, cases or objects | the segment is not named, or it is the same as the full user base | MVP | — | — | name the segment in words |
| SEG-2 | Can you decide from the segment description if a specific object is in the segment? | there is a selection rule: a type, a role, a condition or a slice that is sufficient to classify an object | the boundary is not clear: «некоторые пользователи», «подозрительные кейсы» without a criterion; or there is only an example of an object without a rule; a rule that selects data for the analysis (an export, a query, a sample) is not a segment rule; «по любой причине» / «по какой-либо причине» without a list or a test of the reasons is not a rule | MVP | SEG-1 | — | write the rule that selects objects into the segment |
| SEG-3 | Does the document name who else the problem affects, outside the main segment? | the document names a party outside the segment that the problem itself affects: the party wins or loses because the problem exists or stops; or the document writes that there are no such parties | the document mentions parties only as affected by the solution work, or as a source of data or a flow. The problem has no effect on them | POST-MVP | SEG-1 | — | list the other affected parties or write that there are none |

## Block VOL — volume

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| VOL-1 | Does a number give the volume of the problem? | there is at least one number about the size of the pain | there are only words: «много», «часто», «значительная часть» | MVP | — | — | give a number for the volume |
| VOL-2 | Does the volume number have a unit and a period? | for the number from VOL-1, the document shows what was counted and for which period | the volume number has no unit or no period; only other numbers in the document have a unit and a period | MVP | VOL-1 | — | give the unit and the period |
| VOL-3 | Is there a link to the source or the calculation of the number? | for the number from VOL-1, the document gives a source, a query, a document or a method of the estimate | the number has no source; only other numbers in the document have a source | MVP | VOL-1 | — | attach the source or the calculation method |
| VOL-4 | Can you do the volume calculation again from the document? | there is a formula, a query or a method to calculate the number from VOL-1 again | the number comes from a calculation by the author, and the document does not describe the method | POST-MVP | VOL-3 | — | describe the calculation method |
| VOL-5 | Is the observed value separate from the forecast potential? | for the number from VOL-1, the static estimate and the expected effect are separate. The potential has the mark of an assumption | a historical estimate is given as a forecast of the effect | POST-MVP | VOL-1 | — | separate «измерено» and «ожидаем» |
| VOL-6 | For the numbers in the document, can you see the whole from which they were counted? | each number (volume, metric value, evidence) has a denominator or the whole that it comes from. Or there are no numbers | a number or a share has no denominator: «12 000 пользователей» without «из скольких» | POST-MVP | — | — | give the denominator or the population |
| VOL-7 | Does the volume number use the population of the problem segment, or does the document explain the link? | the number from VOL-1 was counted for the segment from SEG-1, or the document explains how the two are related | the number was counted for a different or a wider population, and the document does not explain this | POST-MVP | VOL-1 | — | count again for the segment or explain the link |
| VOL-8 | For each number in the document, can you see which statement it supports? | each number is linked to its statement: a signal, a volume, a metric, a consequence. There is no unclear «это» or «она». Or the document has only one number | there are several numbers, and it is not clear which one the conclusion uses: «Жалобы выросли вдвое, конверсия упала на 5%. Это говорит о проблеме.» | POST-MVP | — | — | link each number to the statement that it supports |

## Block MET — metrics

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| MET-1 | Does the document name the metric that measures the problem? | there is a named indicator that is related to the pain; a goal such as «повысим долю X» names the metric X | there is no metric, or a volume without an indicator replaces it | MVP | — | — | name the metric of the problem |
| MET-2 | Does the document describe how to measure the metric? | each metric from MET-1 has one of these: a definition of the indicator, a data source, a procedure to get the value (manual checks included) | the measurement method is not given for all named metrics; the metric is named, but you cannot see where the value comes from | MVP | MET-1 | — | describe the measurement method of each metric |
| MET-3 | Does the document give the current value of the metric? | the main pain indicator from MET-1 has a number with a period, or an honest record that it is not measured; if the document names no main indicator, each indicator from MET-1 has one | the main pain indicator has no value and the document does not say it is not measured; a forecast or an expectation is given as its current value | MVP | MET-1 | VOL-2 | give the current value of the main pain indicator or write «не измерено» |
| MET-4 | Does the document give the target change or the success criterion for the metric? | there is a value, a threshold or a criterion that shows the work is successful; a calculated potential effect alone is not a criterion | the target is only «улучшить» or «снизить» without a measure. Or there is only a potential estimate without an acceptance criterion | POST-MVP | MET-1 | — | give the target change or the criterion |
| MET-5 | Does the document name counter-metrics or limits: what must not become worse? | at least one guardrail or limit is written: an indicator or a party that the team monitors so that it does not fall | the document does not look at side harm; it gives only the cost of an error without a limit indicator | POST-MVP | — | — | add what must not fall |
| MET-6 | Does the document show how the problem metric is related to a top-level metric? | each metric from MET-1 is linked to a general indicator or a top-level goal: a share of a general indicator, revenue, a team goal. Or the document writes that there is no link and why | the metric is used alone, without the context of goals | POST-MVP | MET-1 | — | link the metric to a top-level goal |
| MET-7 | Does the document show how the problem metric is related to the consequence from PROB-3? | the metric from MET-1 directly measures the loss or the gain of the party from PROB-3. Or the document describes how an indirect metric is related to this consequence | the metric is indirect, and the document does not describe its link to the consequence | POST-MVP | MET-1 | — | show how the metric shows the consequence, or select a direct metric |

## Block EVI — evidence

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| EVI-1 | Is there evidence that the problem exists: data, research, cases, support requests? | there is at least one fact that you can check | there is only the opinion or the belief of the author | MVP | — | — | attach data or cases |
| EVI-2 | Can you find the sources of the evidence from the document? | there is a link, a source name or a date that lets you find the support | the evidence has no locator | MVP | EVI-1 | — | give links or a pointer to the source |
| EVI-3 | Are facts separate from assumptions? | statements that are not checked are marked as an assumption or a hypothesis | assumptions are given as known facts | POST-MVP | EVI-1 | — | mark what is known and what is assumed |
| EVI-4 | Does the document give the date or the period when the signal was observed? | the observation of the signal has a date or a period | there is no date; the date of the document or the page replaces the date of the observation | POST-MVP | EVI-1 | — | give the time when the signal was observed |
| EVI-5 | If the document mentions past research on the problem: does it quote the result? | the past research has a result that is important for the decision, or the document mentions no past research | the document mentions the research without a result | POST-MVP | — | — | give the result of the past research |
| EVI-6 | If the document mentions a check of the problem: does it quote the actual result, or link to it? | the check has a result: a number, an observation or a conclusion with data. Or there is a link to the check (a report, an A/B dashboard) where you can see the result. Or the document mentions no check | the document mentions the check, but the result is only «проверили, подтвердилось», and there is no link to the check | POST-MVP | EVI-1 | — | give what the check actually found, or a link to the report or the dashboard of the check |
| EVI-7 | For the main conclusion about the problem, does the document write which result would disprove it? | the document names an observed result that does not support the conclusion | the conclusion has no condition that disproves it | POST-MVP | — | — | write what would disprove the conclusion |
| EVI-8 | If the conclusion comes from a sample: does the document give the population, the selection rule and the period? | the sample has a population, a rule to include or exclude items, and a period; or the conclusion does not come from a sample | the sample has no population, no rule or no period | POST-MVP | — | — | describe where and how the sample was taken |
| EVI-9 | If data in the document contradict each other: is the contradiction solved, or is it clearly left open? | the difference is explained, or it is marked as open and the conclusion includes it; or there are no contradictions | the author took the value that is easy to use and did not explain the difference | POST-MVP | — | — | explain the difference or mark it as open |
| EVI-10 | If cases prove the extent of the problem: does each case have a number and a verbatim text? | each quoted case has a number or a link to the case, and a verbatim text or a label; or cases do not prove the extent | a case is retold without a number or without a verbatim text | POST-MVP | — | — | give the case number and a verbatim quote |
| EVI-12 | If the evidence measures a different indicator than the problem: does the document explain the link, or does it limit the conclusion to this indicator? | the link between the intermediate indicator and the pain is a separate statement with support. Or the conclusion is clearly limited to this indicator. Or the indicator is the same | the conclusion about the pain comes from a different indicator, and the document does not explain the link | POST-MVP | EVI-1 | — | explain the link between the indicator and the pain, or make the conclusion narrower |
| EVI-13 | Does the observed signal have an observation boundary? | the document names a flow, category, platform, process or equivalent for the observed signal itself | only the general pain situation is given, and the observation boundary is unknown | POST-MVP | EVI-1 | — | name the observation boundary of the signal |
| EVI-14 | If the document describes a problem mechanism: does it label the mechanism as fact or hypothesis and link it to checkable support? | each mechanism is marked as fact or hypothesis and linked to data, research or an observation on which it is based. Support need not prove a hypothesis. Or no mechanism is described | a mechanism has no status or no explicit link to checkable support; a source for another observation without that link is insufficient | POST-MVP | — | — | mark the status of the mechanism and link it to its support |

## Block CAU — causes

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| CAU-1 | Does the document name at least one cause of the problem? | there is a root mechanism or a cause, not only a symptom | there is only a result without a cause; the cause is stated as the absence of a solution or a feature | MVP | — | EVI-2 | name why the problem occurs |
| CAU-2 | Is the cause separate from the symptom: does the document show what makes the pain, not how it shows? | the document explains how the cause makes the symptom | the cause and the symptom are mixed, or the cause repeats the pain | POST-MVP | CAU-1 | — | separate «что ломается» and «почему ломается» |
| CAU-3 | For the main cause, does the document name a different explanation that would give the same observation? | the document names at least one rival of the main cause | the cause is given as the only possible cause | POST-MVP | CAU-1 | — | name a different explanation of the same observation |

## Block DEP — dependencies

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| DEP-1 | Does the document name dependencies: teams, systems or external parties that the work on the problem needs? | at least one dependency is named, or the document clearly writes that there are none | the document does not mention dependencies | POST-MVP | — | — | list the dependencies or write «нет» |
| DEP-2 | Does each dependency have a state: agreed, expected, not started? | each dependency from DEP-1 has an artifact of state: a status («согласовано», «передано», «ожидается»), an owner or a date; or there are no dependencies (DEP-1 is closed with «нет») | only some dependencies have a status or an owner, or none have | POST-MVP | DEP-1 | DEP-1 | give the status of each dependency |
| DEP-3 | Does the document describe related problems and their link to this problem? | there is a boundary with a different initiative or problem: the document says what this work solves and what the other work solves | only the terms are separated; or the document does not mention related problems and does not write that there are none | POST-MVP | — | PROB-6 | separate this problem from related problems |
| DEP-4 | Does the document name the limits of the solution space: legal, resource or technical limits? | at least one limit is written, or the document says that there are no limits | the document does not look at limits | POST-MVP | — | SCO-1 | write the limits or «ограничений нет» |

## Block NOW — why now and the cost of no action

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| NOW-1 | Does the document explain why the team must solve the problem now? | there is a deadline, a window of opportunity or an external event. The document tells why it is bad to miss it. OR there is an honest record that there is no urgency | the document does not give or dispute a reason for urgency; only «запланировано на квартал» without a reason; the deadline of a dependency or of a different process is given as the urgency of the problem | POST-MVP | — | DEP-2 | give the reason for urgency or write that there is none |
| NOW-2 | Does the document describe the cost of no action: what occurs if nobody solves the problem? | the document names a loss that increases while the problem continues: a loss per period, a rate of loss (for example «X/день»), the cost of a late solution, a missed window; the metric from PROB-3 is permitted if it estimates the cost of waiting | there is no cost of no action; the harm statement from PROB-3 is repeated without the cost of delay; there is only the reason «нужны данные/решение» without a loss | POST-MVP | — | PROB-3 | write what the team loses if it waits |

## Block SCO — boundaries

| ID | Question | Yes if | No if | Level | Depends on | Must not reuse a quote from | What to add if no |
|---|---|---|---|---|---|---|---|
| SCO-1 | Does the document describe what is NOT in the scope of this problem or work? | there is a clear list of exclusions, «не входит», or a scope boundary | there are no boundaries: you cannot see what is outside the task | POST-MVP | — | — | list what is not in the scope |
| SCO-2 | Are open questions separate from decisions? | open questions are in a list or a section, OR the text clearly marks them («открыто», «решается», «предстоит определить») | uncertain items are given as decisions | POST-MVP | — | — | move the open questions into a list |

Total: 51 questions — 17 MVP, 34 POST-MVP. ID EVI-11 is not used.
