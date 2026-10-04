# create-rule

Create Cursor rules for persistent AI guidance. Use when you want to create a rule, add coding standards, set up project conventions, configure file-specific patterns, create RULE.md files, or asks about .cursor/rules/ or AGENTS.md.

Read the [complete installed instructions](../../bundles/81353f99583c369adb9e48708400989363f0e3e0abdbb636cd737f365d17f737/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $create-rule for <your task and constraints>.`
- Cursor or Claude Code: `/create-rule <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/skills-cursor/create-rule`.
- Resolved source: `~/.cursor/skills-cursor/create-rule`.
- Package source: `~/.cursor/skills-cursor/create-rule`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-2ba40c256b5e`.
- Skill content SHA-256: `81353f99583c369adb9e48708400989363f0e3e0abdbb636cd737f365d17f737`.
- Support bundle: `81353f99583c369adb9e48708400989363f0e3e0abdbb636cd737f365d17f737`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-2ba40c256b5e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a host-managed built-in. Prefer the built-in from the destination app; this archived copy documents the installed version.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
