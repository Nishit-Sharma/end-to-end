# computer-use

Control local Mac apps through Computer Use for tasks that require reading or operating app UI. Prefer purpose-built connectors, APIs, or CLIs when available.

Read the [complete installed instructions](../../bundles/b6a99c3cea1d23a36d2b94dacc02a71d9a511527803faca1e48bc9bf65559229/skills/computer-use/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $computer-use for <your task and constraints>.`
- Cursor or Claude Code: `/computer-use <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/bundled-marketplaces/openai-bundled/plugins/computer-use/skills/computer-use`.
- Resolved source: `~/.codex/.tmp/bundled-marketplaces/openai-bundled/plugins/computer-use/skills/computer-use`.
- Package source: `~/.codex/.tmp/bundled-marketplaces/openai-bundled/plugins/computer-use`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-7ce6a3365e04`.
- Skill content SHA-256: `67b036b731b6d2b3a0a306ebb823c5aead38027bdd9d21e1c30babda3cd98d0d`.
- Support bundle: `b6a99c3cea1d23a36d2b94dacc02a71d9a511527803faca1e48bc9bf65559229`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-7ce6a3365e04
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
