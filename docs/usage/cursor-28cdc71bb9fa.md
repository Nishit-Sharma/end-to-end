# deslop

Remove AI-generated code slop and clean up code style

Read the [complete installed instructions](../../bundles/8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5/skills/deslop/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $deslop for <your task and constraints>.`
- Cursor or Claude Code: `/deslop <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/skills/deslop`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/skills/deslop`.
- Package source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-28cdc71bb9fa`.
- Skill content SHA-256: `0f162fead13bfaa8dcaf128857d8b45867dec3e3597c2b0538828996a74b2dea`.
- Support bundle: `8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-28cdc71bb9fa
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


