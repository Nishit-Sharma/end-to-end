# ponytail-help

Quick reference for ponytail's modes, skills, and commands. One-shot display.

Read the [complete installed instructions](../../bundles/498cc7b0c4bd63b1b97b9a8f797f123efed43abee43e7cee6fbf1da9d2a5f7da/.openclaw/skills/ponytail-help/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ponytail-help for <your task and constraints>.`
- Cursor or Claude Code: `/ponytail-help <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/ponytail-help__source____Users__sharm1__.codex__.tmp__marketplaces__ponytail__.openclaw__skills`.
- Resolved source: `~/.codex/.tmp/marketplaces/ponytail/.openclaw/skills/ponytail-help`.
- Package source: `~/.codex/.tmp/marketplaces/ponytail`.
- Upstream repository: https://github.com/DietrichGebert/ponytail.
- Stable archive entry: `shared-f862ae8ca64a`.
- Skill content SHA-256: `4a4feeec1e3cd39aca1484adec298070fcb232d665af7d0cfd5f8ea4766b11fe`.
- Support bundle: `498cc7b0c4bd63b1b97b9a8f797f123efed43abee43e7cee6fbf1da9d2a5f7da`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-f862ae8ca64a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
