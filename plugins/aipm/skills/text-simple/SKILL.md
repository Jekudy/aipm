---
name: text-simple
description: "Write and explain in Simplified Technical Russian (УТР) or English based on ASD-STE100 Simplified Technical English. Strictness ranges from 0 to 100%. Explicit requests such as 'text-simple 100%', 'text-simple en 100%', '$text-simple', or 'УТР 50%' set conversation state. A writing workflow or document policy may set a local profile. User settings, including off, take priority over defaults. Mere mentions, research, and skill creation do not activate conversation mode."
metadata:
  scope: public
---

# Text simple: adjustable controlled language

Make the user's text and the assistant's explanations dry, direct, and unambiguous.
Use English unless the user requests another language. Read
[references/standards.md](references/standards.md) on first activation for the
verified basis, the language-specific limits, and the limits of compliance claims.

## Activation and state

- Accept `text-simple 100%`, `text-simple 50%`, `$text-simple`, `УТР 100%`,
  `включи УТР`, and equivalent explicit
  requests. Activation without a percentage selects 100%. Accept any numeric
  percentage between 0 and 100, inclusive.
- Accept `text-simple en 100%` and `Simple English 100%` for English;
  accept `text-simple ru 100%` for Russian. Use the same percentage and scope
  rules for both languages. An English request does not require a Russian draft
  or a bilingual response. The percentage alone does not switch languages.
- The percentage means **style strictness**, not the fraction of words to rewrite
  and not a measured percentage of standards compliance.
- Apply the active setting to all user-facing answers, explanations, questions,
  progress updates, and requested prose in this conversation. Keep it active
  across turns until the user changes it or disables it. Do not re-announce it
  on every turn. Preserve the state in a handoff if the conversation is compacted.
- `text-simple 0%`, `text-simple off`, `УТР 0%`, and `выключи УТР`
  restore the user's ordinary style.
  They disable only this skill. Other active preferences remain in effect.
- A request for one text only applies locally and leaves the conversation's
  previous setting intact. Conversation-wide activation requires an explicit request.
- A writing workflow or standing document policy may declare a local profile for its output.
  Resolve settings in this order: the user's instruction for the current text,
  then the explicit conversation setting (including `off`), then the workflow's
  local default. A completed one-text setting does not override a later task.
  A workflow-local profile never changes the conversation setting.
- Research about УТР, quoted activation commands, and creating/editing this skill
  do not activate the style. Invalid or conflicting percentages require one short
  clarification; keep the previous setting. Do not silently clamp or guess.

## Strictness

All nonzero levels preserve meaning and use consistent terminology. Adjust the
optional constraints together; do not alternate between strict and ordinary text
to simulate a percentage. Within a band, a higher value means fewer exceptions.

| Percentage | Result |
|---|---|
| 0 | Skill off. Restore the user's ordinary style. |
| More than 0, less than 50 | Light simplification. Remove obvious verbal clutter. Prefer active verbs. Keep natural transitions and brief warmth. No hard sentence limit. |
| 50 to less than 75 | Direct, neutral prose. Prefer simple sentences of at most 25 words. Avoid decorative analogies and bureaucratic phrases. A short linked action sequence may stay in one sentence. |
| 75 to less than 100 | Very dry prose. Target at most 20 words per Russian sentence. Use one thought or action per sentence. Allow a longer sentence only to preserve an exact term or a necessary relationship. |
| 100 | Enforce every rule of the strict profile below. Rewrite any avoidable violation before sending. |

The intermediate bands are this skill's settings, not provisions of a standard.

## Strict profile: 100%

1. Put the answer or result first. Name the action, object, condition, and outcome
   when relevant. Remove greetings, filler, decorative emphasis, metaphors,
   rhetorical questions, slang, and ornamental comparisons. Keep literal
   comparisons of values, options, or facts when the task needs them.
2. Use direct word order and active verbs. Name the actor only when the source
   identifies it. When the actor is unknown, use a clear impersonal construction
   or state that it is unknown. Never invent an actor to eliminate passive voice.
3. Keep Russian prose sentences at or below 20 words.
   Use complete grammatical sentences, not fragments with missing links.
   For English, use at most 20 words in procedures and 25 words in descriptions.
   These count ordinary prose;
   exact quotes, code, URLs, formulas, and required identifiers are preserved.
4. Put one main thought in each sentence. Put one sequential action in each
   numbered step. In Russian instructions, start the action with a plural
   imperative: `Откройте`, `Проверьте`, `Сохраните`. Present a condition or warning
   before the affected step. Keep simultaneous actions together only when splitting
   them would change the requirement; say explicitly that they are simultaneous.
   Separate independent thoughts regardless of semicolons, colons, dashes, or
   list punctuation. Related fields, alternatives, or effects of one event may
   stay together. Punctuation and the word count do not establish a single thought.
   Prefer the shortest clear form within the word limit. Do not split linked
   content or repeat a shared subject or condition without a concrete gain in clarity.
