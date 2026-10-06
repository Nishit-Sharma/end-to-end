# earnings-flash

Rapid first-read earnings flash for a given company

Read the [complete installed instructions](../../bundles/06bb531e656bbeab9dd86d30dc1bc50e318efeef3a4bede947e380bb1249097c/skills/earnings-flash/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $earnings-flash for <your task and constraints>.`
- Cursor or Claude Code: `/earnings-flash <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/earnings-flash`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/daloopa/skills/earnings-flash`.
- Package source: `~/.codex/.tmp/plugins/plugins/daloopa`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-f308d37aa0c1`.
- Skill content SHA-256: `a62dd62cebf1e7c1f20adbe25c845dbd470d6f34e549f46c4e178c1ab3fca148`.
- Support bundle: `06bb531e656bbeab9dd86d30dc1bc50e318efeef3a4bede947e380bb1249097c`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-f308d37aa0c1
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
