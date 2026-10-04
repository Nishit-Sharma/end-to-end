# goal

Set a goal that Cursor will pursue to completion.

Read the [complete installed instructions](../../bundles/415141dd580917a2cef9a222899d37bb0e67f065a09ead5e91af2eaa33184a49/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $goal for <your task and constraints>.`
- Cursor or Claude Code: `/goal <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/skills/goal`.
- Resolved source: `~/.cursor/skills-cursor/goal`.
- Package source: `~/.cursor/skills-cursor/goal`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-ad3ccdde06e8`.
- Skill content SHA-256: `415141dd580917a2cef9a222899d37bb0e67f065a09ead5e91af2eaa33184a49`.
- Support bundle: `415141dd580917a2cef9a222899d37bb0e67f065a09ead5e91af2eaa33184a49`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-ad3ccdde06e8
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
