# control-cli

Build or adapt a local harness to drive, inspect, and profile an interactive CLI or TUI without external services. Use for CLI UX checks, startup regressions, memory leaks, hangs, prompt flows, or terminal demos.

Read the [complete installed instructions](../../bundles/8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5/skills/control-cli/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $control-cli for <your task and constraints>.`
- Cursor or Claude Code: `/control-cli <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/skills/control-cli`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/skills/control-cli`.
- Package source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-f2f1cd65d403`.
- Skill content SHA-256: `86e24b3d404b4557ca339d858581dc98da7fa18500588d5ba1a453846c7f6cfb`.
- Support bundle: `8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-f2f1cd65d403
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
