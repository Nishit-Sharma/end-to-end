# record-and-replay

Record the user's actions on their Mac with Record & Replay, and turn it into a reusable ChatGPT skill from the captured event stream.

Read the [complete installed instructions](../../bundles/b1ba7df0494b5e6c70c9f042f0371eb9e45964fab74a23ad984385a4a5d10104/skills/record-and-replay/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $record-and-replay for <your task and constraints>.`
- Cursor or Claude Code: `/record-and-replay <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/bundled-marketplaces/openai-bundled/plugins/record-and-replay/skills/record-and-replay`.
- Resolved source: `~/.codex/.tmp/bundled-marketplaces/openai-bundled/plugins/record-and-replay/skills/record-and-replay`.
- Package source: `~/.codex/.tmp/bundled-marketplaces/openai-bundled/plugins/record-and-replay`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-d60f11b9d7fd`.
- Skill content SHA-256: `877ae161574245ea0cfbbfae9b20686b79b56b3a0411ba26dd51673cc229f1d2`.
- Support bundle: `b1ba7df0494b5e6c70c9f042f0371eb9e45964fab74a23ad984385a4a5d10104`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-d60f11b9d7fd
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
