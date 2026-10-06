# industry

Cross-company industry comparison across multiple tickers

Read the [complete installed instructions](../../bundles/06bb531e656bbeab9dd86d30dc1bc50e318efeef3a4bede947e380bb1249097c/skills/industry/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $industry for <your task and constraints>.`
- Cursor or Claude Code: `/industry <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/daloopa/skills/industry`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/daloopa/skills/industry`.
- Package source: `~/.codex/.tmp/plugins/plugins/daloopa`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-1d09ea46e9c5`.
- Skill content SHA-256: `b272e9419fb5c537138e091db325a8d11d7d9e857631b07d886215baeb4c2b1d`.
- Support bundle: `06bb531e656bbeab9dd86d30dc1bc50e318efeef3a4bede947e380bb1249097c`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-1d09ea46e9c5
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
