# ponytail-debt

Harvest every ponytail: shortcut comment into one debt ledger, so deferrals get tracked instead of forgotten. One-shot report.

Read the [complete installed instructions](../../bundles/498cc7b0c4bd63b1b97b9a8f797f123efed43abee43e7cee6fbf1da9d2a5f7da/.openclaw/skills/ponytail-debt/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ponytail-debt for <your task and constraints>.`
- Cursor or Claude Code: `/ponytail-debt <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/ponytail-debt`.
- Resolved source: `~/.codex/plugins/cache/ponytail/ponytail/4.13.0/.openclaw/skills/ponytail-debt`.
- Package source: `~/.codex/plugins/cache/ponytail/ponytail/4.13.0`.
- Upstream repository: https://github.com/DietrichGebert/ponytail.
- Stable archive entry: `shared-57d273035fbb`.
- Skill content SHA-256: `c415274d5d5ce71f4ae2fa393c9bdcf34e9e67a81721d3a818a4ef73ede3ded9`.
- Support bundle: `498cc7b0c4bd63b1b97b9a8f797f123efed43abee43e7cee6fbf1da9d2a5f7da`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-57d273035fbb
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
