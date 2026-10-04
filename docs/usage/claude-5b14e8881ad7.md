# triage

Move issues and external PRs through a state machine of triage roles, categorise, verify, grill if needed, and write agent-ready briefs.

Read the [complete installed instructions](../../bundles/8560052ac1efbffbd75bc095a79fd5d69ce8e581a0ca04f9f4a6f3d6f4ba7389/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $triage for <your task and constraints>.`
- Cursor or Claude Code: `/triage <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.claude/skills/triage`.
- Resolved source: `~/.agents/skills/triage`.
- Package source: `~/.agents/skills/triage`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-5b14e8881ad7`.
- Skill content SHA-256: `8560052ac1efbffbd75bc095a79fd5d69ce8e581a0ca04f9f4a6f3d6f4ba7389`.
- Support bundle: `8560052ac1efbffbd75bc095a79fd5d69ce8e581a0ca04f9f4a6f3d6f4ba7389`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-5b14e8881ad7
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
