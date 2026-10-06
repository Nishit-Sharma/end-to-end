# prisma-composer

Use when writing, testing, or deploying a Prisma Composer app. Read the official Composer skill even if the project has no local copy.

Read the [complete installed instructions](../../bundles/2381bd19294ae0a57cdb688e217849f5655f4bb2999c748dd215cd6172d10de9/skills/prisma-composer/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $prisma-composer for <your task and constraints>.`
- Cursor or Claude Code: `/prisma-composer <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/prisma-composer`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/2381bd19294ae0a57cdb688e217849f5655f4bb2999c748dd215cd6172d10de9/skills/prisma-composer`.
- Package source: `~/.local/share/personal-ai-skills/bundles/2381bd19294ae0a57cdb688e217849f5655f4bb2999c748dd215cd6172d10de9`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-e6319db94d0c`.
- Skill content SHA-256: `fa0334975e88ea0aa8efa39e11f9aa0571ea829d5904cec946dc9a8eb34672f0`.
- Support bundle: `2381bd19294ae0a57cdb688e217849f5655f4bb2999c748dd215cd6172d10de9`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-e6319db94d0c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
