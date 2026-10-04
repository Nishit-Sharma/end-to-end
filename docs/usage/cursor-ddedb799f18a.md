# migrate-to-skills

Convert 'Applied intelligently' Cursor rules (.cursor/rules/*.mdc) and slash commands (.cursor/commands/*.md) to Agent Skills format (.cursor/skills/). Use when you want to migrate rules or commands to skills, convert .mdc rules to SKILL.md format, or consolidate commands into the skills directory.

Read the [complete installed instructions](../../bundles/30d68c64babcbedbd2a45477a263db67a6f027c1ea04691bc6e291ec2e34c0e4/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $migrate-to-skills for <your task and constraints>.`
- Cursor or Claude Code: `/migrate-to-skills <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.cursor/skills-cursor/migrate-to-skills`.
- Resolved source: `~/.cursor/skills-cursor/migrate-to-skills`.
- Package source: `~/.cursor/skills-cursor/migrate-to-skills`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-ddedb799f18a`.
- Skill content SHA-256: `30d68c64babcbedbd2a45477a263db67a6f027c1ea04691bc6e291ec2e34c0e4`.
- Support bundle: `30d68c64babcbedbd2a45477a263db67a6f027c1ea04691bc6e291ec2e34c0e4`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-ddedb799f18a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a host-managed built-in. Prefer the built-in from the destination app; this archived copy documents the installed version.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
