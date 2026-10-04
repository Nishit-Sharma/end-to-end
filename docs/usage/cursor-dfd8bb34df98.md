# ce-doc-review

Review requirements, plans, or specs with role-specific lenses. Use when the user wants to improve an existing planning document.

Read the [complete installed instructions](../../bundles/93b94dddd19f6aa684336c7ac44c916888e276a8de7529ab1858e4d529f45769/skills/ce-doc-review/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ce-doc-review for <your task and constraints>.`
- Cursor or Claude Code: `/ce-doc-review <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/compound-engineering/dd1bf2b8d905fb9283ca16459bcc4ed172afa8fd/skills/ce-doc-review`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/compound-engineering/dd1bf2b8d905fb9283ca16459bcc4ed172afa8fd/skills/ce-doc-review`.
- Package source: `~/.cursor/plugins/cache/cursor-public/compound-engineering/dd1bf2b8d905fb9283ca16459bcc4ed172afa8fd`.
- Upstream repository: https://github.com/EveryInc/compound-engineering-plugin.
- Stable archive entry: `cursor-dfd8bb34df98`.
- Skill content SHA-256: `ffed4d56b5f91d3d7171494b1b460d3504fe7382d5ec0e557e4e4cf542a87b85`.
- Support bundle: `93b94dddd19f6aa684336c7ac44c916888e276a8de7529ab1858e4d529f45769`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-dfd8bb34df98
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


