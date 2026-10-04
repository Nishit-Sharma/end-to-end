# guard

Full safety mode: destructive command warnings + directory-scoped edits. Combines /careful (warns before rm -rf, DROP TABLE, force-push, etc.) with /freeze (blocks edits outside a specified directory). Use for maximum safety when touching prod or debugging live systems. Use when asked to "guard mode", "full safety", "lock it down", or "maximum safety". (gstack)

Read the [complete installed instructions](../../bundles/882c245b3b0ade479db961a68a9cb32e08146256933c516f63a914749f93c668/.agents/skills/gstack-guard/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $guard for <your task and constraints>.`
- Cursor or Claude Code: `/guard <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/gstack/.agents/skills/gstack-guard`.
- Resolved source: `~/.agents/skills/gstack/.agents/skills/gstack-guard`.
- Package source: `~/.agents/skills/gstack`.
- Upstream repository: https://github.com/garrytan/gstack.
- Stable archive entry: `shared-a06ebda6c513`.
- Skill content SHA-256: `187141542469fd4641ef44d5f00dff0faa31c5a89230e5a8d526029ec32a1a16`.
- Support bundle: `882c245b3b0ade479db961a68a9cb32e08146256933c516f63a914749f93c668`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-a06ebda6c513
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


