---
name: grills
description: Use for «помоги продумать», «прожарь» and similar requests to resolve open decisions about a task or flow through questions. Use blind-zone for a findings-only review of a plan.
---

# Grills

Help the user define the task or flow so someone can design it without guessing. Keep the work at the planning stage.

1. Save the interview in a private file in the task repository or in a private independent document. Reuse that record for every batch. Record each batch before presenting it and add the user's answers before the next batch or review. Keep unresolved questions and the current plan in the record, or link to the plan there. Saving requires no commit. Get separate authorization before sharing the record. If saving fails, state the blocker and keep the interview open.
2. Ask five questions per batch, ordered by impact. If fewer than five material questions remain, ask only those. For each question, describe a concrete choice the answer would settle and what could go wrong if you guessed. Ask the next batch after the user answers. Use the available context and skip questions whose answers would not change the result.
3. When no such questions remain, save the current plan with the answers reflected in it. Load `blind-zone`, run its independent review on that version, and wait for its findings. If the review cannot run or return findings, report the reason and leave the review pending.
4. Bring back only findings that require a decision from the user. Ask them in the same batches with concrete failure examples. After the answers, save the revised plan and run `blind-zone` on it when the questions are exhausted again. Finish when the independent review of the current plan has returned and no remaining finding needs the user's decision. Link the plan and the record.
