# create-skill

Create Cursor Agent Skills. Use when authoring a new skill or asking about SKILL.md structure.

Read the [complete installed instructions](../../bundles/11cdec4b056022bf6d221d7bdda65179dffd5ad105c4fabcc764d7ec0df3beeb/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $create-skill for <your task and constraints>.`
- Cursor or Claude Code: `/create-skill <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/skills-cursor/create-skill`.
- Resolved source: `~/.cursor/skills-cursor/create-skill`.
- Package source: `~/.cursor/skills-cursor/create-skill`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-b5ab507a648f`.
- Skill content SHA-256: `11cdec4b056022bf6d221d7bdda65179dffd5ad105c4fabcc764d7ec0df3beeb`.
- Support bundle: `11cdec4b056022bf6d221d7bdda65179dffd5ad105c4fabcc764d7ec0df3beeb`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-b5ab507a648f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a host-managed built-in. Prefer the built-in from the destination app; this archived copy documents the installed version.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
