# figma-use-slides

This skill helps agents use Figma's use_figma MCP tool in the Slides context. Can be used alongside figma-use which has foundational context for using the use_figma tool.

Read the [complete installed instructions](../../bundles/445245ea6e1edb8bef48142a5a6636a8a6a58475806a3d14ec260039f733a464/skills/figma-use-slides/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-use-slides for <your task and constraints>.`
- Cursor or Claude Code: `/figma-use-slides <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/figma-use-slides`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/figma/skills/figma-use-slides`.
- Package source: `~/.codex/.tmp/plugins/plugins/figma`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-56df2c6d5d44`.
- Skill content SHA-256: `cd320aad16eab269640eb2ff2740fa674cfe9a3730ca604f8b98e0faedade3ac`.
- Support bundle: `445245ea6e1edb8bef48142a5a6636a8a6a58475806a3d14ec260039f733a464`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-56df2c6d5d44
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
