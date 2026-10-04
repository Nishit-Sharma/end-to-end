# grill-me

A relentless interview to sharpen a plan or design.

Read the [complete installed instructions](../../bundles/51db68d192bdcc9825eec7faa7e2322bc48e3f3215b4a95829d61c2faee801c0/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $grill-me for <your task and constraints>.`
- Cursor or Claude Code: `/grill-me <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.claude/skills/grill-me`.
- Resolved source: `~/.agents/skills/grill-me`.
- Package source: `~/.agents/skills/grill-me`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-74bfc59616d8`.
- Skill content SHA-256: `51db68d192bdcc9825eec7faa7e2322bc48e3f3215b4a95829d61c2faee801c0`.
- Support bundle: `51db68d192bdcc9825eec7faa7e2322bc48e3f3215b4a95829d61c2faee801c0`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-74bfc59616d8
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
