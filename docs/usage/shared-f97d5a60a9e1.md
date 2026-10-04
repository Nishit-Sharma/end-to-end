# sentry

Use when the user asks to inspect Sentry issues or events, summarize recent production errors, or pull basic Sentry health data via the Sentry CLI; perform read-only queries using the `sentry` command.

Read the [complete installed instructions](../../bundles/6e32693b5c6805cde2217e9b0487f4429fd2c0aede8d825b33643e9fe6f1b4f9/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $sentry for <your task and constraints>.`
- Cursor or Claude Code: `/sentry <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/sentry__source____Users__sharm1__.codex__vendor_imports__skills__skills__.curated`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/sentry`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/sentry`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-f97d5a60a9e1`.
- Skill content SHA-256: `6e32693b5c6805cde2217e9b0487f4429fd2c0aede8d825b33643e9fe6f1b4f9`.
- Support bundle: `6e32693b5c6805cde2217e9b0487f4429fd2c0aede8d825b33643e9fe6f1b4f9`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-f97d5a60a9e1
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


