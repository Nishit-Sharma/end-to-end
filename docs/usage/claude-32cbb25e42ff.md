# pets

List, inspect, select, download, or delete animated pets in ChatGPT Work mode. Use for an explicit pet in ChatGPT or established ChatGPT Pets context. Exclude real-world and other-app pets; clarify before invoking.

Read the [complete installed instructions](../../bundles/2f1e59f622ebce341efb8d0218bbbea14bf65506d57d5bd65b6e605a8c635840/skills/pets/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $pets for <your task and constraints>.`
- Cursor or Claude Code: `/pets <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/pets`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/2f1e59f622ebce341efb8d0218bbbea14bf65506d57d5bd65b6e605a8c635840/skills/pets`.
- Package source: `~/.local/share/personal-ai-skills/bundles/2f1e59f622ebce341efb8d0218bbbea14bf65506d57d5bd65b6e605a8c635840`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-32cbb25e42ff`.
- Skill content SHA-256: `bf4cd7b87d90cf6dff850442919955b14be9a4fe647e5e7c231d3f95b74d2bf8`.
- Support bundle: `2f1e59f622ebce341efb8d0218bbbea14bf65506d57d5bd65b6e605a8c635840`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-32cbb25e42ff
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
