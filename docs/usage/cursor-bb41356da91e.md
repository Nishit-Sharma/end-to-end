# subtext-using-subtext

Overview of the Subtext plugin — when to reach for session review vs privacy tools. Read to orient before reviewing a Fullstory session or managing privacy rules.

Read the [complete installed instructions](../../bundles/38ee93813121e7d0524a023c6c5ed7e11b0eed184fd25ca2bc6eb55eeb5a9273/skills/subtext-using-subtext/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $subtext-using-subtext for <your task and constraints>.`
- Cursor or Claude Code: `/subtext-using-subtext <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/subtext/b2ee0153add6e8fd786cf7ab55c30bb323da0028/skills/subtext-using-subtext`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/subtext/b2ee0153add6e8fd786cf7ab55c30bb323da0028/skills/subtext-using-subtext`.
- Package source: `~/.cursor/plugins/cache/cursor-public/subtext/b2ee0153add6e8fd786cf7ab55c30bb323da0028`.
- Upstream repository: https://github.com/fullstorydev/subtext.
- Stable archive entry: `cursor-bb41356da91e`.
- Skill content SHA-256: `6a4c3ae19a9d95bbb21f2b851c841faf8ee9071f334b5d84d94c6772d3849cd0`.
- Support bundle: `38ee93813121e7d0524a023c6c5ed7e11b0eed184fd25ca2bc6eb55eeb5a9273`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-bb41356da91e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
