# working-capital

Cash conversion cycle, earnings quality, and working capital deep-dive

Read the [complete installed instructions](../../bundles/06bb531e656bbeab9dd86d30dc1bc50e318efeef3a4bede947e380bb1249097c/skills/working-capital/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $working-capital for <your task and constraints>.`
- Cursor or Claude Code: `/working-capital <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/working-capital`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/daloopa/skills/working-capital`.
- Package source: `~/.codex/.tmp/plugins/plugins/daloopa`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-5be5dd2fdec9`.
- Skill content SHA-256: `ef7281e204a1ea034945f606694a557695d0d292844aa71a5003850a5bd86aad`.
- Support bundle: `06bb531e656bbeab9dd86d30dc1bc50e318efeef3a4bede947e380bb1249097c`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-5be5dd2fdec9
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
