# ask-matt

Ask which skill or flow fits your situation. A router over the skills in this repo.

Read the [complete installed instructions](../../bundles/6a55f8985c12f18cc0ce925532a14625ad7de89a244b5d36375d8041e26be733/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ask-matt for <your task and constraints>.`
- Cursor or Claude Code: `/ask-matt <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.claude/skills/ask-matt`.
- Resolved source: `~/.agents/skills/ask-matt`.
- Package source: `~/.agents/skills/ask-matt`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-6f0a916a53f2`.
- Skill content SHA-256: `6a55f8985c12f18cc0ce925532a14625ad7de89a244b5d36375d8041e26be733`.
- Support bundle: `6a55f8985c12f18cc0ce925532a14625ad7de89a244b5d36375d8041e26be733`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-6f0a916a53f2
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
