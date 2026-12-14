---
name: blind-zone
description: Use for a findings-only review of where a plan could fail, for «найди слепые зоны», or when grills calls for its closing review.
---

# Blind-zone

Give the current plan, or its immutable snapshot, to an independent agent who did not write it. Use the configured review model and delegation route for the project. Ask for a read-only review. Supply the relevant constraints and the decisions the plan must reflect.

The reviewer reads the plan and returns findings under four headings:

- Missing parts.
- Unstated assumptions.
- What happens on error at each step.
- Wording the user may have meant in more than one way.

For each finding, name the step or passage and explain a concrete consequence. For ambiguous wording, show the plausible readings and what changes between them. Say when a heading has no findings or a step has no identified error case.

The reviewer returns only findings and leaves the plan as written. The calling agent returns the findings, or passes them to `grills` if that skill requested the review. If a separate reviewer or sufficient plan context is unavailable, report the concrete blocker.
