# diagnosing-bugs

Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow.

Read the [complete installed instructions](../../bundles/a8a9930e076ccac71b49d08fc023787e6440680f3381c55152610beb591ffc7a/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $diagnosing-bugs for <your task and constraints>.`
- Cursor or Claude Code: `/diagnosing-bugs <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/diagnosing-bugs`.
- Resolved source: `~/.agents/skills/diagnosing-bugs`.
- Package source: `~/.agents/skills/diagnosing-bugs`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-431f9be41f75`.
- Skill content SHA-256: `a8a9930e076ccac71b49d08fc023787e6440680f3381c55152610beb591ffc7a`.
- Support bundle: `a8a9930e076ccac71b49d08fc023787e6440680f3381c55152610beb591ffc7a`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-431f9be41f75
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
