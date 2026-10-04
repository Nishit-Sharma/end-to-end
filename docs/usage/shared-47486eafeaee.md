# ponytail-audit

Whole-repo audit for over-engineering. Like ponytail-review, but scans the entire codebase instead of a diff: a ranked list of what to delete, simplify, or replace with stdlib/native equivalents. Use when the user says "audit this codebase", "audit for over-engineering", "what can I delete from this repo", "find bloat", "ponytail-audit", or "/ponytail-audit". One-shot report, does not apply fixes.

Read the [complete installed instructions](../../bundles/89f4a7645f82ec8595f94c66da15e6abf0041949ba999f7371c10547e46fb7ab/skills/ponytail-audit/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ponytail-audit for <your task and constraints>.`
- Cursor or Claude Code: `/ponytail-audit <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/ponytail-audit__codex-cache__ponytail__ponytail__4.9.0`.
- Resolved source: `~/.codex/plugins/cache/ponytail/ponytail/1.0.0/skills/ponytail-audit`.
- Package source: `~/.codex/plugins/cache/ponytail/ponytail/1.0.0`.
- Upstream repository: https://github.com/DietrichGebert/ponytail.
- Stable archive entry: `shared-47486eafeaee`.
- Skill content SHA-256: `3e66c8f8a3371a0539fc425114a98b130a0344c49a064f33e863e4efed94a9e5`.
- Support bundle: `89f4a7645f82ec8595f94c66da15e6abf0041949ba999f7371c10547e46fb7ab`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-47486eafeaee
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


