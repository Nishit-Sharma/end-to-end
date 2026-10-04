# eve

Build durable backend AI agents with the eve framework. Use when creating, editing, or debugging an eve project — agent instructions, skills, tools, connections, channels, sandboxes, subagents, schedules, or evals.

Read the [complete installed instructions](../../bundles/7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23/skills/eve/upstream/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $eve for <your task and constraints>.`
- Cursor or Claude Code: `/eve <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97/skills/eve/upstream`.
- Resolved source: `~/.cursor/plugins/cache/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97/skills/eve/upstream`.
- Package source: `~/.cursor/plugins/cache/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-e79d1b01f108`.
- Skill content SHA-256: `3d8ab5990cb41516a4efa9dc6fa597473408a4cf15b4e28aa96d68368c49ca48`.
- Support bundle: `7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-e79d1b01f108
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
