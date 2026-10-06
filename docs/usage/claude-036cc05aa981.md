# huggingface-trackio

Track and visualize ML training experiments with Trackio. Use when logging metrics during training (Python API), firing alerts for training diagnostics, or retrieving/analyzing logged metrics (CLI). Supports real-time dashboard visualization, alerts with webhooks, HF Space syncing, and JSON output for automation.

Read the [complete installed instructions](../../bundles/ab6058e196942f12f4c215fc137ca86f6b527a8c01e8fb1c095d9edf4dcd7465/skills/trackio/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $huggingface-trackio for <your task and constraints>.`
- Cursor or Claude Code: `/huggingface-trackio <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/huggingface-trackio`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/hugging-face/skills/trackio`.
- Package source: `~/.codex/.tmp/plugins/plugins/hugging-face`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-036cc05aa981`.
- Skill content SHA-256: `0127a9476a290b4c9027584c586ce52986dfa9de54304208321145ca3ac73ebf`.
- Support bundle: `ab6058e196942f12f4c215fc137ca86f6b527a8c01e8fb1c095d9edf4dcd7465`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-036cc05aa981
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
