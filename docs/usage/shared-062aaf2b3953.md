# onboard

Use /onboard for a focused Cursor onboarding flow that learns basic preferences, picks a first goal, and routes the user to the right next action.

Read the [complete installed instructions](../../bundles/e35d279ab668a0e2437297abfbdd8c3a90903d5bc0a60cf0e136740b135e8ce7/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $onboard for <your task and constraints>.`
- Cursor or Claude Code: `/onboard <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/skills/onboard`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/e35d279ab668a0e2437297abfbdd8c3a90903d5bc0a60cf0e136740b135e8ce7`.
- Package source: `~/.local/share/personal-ai-skills/bundles/e35d279ab668a0e2437297abfbdd8c3a90903d5bc0a60cf0e136740b135e8ce7`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-062aaf2b3953`.
- Skill content SHA-256: `e35d279ab668a0e2437297abfbdd8c3a90903d5bc0a60cf0e136740b135e8ce7`.
- Support bundle: `e35d279ab668a0e2437297abfbdd8c3a90903d5bc0a60cf0e136740b135e8ce7`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-062aaf2b3953
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
