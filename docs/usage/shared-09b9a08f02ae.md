# setup-ts-deep-modules

Wire dependency-cruiser into a TypeScript repo so each package is a deep module, with implementation hidden in subfolders and reachable only through its entry-point files. User-invoked.

Read the [complete installed instructions](../../bundles/45d31d130e489ba71f5a004a00d84b1e627ab718715b9c3ebdb3978622d5d853/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $setup-ts-deep-modules for <your task and constraints>.`
- Cursor or Claude Code: `/setup-ts-deep-modules <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/skills/setup-ts-deep-modules`.
- Resolved source: `~/.agents/skills/setup-ts-deep-modules`.
- Package source: `~/.agents/skills/setup-ts-deep-modules`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-09b9a08f02ae`.
- Skill content SHA-256: `45d31d130e489ba71f5a004a00d84b1e627ab718715b9c3ebdb3978622d5d853`.
- Support bundle: `45d31d130e489ba71f5a004a00d84b1e627ab718715b9c3ebdb3978622d5d853`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-09b9a08f02ae
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
