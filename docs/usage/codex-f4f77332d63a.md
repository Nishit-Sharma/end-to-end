# linear

Manage issues, projects & team workflows in Linear. Use when the user wants to read, create or updates tickets in Linear.

Read the [complete installed instructions](../../bundles/aa5b3100d4256d6cc53d3751c710b95b19b3d6fb3cfd54d3646bf50a93adc0e1/skills/linear/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $linear for <your task and constraints>.`
- Cursor or Claude Code: `/linear <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/linear/skills/linear`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/linear/skills/linear`.
- Package source: `~/.codex/.tmp/plugins/plugins/linear`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-f4f77332d63a`.
- Skill content SHA-256: `938a0530950a276ae0a0bdde3ef20e12408c1b1f7bb5fb0b1c82dce41682eeff`.
- Support bundle: `aa5b3100d4256d6cc53d3751c710b95b19b3d6fb3cfd54d3646bf50a93adc0e1`.
- Notices: `skills/linear/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-f4f77332d63a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
