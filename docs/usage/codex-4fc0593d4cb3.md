# control-chrome

Control the user's Chrome browser for tasks that depend on existing Chrome state: tabs, logged-in sessions, or extensions. Prefer purpose-built connectors, APIs, or CLIs when available.

Read the [complete installed instructions](../../bundles/be14242e1f27ba739a094fc7c895e7fd13763625ca36e1b6480592dd46ce4c16/skills/control-chrome/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $control-chrome for <your task and constraints>.`
- Cursor or Claude Code: `/control-chrome <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/bundled-marketplaces/openai-bundled/plugins/chrome/skills/control-chrome`.
- Resolved source: `~/.codex/.tmp/bundled-marketplaces/openai-bundled/plugins/chrome/skills/control-chrome`.
- Package source: `~/.codex/.tmp/bundled-marketplaces/openai-bundled/plugins/chrome`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-4fc0593d4cb3`.
- Skill content SHA-256: `b54c720e97d1964fca356c66bfe61be0fe765709b73edc0c63dbe18d3db136f8`.
- Support bundle: `be14242e1f27ba739a094fc7c895e7fd13763625ca36e1b6480592dd46ce4c16`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-4fc0593d4cb3
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
