# sites

Use Sites when the user wants a website built for them (including a landing page, portfolio, dashboard, portal, tracker, hub, game, event registration, or tool), requests changes to a website already built with Sites, wants to publish a website with Sites, or wants to manage Sites hosting.

Read the [complete installed instructions](../../bundles/f61839abdebd82b5cb9ce3abd74c10ffe60f8bc55b180bb256aa117eb2b56824/skills/sites/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $sites for <your task and constraints>.`
- Cursor or Claude Code: `/sites <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/sites`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/f61839abdebd82b5cb9ce3abd74c10ffe60f8bc55b180bb256aa117eb2b56824/skills/sites`.
- Package source: `~/.local/share/personal-ai-skills/bundles/f61839abdebd82b5cb9ce3abd74c10ffe60f8bc55b180bb256aa117eb2b56824`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-483416b5efd1`.
- Skill content SHA-256: `ce636993548106b249236a51471ba70e61905a0758dc97ef650fc41be8f0616d`.
- Support bundle: `f61839abdebd82b5cb9ce3abd74c10ffe60f8bc55b180bb256aa117eb2b56824`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-483416b5efd1
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
