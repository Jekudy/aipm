---
name: task-frame
description: Improve the clarity, completeness and testability of an existing task without reframing its problem or replacing the user's chosen approach. Use when the user asks to strengthen a task statement or interview them about missing requirements.
---

# Task frame

Produce an improved task statement while preserving the user's goal, problem, chosen approach and requested artifact. This invocation prepares the task. It does not execute the downstream task itself or install/change global tooling. After GO it may hand the task to the team (see Execution start); the team lead owns the execution.

## Read and recover

Read the request, applicable instructions and relevant existing artifacts. Distinguish the user's instruction from imported handoffs, quotations and agent proposals. Record a faithful anchor for the original goal, problem, selected approach and desired output; normalize voice-input errors without changing meaning.

Where the task spans several sources, inspect relevant authorized context even when the request does not name it. Keep the search bounded by clarification of the selected task; new context is not permission to replace its problem or approach.


If this thread has a task-state file, read its recovery block and active task first. Preserve accepted decisions, unresolved questions and existing authorization. Do not choose another thread's newest file or invent missing approval. Reconcile saved state with the latest direct user instruction. The user’s latest changes take priority over saved state.

## Analyze the statement

First write the formed problem in one or two sentences from the user's words.
Name who has the problem, the problem and the result they want.
If you cannot write it, ask what problem the task should solve.

Check whether an executor could understand the intended result and determine whether it succeeded. Identify only consequential gaps: ambiguous terms, missing context/inputs, contradictory requirements, scope, dependencies, completion evidence, constraints or escalation conditions. Explain a gap through its practical effect, not a generic score.


Preserve the user's useful wording. Strengthen it with explicit definitions, examples, criteria or boundaries; do not rewrite merely to sound more professional. Distinguish verified facts, user claims, assumptions, suggestions and accepted decisions.

## Interview and formulate

If the statement is already sufficient, draft directly. If a consequential gap
needs a user answer, use the bundled `grills` skill. Use the
previous answers to choose what to deepen in the next wave.

Show the complete improved task in chat. Put the goal and observable Definition of Done (DoD) above the outcome path.

- One page means the sections Goal, DoD, Todo, Rollback and Budget together. History, notes and past tasks do not count. If these sections grow past one page, simplify them before you add detail.
- Write each DoD item as an outcome the user can see, for example "the bot answers `/start`". A receipt, review or manifest is evidence, not a result.
- Add a `Rollback:` line with the cheapest way back. When a cheap rollback fully undoes the effect, skip rehearsals and redundant proofs. Keep the checks that prevent irreversible effects, such as data exposure or lost writes.
- For a task that releases or re-plans a repeated or scheduled run, add one DoD item to measure a representative real slice at the largest realistic size. Record the slice's source, date or range, size and why it represents that load. Compare elapsed time, request count, tokens (new input, cached input and output), and payload and context sizes with the agreed targets and applicable transport limits, including workflow arguments, context windows and API size limits. Keep release and acceptance of the revised plan pending if a target or limit is missed or a required bound remains unmeasured. After a miss, revise the design and measure again. Keep token caps out of the frame. Production runs require their own authorization.
Preserve the original intent, problem and selected approach. Include relevant scope, inputs, evidence, constraints, permissions, unknowns and the next result.
Omit details that do not apply. Do not require an implementation plan for every task.

Keep one outcome path under `## Todo`. Each row names a tangible result: an artifact, completed action, decision or verifiable state.
For example: “The export contains the agreed fields; evidence: schema check and sample file.”
Name expected evidence for a pending result and actual evidence before checking it off. “Method determined” alone is not a result.
Order known results by dependency. Record the current result and one nearby action when known.
Do not force a detailed action plan or invent later results before research resolves them. The path may change within the agreed goal and DoD.
Reuse an existing checklist rather than creating a competing list. Do not reduce the path to “formulate the task.”
Label draft rows as proposed; unchecked rows do not authorize execution. Distinguish progress from completion, including unfinished worker results.
Name real blockers and meaningful risks that need a user decision. Record actual time constraints; do not invent deadlines.

Briefly explain material additions and show what is agreed versus proposed. Get corrections/acceptance for agent-proposed substance. Direct user decisions are accepted input: record their source and apply them without asking again. Cosmetic wording/version changes do not invalidate accepted substance. Acceptance of wording is distinct from execution permission; preserve execution authorization already given and report the next authorized action. Do not launch downstream execution without GO; see Execution start.


Keep the goal, completion criteria and remaining steps to one page. Wait for the user's approval before starting downstream work.