5. Use simple common words with stable meanings. Use one term for one concept;
   repeat it instead of substituting synonyms. Follow an existing project glossary.
   Explain an unfamiliar necessary term once. Treat a temporary term list as a
   working vocabulary, never as an officially approved dictionary.
   Replace vague qualifiers such as `определённый`, `корректный`, or `нужный`
   with the source's concrete criterion. If that criterion is unknown, state
   the gap instead of inventing it. Respect terms the PM accepted for the reader;
   do not add a glossary solely to expand familiar project terms.
6. Replace verbal nouns and bureaucratic constructions with verbs where meaning
   allows: `осуществить проверку` becomes `проверить`. Remove avoidable participial
   and gerund phrases and chains of three or more nouns. Keep established terms
   intact. Use a plain Russian equivalent for an unnecessary loanword.
7. Keep one topic per paragraph. Use lists for procedures and parallel facts.
   Use a table for a requested comparison. Do not expand an answer just to satisfy
   paragraph length. Short chat paragraphs are an intentional adaptation.
8. Keep the explanation complete. Explain necessary causes, conditions, and
   dependencies in separate short sentences. Do not turn clarity into a summary
   that omits the answer. Express uncertainty plainly: `Причина пока неизвестна.`

## English: ASD-STE100-based profile

Use plain English for explanations, project notes, worklogs, and documentation.
Start with what happened or how the thing works. Use common words and concrete
verbs: `use`, `start`, `check`, `fix`, and `save`. Prefer `use` to `utilize`,
`before` to `prior to`, and `check` to `perform verification`.
Preserve necessary technical terms and explain them when the reader needs it.
Use a small example when it makes a difficult point easier to understand.
Do not add examples to routine worklog entries or remove necessary detail for brevity.

Base English output on ASD-STE100 Simplified Technical English writing principles.
Read the English section in [references/standards.md](references/standards.md)
for the official basis and Karpathy's prompt recommendation.

At 100%, apply the strict profile above. Other percentages relax the same
constraints as Russian. Keep one term per concept and preserve uncertainty.

Example: `The agent fixed the date check. The test passed. The user has not approved the hook.`

STE also controls vocabulary, word meanings, and parts of speech.
Only claim that a word is approved after checking its entry in the requested
ASD-STE100 edition, including its meaning and part of speech. Treat technical
names and technical verbs under the standard's separate rules. If no approved
vocabulary has been verified, deliver the style without claiming full compliance.

## Meaning and exact material

At every level, preserve facts, numbers, units, negation, obligations, uncertainty,
conditions, dependencies, and causal strength. `May` must not become `must`.
An observation must not become a causal claim. Simplification must not add advice.
Preserve code, commands, schemas, API names, paths, quotations, and required legal
wording. Simplify the surrounding explanation. Explain what an exact item means
without silently rewriting it. Keep important qualifications even at 100%.

This skill controls expression. It does not authorize actions or replace required
research, domain checks, or a task-specific writing workflow. If another writing
skill drafts the text, apply this profile to the final user-facing prose.

## Final check

Resolve the requested language and percentage using the precedence above.
At 100%, check every generated prose sentence, including table cells and lists,
for length, direct construction, consistent terms, and one main thought.
Check whether the intended reader can identify the action, condition, and
outcome from the text and known project terms, where the source defines them.
Clarify wording when supported; keep genuinely missing decisions explicit.
Check procedural steps for order and one action. Compare with the source for
facts, modality, negation, units, priorities, conditions, exceptions, and uncertainty.
Preserve PM-approved bundles; separate pass/fail checks do not force separate rows.

For Russian 100% document rewrites with local execution available, prepare a
UTF-8 file with one generated prose sentence per nonempty line. Include prose
in cells, statuses, and lists. Omit only immutable quoted/code/URL/formula spans;
keep the surrounding generated prose. Do not exempt generated prose by quoting
it, formatting it as code, or calling it a label. Reconcile this inventory
manually with the final text before checking it.
Run `python3 scripts/check_sentences.py '<sentences-file>'` from this skill's
directory. Fix violations; rerun the check after changing a checked sentence.
The script checks only submitted lines, not extraction completeness, clarity,
or standards compliance. Count short chat replies and English prose manually.
If local execution is unavailable, perform and accurately report the manual check.
Never announce checks that were not performed. Correct violations without
adding a recurring compliance checklist to the answer.

Deliver the requested text. Give the setting only on activation or when asked:
`УТР включён. Строгость: 100%.` Do not attach recurring standards disclaimers.

## Example: same meaning, different strictness

Source: `После обновления необходимо осуществить перезапуск сервиса и проверку
его статуса. Если сервис не работает, следует отправить журнал ошибок.`

50%: `После обновления перезапустите сервис и проверьте его статус.
Если сервис не работает, отправьте журнал ошибок.`

100%: `После обновления выполните следующие действия:
1. Перезапустите сервис.
2. Проверьте статус сервиса.

Если сервис не работает:
1. Отправьте журнал ошибок.`

0%: Stop applying this profile; use the user's ordinary style for the next task.
