# ponytail

Lazy senior dev mode for any coding task (write, refactor, fix, review): YAGNI, stdlib first, no unrequested abstractions. Not for non-coding requests.

Read the [complete installed instructions](../../bundles/498cc7b0c4bd63b1b97b9a8f797f123efed43abee43e7cee6fbf1da9d2a5f7da/.openclaw/skills/ponytail/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ponytail for <your task and constraints>.`
- Cursor or Claude Code: `/ponytail <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/ponytail__source____Users__sharm1__.codex__.tmp__marketplaces__ponytail__.openclaw__skills`.
- Resolved source: `~/.codex/.tmp/marketplaces/ponytail/.openclaw/skills/ponytail`.
- Package source: `~/.codex/.tmp/marketplaces/ponytail`.
- Upstream repository: https://github.com/DietrichGebert/ponytail.
- Stable archive entry: `shared-73f98cf26f61`.
- Skill content SHA-256: `9e1a66aa384d87b3053eea036059275b0576441a3866b2b994939108bafcd8bb`.
- Support bundle: `498cc7b0c4bd63b1b97b9a8f797f123efed43abee43e7cee6fbf1da9d2a5f7da`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-73f98cf26f61
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
