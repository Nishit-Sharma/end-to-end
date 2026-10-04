# create-subagent

Create custom subagents for specialized AI tasks. Use when you want to create a new type of subagent, set up task-specific agents, configure code reviewers, debuggers, or domain-specific assistants with custom prompts.

Read the [complete installed instructions](../../bundles/7c1b83fad5640ece19b99cfd1493da05d2f45914a4499ccc7c2bf48996d92f8a/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $create-subagent for <your task and constraints>.`
- Cursor or Claude Code: `/create-subagent <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/skills/create-subagent`.
- Resolved source: `~/.cursor/skills-cursor/create-subagent`.
- Package source: `~/.cursor/skills-cursor/create-subagent`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-1076ddd1a431`.
- Skill content SHA-256: `7c1b83fad5640ece19b99cfd1493da05d2f45914a4499ccc7c2bf48996d92f8a`.
- Support bundle: `7c1b83fad5640ece19b99cfd1493da05d2f45914a4499ccc7c2bf48996d92f8a`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-1076ddd1a431
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
