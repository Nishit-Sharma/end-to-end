# sites-hosting

Host websites with Sites. Use after `sites-building` to publish new sites and edits, for requested website publishing or deployment, or for hosting management. A project containing `.openai/hosting.json` uses Sites hosting only when the current request concerns that Site. Publishing an npm package or standalone asset is not website publishing. Honor an explicit request to use another hosting provider.

Read the [complete installed instructions](../../bundles/3ed0ac7286b39bdeb7544c69a7e45e8c44e756c9d5b3c074c8be0e8f5e4364ab/skills/sites-hosting/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $sites-hosting for <your task and constraints>.`
- Cursor or Claude Code: `/sites-hosting <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/sites-hosting__codex-bundled__openai-bundled__plugins__sites`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/sites/0.1.75/skills/sites-hosting`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/sites/0.1.75`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-60a6a30823fe`.
- Skill content SHA-256: `c59a44d364590dda6ba7507faef1071e97a2f86228c53ddfde99762c131a7967`.
- Support bundle: `3ed0ac7286b39bdeb7544c69a7e45e8c44e756c9d5b3c074c8be0e8f5e4364ab`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-60a6a30823fe
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
