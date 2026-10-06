# review-bugbot

Review code changes with Bugbot subagent.

Read the [complete installed instructions](../../bundles/0462add5a79c4b4e09ea7041d9f8cdc9f4c577016a7f12794035a040fbe43bfc/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $review-bugbot for <your task and constraints>.`
- Cursor or Claude Code: `/review-bugbot <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/review-bugbot`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/0462add5a79c4b4e09ea7041d9f8cdc9f4c577016a7f12794035a040fbe43bfc`.
- Package source: `~/.local/share/personal-ai-skills/bundles/0462add5a79c4b4e09ea7041d9f8cdc9f4c577016a7f12794035a040fbe43bfc`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-4fee33fe2c4c`.
- Skill content SHA-256: `0462add5a79c4b4e09ea7041d9f8cdc9f4c577016a7f12794035a040fbe43bfc`.
- Support bundle: `0462add5a79c4b4e09ea7041d9f8cdc9f4c577016a7f12794035a040fbe43bfc`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-4fee33fe2c4c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
