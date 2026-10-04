# handoff

Compact the current conversation into a handoff document for another agent to pick up.

Read the [complete installed instructions](../../bundles/eb5c275697d6cbd6392e1154966e9f202fa0fd4ecc2ac9d401e5c63882bd8ef4/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $handoff for <your task and constraints>.`
- Cursor or Claude Code: `/handoff <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.claude/skills/handoff`.
- Resolved source: `~/.agents/skills/handoff`.
- Package source: `~/.agents/skills/handoff`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-4e2efd2dc225`.
- Skill content SHA-256: `eb5c275697d6cbd6392e1154966e9f202fa0fd4ecc2ac9d401e5c63882bd8ef4`.
- Support bundle: `eb5c275697d6cbd6392e1154966e9f202fa0fd4ecc2ac9d401e5c63882bd8ef4`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-4e2efd2dc225
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
