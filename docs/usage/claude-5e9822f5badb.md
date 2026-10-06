# choose-zoom-approach

Use when choosing architecture.

Read the [complete installed instructions](../../bundles/04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8/skills/choose-zoom-approach/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $choose-zoom-approach for <your task and constraints>.`
- Cursor or Claude Code: `/choose-zoom-approach <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/choose-zoom-approach`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8/skills/choose-zoom-approach`.
- Package source: `~/.local/share/personal-ai-skills/bundles/04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-5e9822f5badb`.
- Skill content SHA-256: `ee985d9ad12c585792c39a75f42c02de152e53813c08bffbf8873d7ad7e059b2`.
- Support bundle: `04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-5e9822f5badb
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
