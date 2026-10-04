# triage

Move issues and external PRs through a state machine of triage roles, categorise, verify, grill if needed, and write agent-ready briefs.

Read the [complete installed instructions](../../bundles/4135156b8c3ef623a036b594c8547d6a2f900dca4bfb7bf7fbc21f68e0cdc4d7/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $triage for <your task and constraints>.`
- Cursor or Claude Code: `/triage <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/skills/triage`.
- Resolved source: `~/.agents/skills/triage`.
- Package source: `~/.agents/skills/triage`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-fa10a379c323`.
- Skill content SHA-256: `4135156b8c3ef623a036b594c8547d6a2f900dca4bfb7bf7fbc21f68e0cdc4d7`.
- Support bundle: `4135156b8c3ef623a036b594c8547d6a2f900dca4bfb7bf7fbc21f68e0cdc4d7`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-fa10a379c323
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
