# ponytail-audit

Audit the whole repo for over-engineering. A ranked list of what to delete, simplify, or replace with stdlib or native features.

Read the [complete installed instructions](../../bundles/498cc7b0c4bd63b1b97b9a8f797f123efed43abee43e7cee6fbf1da9d2a5f7da/.openclaw/skills/ponytail-audit/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ponytail-audit for <your task and constraints>.`
- Cursor or Claude Code: `/ponytail-audit <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/ponytail-audit__source____Users__sharm1__.codex__.tmp__marketplaces__ponytail__.openclaw__skills`.
- Resolved source: `~/.codex/.tmp/marketplaces/ponytail/.openclaw/skills/ponytail-audit`.
- Package source: `~/.codex/.tmp/marketplaces/ponytail`.
- Upstream repository: https://github.com/DietrichGebert/ponytail.
- Stable archive entry: `shared-2160a3dec976`.
- Skill content SHA-256: `7516732a8f5350b77007aa3ebcdb7322eb30d065e9258530be7112ca0eff586b`.
- Support bundle: `498cc7b0c4bd63b1b97b9a8f797f123efed43abee43e7cee6fbf1da9d2a5f7da`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-2160a3dec976
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
