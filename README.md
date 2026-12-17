# end-to-end

A portable agent skill that turns a rough request into a clear brief, picks a workflow that fits, and carries the work through to a checked finish: an answer, a draft, a design, research, a review, or a working change.

## Install

The easiest way is to tell your coding agent "Install the end-to-end skill from https://github.com/Nishit-Sharma/end-to-end". The steps it follows are in [INSTALL.md](INSTALL.md).

To do it by hand, put this folder, named `end-to-end`, inside your assistant's global skills folder, then start a new chat:

| Assistant | Global skills folder (inside your home folder) |
|---|---|
| Antigravity | `.gemini/config/skills/` (older versions use `.gemini/antigravity/skills/`) |
| Claude Code | `.claude/skills/` |
| Codex | `.codex/skills/` |

## What's inside

- [`SKILL.md`](SKILL.md): the entry point and router.
- [`references/`](references): the procedures each route loads (frontend, delegation, verification, PR readiness, research, writing and more).
- [`references/roles/`](references/roles): cards for delegated workers. Every worker reads `worker.md`, then one role card (implementer, reviewer, verifier, researcher, board-builder), so briefs stay short and the rules survive the orchestrator's context resets.
- [`scripts/`](scripts) and [`tests/`](tests): the link checker, a dependency-frontier helper, the readiness-gate self-test and behavioural test scenarios.

## Check the package

```sh
python3 scripts/check-workflow-links.py
```

Licence notices are in [licenses/](licenses).
