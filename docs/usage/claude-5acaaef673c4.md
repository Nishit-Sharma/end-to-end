# benchmark-testing

Create and launch benchmark test projects to exercise vercel-plugin skill injection across realistic scenarios. Sets up isolated directories, installs the plugin, and spawns WezTerm panes running Claude Code with crafted prompts.

Read the [complete installed instructions](../../bundles/7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23/.claude/skills/benchmark-testing/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $benchmark-testing for <your task and constraints>.`
- Cursor or Claude Code: `/benchmark-testing <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/plugins/marketplaces/vercel/.claude/skills/benchmark-testing`.
- Resolved source: `~/.claude/plugins/marketplaces/vercel/.claude/skills/benchmark-testing`.
- Package source: `~/.claude/plugins/marketplaces/vercel`.
- Upstream repository: https://github.com/vercel/vercel-plugin.
- Stable archive entry: `claude-5acaaef673c4`.
- Skill content SHA-256: `d151b415810d2fd476f9dc86ae9f94af7e0129e84bf889dca949bb5ff4e0ed71`.
- Support bundle: `7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-5acaaef673c4
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
