# inflection

Auto-detect biggest acceleration/deceleration inflections across all

Read the [complete installed instructions](../../bundles/06bb531e656bbeab9dd86d30dc1bc50e318efeef3a4bede947e380bb1249097c/skills/inflection/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $inflection for <your task and constraints>.`
- Cursor or Claude Code: `/inflection <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/daloopa/skills/inflection`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/daloopa/skills/inflection`.
- Package source: `~/.codex/.tmp/plugins/plugins/daloopa`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-868934dbfb58`.
- Skill content SHA-256: `585f2cc79a46c7d96316eeb1dffff13995937f4564d100994728e7a9692b81fa`.
- Support bundle: `06bb531e656bbeab9dd86d30dc1bc50e318efeef3a4bede947e380bb1249097c`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-868934dbfb58
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
