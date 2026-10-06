# review-security

Review code changes with Security Review subagent.

Read the [complete installed instructions](../../bundles/b91adb476aba143cf65994518d38b7554c778dd9c2a3a755db7a7d8eae5c895e/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $review-security for <your task and constraints>.`
- Cursor or Claude Code: `/review-security <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/review-security`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/b91adb476aba143cf65994518d38b7554c778dd9c2a3a755db7a7d8eae5c895e`.
- Package source: `~/.local/share/personal-ai-skills/bundles/b91adb476aba143cf65994518d38b7554c778dd9c2a3a755db7a7d8eae5c895e`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-4e772a3a50a5`.
- Skill content SHA-256: `b91adb476aba143cf65994518d38b7554c778dd9c2a3a755db7a7d8eae5c895e`.
- Support bundle: `b91adb476aba143cf65994518d38b7554c778dd9c2a3a755db7a7d8eae5c895e`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-4e772a3a50a5
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
