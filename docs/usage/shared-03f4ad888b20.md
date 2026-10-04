# diagnosing-bugs

Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow.

Read the [complete installed instructions](../../bundles/4a338a34da00b1e7ae8d3ab50e4923e6423d4bc8f940f7ee2f4f6ea8ac691f50/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $diagnosing-bugs for <your task and constraints>.`
- Cursor or Claude Code: `/diagnosing-bugs <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/diagnosing-bugs`.
- Resolved source: `~/.agents/skills/diagnosing-bugs`.
- Package source: `~/.agents/skills/diagnosing-bugs`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-03f4ad888b20`.
- Skill content SHA-256: `4a338a34da00b1e7ae8d3ab50e4923e6423d4bc8f940f7ee2f4f6ea8ac691f50`.
- Support bundle: `4a338a34da00b1e7ae8d3ab50e4923e6423d4bc8f940f7ee2f4f6ea8ac691f50`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-03f4ad888b20
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
