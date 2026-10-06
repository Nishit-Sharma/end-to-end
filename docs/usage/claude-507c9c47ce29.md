# bull-bear

Bull/bear/base case scenario framework for a given company

Read the [complete installed instructions](../../bundles/06bb531e656bbeab9dd86d30dc1bc50e318efeef3a4bede947e380bb1249097c/skills/bull-bear/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $bull-bear for <your task and constraints>.`
- Cursor or Claude Code: `/bull-bear <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/bull-bear`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/daloopa/skills/bull-bear`.
- Package source: `~/.codex/.tmp/plugins/plugins/daloopa`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-507c9c47ce29`.
- Skill content SHA-256: `74aa805fff16db8c66909a4ab1da65ad08a66b3f02a6398604fafa57c96f9f7c`.
- Support bundle: `06bb531e656bbeab9dd86d30dc1bc50e318efeef3a4bede947e380bb1249097c`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-507c9c47ce29
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
