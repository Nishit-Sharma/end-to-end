# review-bugbot

Review code changes with Bugbot subagent.

Read the [complete installed instructions](../../bundles/0462add5a79c4b4e09ea7041d9f8cdc9f4c577016a7f12794035a040fbe43bfc/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $review-bugbot for <your task and constraints>.`
- Cursor or Claude Code: `/review-bugbot <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/skills-cursor/review-bugbot`.
- Resolved source: `~/.cursor/skills-cursor/review-bugbot`.
- Package source: `~/.cursor/skills-cursor/review-bugbot`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-5e3a65a15ac6`.
- Skill content SHA-256: `0462add5a79c4b4e09ea7041d9f8cdc9f4c577016a7f12794035a040fbe43bfc`.
- Support bundle: `0462add5a79c4b4e09ea7041d9f8cdc9f4c577016a7f12794035a040fbe43bfc`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-5e3a65a15ac6
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a host-managed built-in. Prefer the built-in from the destination app; this archived copy documents the installed version.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
