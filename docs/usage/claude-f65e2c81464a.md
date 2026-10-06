# review-agent

Perform a read-only, defect-first review of a specified code change and return every actionable finding. Use when another agent delegates review of uncommitted changes, a base-branch diff, a commit, or custom review instructions.

Read the [complete installed instructions](../../bundles/d908c0f1c6be4f369132178d1dfbc4293ca1f91bd1794e2cd38b0dd50723a5b6/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $review-agent for <your task and constraints>.`
- Cursor or Claude Code: `/review-agent <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/review-agent`.
- Resolved source: `~/.codex/skills/.system/review-agent`.
- Package source: `~/.codex/skills/.system/review-agent`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-f65e2c81464a`.
- Skill content SHA-256: `d908c0f1c6be4f369132178d1dfbc4293ca1f91bd1794e2cd38b0dd50723a5b6`.
- Support bundle: `d908c0f1c6be4f369132178d1dfbc4293ca1f91bd1794e2cd38b0dd50723a5b6`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-f65e2c81464a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
