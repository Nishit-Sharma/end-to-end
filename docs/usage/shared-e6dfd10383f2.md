# sites-building

Use Sites when the user wants a complete website built for them, such as a landing page, portfolio, dashboard, portal, tracker, hub, or internal tool, or wants to modify a website built with Sites. Do not use for development work in other web projects unless the user explicitly requests Sites.

Read the [complete installed instructions](../../bundles/3ed0ac7286b39bdeb7544c69a7e45e8c44e756c9d5b3c074c8be0e8f5e4364ab/skills/sites-building/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $sites-building for <your task and constraints>.`
- Cursor or Claude Code: `/sites-building <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/sites-building__codex__openai-curated-remote__sites__5c2301b8`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/sites/0.1.75/skills/sites-building`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/sites/0.1.75`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-e6dfd10383f2`.
- Skill content SHA-256: `0519d32e876c693054a3ac68c622438e46937569b8924f90e7292cb1e4501916`.
- Support bundle: `3ed0ac7286b39bdeb7544c69a7e45e8c44e756c9d5b3c074c8be0e8f5e4364ab`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-e6dfd10383f2
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
