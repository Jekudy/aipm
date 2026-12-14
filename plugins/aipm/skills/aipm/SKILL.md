---
name: aipm
description: Select the AIPM skill for a PM's request about a product document, and explain the choice in one line. Use when it is not clear which AIPM skill fits, or the user asks which AIPM skill to use, or asks what AIPM can do ("какой скилл", "что умеет AIPM", "с чего начать"). Do not use when the user already named a skill.
metadata:
  scope: public
---

# AIPM

Select one AIPM skill for the request. Do not do the skill's work here.

## Steps

1. Find the document stage and the action in the request. Use the table below.
2. If the stage or the action is not clear, ask one question. Example: "Это описание проблемы, решения или PRD?"
3. Name the skill and give the reason in one line.
4. Run the skill. If the user asked only which skill to use, do not run it.
5. If no skill fits, say so. Do not force a match.

## Skills

| Stage | Action | Skill |
|---|---|---|
| Problem | Check that the problem or signal description is complete, close its gaps, or rewrite it by the problem template | `do-problem` |
| Solution | Check that the solution description is ready to give to the team, or write it step by step from a problem statement | `do-solution` |
| PRD | Check, write or revise a PRD | `do-prd` |

The problem workflow includes a local template. The solution and PRD workflows describe their default structure.

## Rules

- One request gets one skill. If the request has two tasks, name the order. Example: first the audit, then the template.
