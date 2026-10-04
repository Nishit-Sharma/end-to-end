# open-gstack-browser

Launch GStack Browser — AI-controlled Chromium with the sidebar extension baked in.

Read the [complete installed instructions](../../bundles/39b0efa81c01d7810e3b2b3d7f2778806f347392cfdf2b13789748f4a552bf1c/open-gstack-browser/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $open-gstack-browser for <your task and constraints>.`
- Cursor or Claude Code: `/open-gstack-browser <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/gstack/open-gstack-browser`.
- Resolved source: `~/.agents/skills/gstack/open-gstack-browser`.
- Package source: `~/.agents/skills/gstack`.
- Upstream repository: https://github.com/garrytan/gstack.
- Stable archive entry: `shared-64ebd0ed84a8`.
- Skill content SHA-256: `fa28e29db0e5b2c20d5f064f022c12409be5c32e7c2aad2012c5e0f441fd3cdd`.
- Support bundle: `39b0efa81c01d7810e3b2b3d7f2778806f347392cfdf2b13789748f4a552bf1c`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-64ebd0ed84a8
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
