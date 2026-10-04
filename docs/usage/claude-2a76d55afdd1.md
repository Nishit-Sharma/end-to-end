# setup-matt-pocock-skills

Configure this repo for the engineering skills: set up its issue tracker, triage label vocabulary, and domain doc layout. Run once before first use of the other engineering skills.

Read the [complete installed instructions](../../bundles/2ecdba39327843f792e8f420d8b34f0dce90a6c50aa1bae4e51fb5fd0aff3baf/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $setup-matt-pocock-skills for <your task and constraints>.`
- Cursor or Claude Code: `/setup-matt-pocock-skills <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.claude/skills/setup-matt-pocock-skills`.
- Resolved source: `~/.agents/skills/setup-matt-pocock-skills`.
- Package source: `~/.agents/skills/setup-matt-pocock-skills`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-2a76d55afdd1`.
- Skill content SHA-256: `2ecdba39327843f792e8f420d8b34f0dce90a6c50aa1bae4e51fb5fd0aff3baf`.
- Support bundle: `2ecdba39327843f792e8f420d8b34f0dce90a6c50aa1bae4e51fb5fd0aff3baf`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-2a76d55afdd1
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
