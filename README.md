# Agent Workflow Skills

This repository contains two plugins for Claude Code and Codex.

- **123** provides shortcuts for task focus (`123 1`), task framing (`123 2`),
  and a second opinion (`123 4`). Type `123` for the menu. Use `123 фидбек`
  to draft feedback in chat.
- **AIPM** helps product managers review and draft problem statements, solution
  descriptions, and PRDs. Start with `aipm` or name the skill you want.
  The problem workflow includes a local template.

## Install from a local copy

Open a terminal in the repository root. In Claude Code, run:

```text
/plugin marketplace add ./
/plugin install 123@agent-workflow-skills
/plugin install aipm@agent-workflow-skills
```

For Codex, run:

```sh
codex plugin marketplace add .
codex plugin add 123@agent-workflow-skills
codex plugin add aipm@agent-workflow-skills
```

Start a new session after installation. AIPM's document checks need Python 3.
Independent reviews need an advisor or a host that supports independent
subagents. Use a local Markdown document to start without a document connector.

## Try it

- `123 2`: “Help me frame a task to add a report export.”
- `do-problem`: “Review this problem statement for gaps: problem.md.”
- `do-prd`: “Review this PRD for contradictions: requirements.md.”

See [LICENSE](LICENSE) for the MIT license text.
