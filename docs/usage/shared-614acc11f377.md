# unit-economics

Bottoms-up unit economics decomposition for any public company

Read the [complete installed instructions](../../bundles/06bb531e656bbeab9dd86d30dc1bc50e318efeef3a4bede947e380bb1249097c/skills/unit-economics/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $unit-economics for <your task and constraints>.`
- Cursor or Claude Code: `/unit-economics <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/unit-economics`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/daloopa/skills/unit-economics`.
- Package source: `~/.codex/.tmp/plugins/plugins/daloopa`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-614acc11f377`.
- Skill content SHA-256: `fc73cb0c5c1a787146c6c332b6be92d5b0c681d3f6e26cc01d0d8718da1e1c22`.
- Support bundle: `06bb531e656bbeab9dd86d30dc1bc50e318efeef3a4bede947e380bb1249097c`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-614acc11f377
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


