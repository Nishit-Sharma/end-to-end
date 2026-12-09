# end-to-end

A portable agent skill that turns a rough request into a clear brief, picks a workflow that fits, and carries the work through to a checked finish: an answer, a draft, a design, research, a review, or a working change.

## Install

Clone this repo into a folder named `end-to-end` inside your assistant's skills directory, for example:

```sh
git clone https://github.com/Nishit-Sharma/personal-ai-skills ~/.agents/skills/end-to-end
```

Or point an assistant at the folder and ask it to read `SKILL.md`. See [INSTALL.md](INSTALL.md) for the optional checks.

## What's inside

- [`SKILL.md`](SKILL.md): the entry point and router.
- [`references/`](references): the procedures each route loads (frontend, delegation, verification, PR readiness, research, writing and more).
- [`references/roles/`](references/roles): cards for delegated workers. Every worker reads `worker.md`, then one role card (implementer, reviewer, verifier, researcher, board-builder), so briefs stay short and the rules survive the orchestrator's context resets.
- [`scripts/`](scripts) and [`tests/`](tests): the link checker, a dependency-frontier helper, the readiness-gate self-test and behavioural test scenarios.

## Check the package

```sh
python3 scripts/check-workflow-links.py
```

Sources and licence notices are in [references/sources.md](references/sources.md) and [licenses/](licenses).
