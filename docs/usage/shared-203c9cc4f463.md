# visualize

Create visualizations and interactive tools directly in conversation. Proactively use to show how something works; explore 'what happens when', 'what changes', or 'help me understand'; compare or inspect; create simulations, maps, charts, graphs, and mockups. Use standard tools for static scientific figures.

Read the [complete installed instructions](../../bundles/1c29ae801cb0b84746b316aca12ceeab8f26f2824569d568db7f05deedb794d2/skills/visualize/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $visualize for <your task and constraints>.`
- Cursor or Claude Code: `/visualize <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/visualize__codex-bundled__openai-bundled__plugins__visualize`.
- Resolved source: `~/.codex/plugins/cache/openai-bundled/visualize/1.0.46/skills/visualize`.
- Package source: `~/.codex/plugins/cache/openai-bundled/visualize/1.0.46`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-203c9cc4f463`.
- Skill content SHA-256: `5f0da474d136ad3ee944f3e788893bb31a005645018b6d8b43ac05c2db972b48`.
- Support bundle: `1c29ae801cb0b84746b316aca12ceeab8f26f2824569d568db7f05deedb794d2`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-203c9cc4f463
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
