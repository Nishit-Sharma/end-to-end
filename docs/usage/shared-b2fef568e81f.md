# settings-precedence

VS Code settings precedence rules and common pitfalls. Essential for any code that reads or writes settings. Covers getConfiguration scope, inspect() vs get(), and multi-workspace handling.

Read the [complete installed instructions](../../bundles/95eea09fb4151841074f019e684c8cf6dc4797975b2f80a64f0f7eb9b9fdac85/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $settings-precedence for <your task and constraints>.`
- Cursor or Claude Code: `/settings-precedence <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/settings-precedence`.
- Resolved source: `~/.cursor/extensions/ms-python.vscode-python-envs-1.38.0-universal/.github/skills/settings-precedence`.
- Package source: `~/.cursor/extensions/ms-python.vscode-python-envs-1.38.0-universal/.github/skills/settings-precedence`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-b2fef568e81f`.
- Skill content SHA-256: `95eea09fb4151841074f019e684c8cf6dc4797975b2f80a64f0f7eb9b9fdac85`.
- Support bundle: `95eea09fb4151841074f019e684c8cf6dc4797975b2f80a64f0f7eb9b9fdac85`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-b2fef568e81f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
