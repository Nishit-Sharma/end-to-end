# earnings-prep

Pre-earnings preparation report for the night before a company reports

Read the [complete installed instructions](../../bundles/06bb531e656bbeab9dd86d30dc1bc50e318efeef3a4bede947e380bb1249097c/skills/earnings-prep/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $earnings-prep for <your task and constraints>.`
- Cursor or Claude Code: `/earnings-prep <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/earnings-prep`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/daloopa/skills/earnings-prep`.
- Package source: `~/.codex/.tmp/plugins/plugins/daloopa`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-0e2d6a07cfe4`.
- Skill content SHA-256: `9e8c82870a1ad978a1a363073ca7cc737dcc4134865df0f82546b7fa7af33de0`.
- Support bundle: `06bb531e656bbeab9dd86d30dc1bc50e318efeef3a4bede947e380bb1249097c`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-0e2d6a07cfe4
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


