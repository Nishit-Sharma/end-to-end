# ponytail

Forces the laziest solution that actually works, simplest, shortest, most minimal. Channels a senior dev who has seen everything: question whether the task needs to exist at all (YAGNI), reach for the standard library before custom code, native platform features before dependencies, one line before fifty. Supports intensity levels: lite, full (default), ultra. Use on ANY coding task: writing, adding, refactoring, fixing, reviewing, or designing code, and choosing libraries or dependencies. Also use whenever the user says "ponytail", "be lazy", "lazy mode", "simplest solution", "minimal solution", "yagni", "do less", or "shortest path", or complains about over-engineering, bloat, boilerplate, or unnecessary dependencies. Do NOT use for non-coding requests (general knowledge, prose, translation, summaries, recipes).

Read the [complete installed instructions](../../bundles/498cc7b0c4bd63b1b97b9a8f797f123efed43abee43e7cee6fbf1da9d2a5f7da/skills/ponytail/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ponytail for <your task and constraints>.`
- Cursor or Claude Code: `/ponytail <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/ponytail__source____Users__sharm1__.codex__.tmp__marketplaces__ponytail__skills`.
- Resolved source: `~/.codex/.tmp/marketplaces/ponytail/skills/ponytail`.
- Package source: `~/.codex/.tmp/marketplaces/ponytail`.
- Upstream repository: https://github.com/DietrichGebert/ponytail.
- Stable archive entry: `shared-97ad0ed65b4c`.
- Skill content SHA-256: `aa15c47e1c690d871f26b18b380e5723acf48fdd3a87857d4343478d1d10c422`.
- Support bundle: `498cc7b0c4bd63b1b97b9a8f797f123efed43abee43e7cee6fbf1da9d2a5f7da`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-97ad0ed65b4c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
