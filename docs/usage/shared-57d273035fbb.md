# ponytail-debt

Harvest every ponytail: shortcut comment into one debt ledger, so deferrals get tracked instead of forgotten. One-shot report.

Read the [complete installed instructions](../../bundles/89f4a7645f82ec8595f94c66da15e6abf0041949ba999f7371c10547e46fb7ab/.openclaw/skills/ponytail-debt/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ponytail-debt for <your task and constraints>.`
- Cursor or Claude Code: `/ponytail-debt <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/ponytail-debt`.
- Resolved source: `~/.codex/plugins/cache/ponytail/ponytail/1.0.0/.openclaw/skills/ponytail-debt`.
- Package source: `~/.codex/plugins/cache/ponytail/ponytail/1.0.0`.
- Upstream repository: https://github.com/DietrichGebert/ponytail.
- Stable archive entry: `shared-57d273035fbb`.
- Skill content SHA-256: `c415274d5d5ce71f4ae2fa393c9bdcf34e9e67a81721d3a818a4ef73ede3ded9`.
- Support bundle: `89f4a7645f82ec8595f94c66da15e6abf0041949ba999f7371c10547e46fb7ab`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-57d273035fbb
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


