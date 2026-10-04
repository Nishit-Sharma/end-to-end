# get-pr-comments

Fetch and summarize review comments from the active pull request

Read the [complete installed instructions](../../bundles/8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5/skills/get-pr-comments/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $get-pr-comments for <your task and constraints>.`
- Cursor or Claude Code: `/get-pr-comments <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/skills/get-pr-comments`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/skills/get-pr-comments`.
- Package source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-f53a1826c8bf`.
- Skill content SHA-256: `125c65adc1ced99c8ca3e8d9ddd3e62d636cb2693687d78ed03b7caf049ddc9f`.
- Support bundle: `8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-f53a1826c8bf
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


