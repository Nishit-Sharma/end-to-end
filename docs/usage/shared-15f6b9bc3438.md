# grill-with-docs

A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go.

Read the [complete installed instructions](../../bundles/f5f6f3d4ecba3dd00c5d2d907fabee3623fe17ccb2e1a778eec43b04c6ebc100/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $grill-with-docs for <your task and constraints>.`
- Cursor or Claude Code: `/grill-with-docs <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/skills/grill-with-docs`.
- Resolved source: `~/.agents/skills/grill-with-docs`.
- Package source: `~/.agents/skills/grill-with-docs`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-15f6b9bc3438`.
- Skill content SHA-256: `f5f6f3d4ecba3dd00c5d2d907fabee3623fe17ccb2e1a778eec43b04c6ebc100`.
- Support bundle: `f5f6f3d4ecba3dd00c5d2d907fabee3623fe17ccb2e1a778eec43b04c6ebc100`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-15f6b9bc3438
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
