# organize-space

Organize existing ChatGPT Pages and Space structure when the user requests changes to that structure. Do not use for ordinary chat drafts or advice; a selected Page alone does not authorize reorganization. A narrow text edit does not need this workflow.

Read the [complete installed instructions](../../bundles/002c72c16643995c22bdf34950edee336ebaf107f782d40c49e8712e16630ed3/skills/organize-space/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $organize-space for <your task and constraints>.`
- Cursor or Claude Code: `/organize-space <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/organize-space`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/002c72c16643995c22bdf34950edee336ebaf107f782d40c49e8712e16630ed3/skills/organize-space`.
- Package source: `~/.local/share/personal-ai-skills/bundles/002c72c16643995c22bdf34950edee336ebaf107f782d40c49e8712e16630ed3`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-bae7331dd477`.
- Skill content SHA-256: `2698f4f9aed9ed72352f89d6a81f2dacb77907644158a247c333132dd11cfdb7`.
- Support bundle: `002c72c16643995c22bdf34950edee336ebaf107f782d40c49e8712e16630ed3`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-bae7331dd477
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
