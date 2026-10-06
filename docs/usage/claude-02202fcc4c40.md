# claude-handoff

Hand the current conversation off to a fresh background agent that picks up the work immediately.

Read the [complete installed instructions](../../bundles/07e39570c56b1c0125cb27203b57049b8f1ece328ea0a534d4816968265a7afa/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $claude-handoff for <your task and constraints>.`
- Cursor or Claude Code: `/claude-handoff <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.claude/skills/claude-handoff`.
- Resolved source: `~/.agents/skills/claude-handoff`.
- Package source: `~/.agents/skills/claude-handoff`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-02202fcc4c40`.
- Skill content SHA-256: `07e39570c56b1c0125cb27203b57049b8f1ece328ea0a534d4816968265a7afa`.
- Support bundle: `07e39570c56b1c0125cb27203b57049b8f1ece328ea0a534d4816968265a7afa`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-02202fcc4c40
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
