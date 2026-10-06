# improve-skill

Turn plugin-eval findings into a concrete rewrite brief for a Codex skill. Use when the user already evaluated a skill and now wants Codex to improve it, especially after asking what to fix first.

Read the [complete installed instructions](../../bundles/0a2d0a7012b6fa8c6d1413701276ca8655cfc9d553d89c132901306fa4d57470/skills/improve-skill/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $improve-skill for <your task and constraints>.`
- Cursor or Claude Code: `/improve-skill <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/plugin-eval/skills/improve-skill`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/plugin-eval/skills/improve-skill`.
- Package source: `~/.codex/.tmp/plugins/plugins/plugin-eval`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-673d503dbd30`.
- Skill content SHA-256: `011edc60d7ad17d6948ff700665ab08cb59f6ce35448809b0b6cdb0fd017fb39`.
- Support bundle: `0a2d0a7012b6fa8c6d1413701276ca8655cfc9d553d89c132901306fa4d57470`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-673d503dbd30
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

The original skill contains Mac-specific paths. Review and adapt those paths on the new computer before invocation. The archive preserves its original instructions.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
