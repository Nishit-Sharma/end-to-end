# Nishit's AI skills

Start with **[end-to-end](skills/end-to-end/SKILL.md)**: one portable workflow for turning a rough request into a finished, checked answer, draft, learning resource, design, or working change. It resolves the goal, done condition, proof, available context, and constraints, then loads only the methods the task needs.

The package includes its own references and optional Python checks. No companion skill collection, plugin, account connection, or orchestration framework is required. The assistant still needs the actual tools and permissions for the requested task.

## Install only end-to-end

Clone this private repository, then verify and preview the selective installer:

```sh
gh repo clone Nishit-Sharma/personal-ai-skills
cd personal-ai-skills
python3 tools/install_end_to_end.py --verify
python3 tools/install_end_to_end.py --tool codex
```

Review the target and apply the same selection:

```sh
python3 tools/install_end_to_end.py --tool codex --apply
```

Codex and Cursor use the shared `~/.agents/skills/end-to-end` destination, so installing for both is unnecessary. For Claude Code use `--tool claude`; check its existing discovery paths first to avoid a second registration. The installer copies only this package, verifies file hashes and executable flags, and never replaces an existing different skill or symlink. An identical copy is unchanged on repeat runs.

See [the selective setup guide](docs/end-to-end.md) for other destinations, isolated tests, existing installations, updates, and limits. Give an agent [AGENT_SETUP.md](AGENT_SETUP.md) to have it carry out the same bounded setup.

## Use it

Open a fresh assistant session and select `end-to-end`, or give the assistant the package folder and ask it to read `SKILL.md`. Describe the result you want in ordinary language. For example:

- “Explain this decision and recommend a next step.”
- “Improve this page, keeping the existing brand and behavior.”
- “Turn these notes into a study guide with worked practice.”
- “Find the bug, fix it, and show evidence that the fix works.”

Plan-only, read-only, prototype, and draft requests remain in that scope. The workflow does not authorize sending, committing, publishing, deploying, purchases, account changes, or installing dependencies.

## Check the package

```sh
python3 tools/install_end_to_end.py --verify
python3 skills/end-to-end/scripts/check-workflow-links.py
python3 skills/end-to-end/scripts/check-workflow-links.py --self-test
python3 skills/end-to-end/tests/readiness_gate.py --self-test
python3 skills/end-to-end/scripts/ready_frontier.py --self-test
python3 -m unittest discover -s tools -p 'test_*.py' -v
```

These check packaging, installation safeguards, relative references, evidence records, and readiness logic. They do not establish that every assistant loads the skill or that a downstream product works. Test the actual task in its intended host.

## Historical archive

The previous collection remains intact under `bundles`, `inventory.json`, and the [catalog](docs/catalog.md). It is optional reference and rollback material, not a dependency of end-to-end. The October 6 snapshot recorded 5,334 registrations and 1,739 distinct payloads; those counts describe that archive, not the curated package.

[ARCHIVE.md](ARCHIVE.md) preserves the former full-install and sync workflow. Do not run the archive exporter or full sharing tool as part of the default setup: they enumerate the wider installed collection. No old bundle, variant, inventory entry, or standalone skill is removed by this change.

## Privacy and rights

Keep this repository private. The portable package excludes private transcripts, bookmark exports, research-activity counts, credentials, machine-local reports, and installation state. Public attribution and the relevant notices remain in [its source notes](skills/end-to-end/references/sources.md).

There is no collection-wide license. Source availability is not permission to redistribute third-party skills. Read [RIGHTS.md](RIGHTS.md) before sharing outside this private repository.
