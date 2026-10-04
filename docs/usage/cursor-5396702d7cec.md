# ce-resolve-pr-feedback

Resolve PR review feedback. Use when addressing feedback already left on a PR. Not for reviewing the code before feedback exists; that is ce-code-review.

Read the [complete installed instructions](../../bundles/93b94dddd19f6aa684336c7ac44c916888e276a8de7529ab1858e4d529f45769/skills/ce-resolve-pr-feedback/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ce-resolve-pr-feedback for <your task and constraints>.`
- Cursor or Claude Code: `/ce-resolve-pr-feedback <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/compound-engineering/dd1bf2b8d905fb9283ca16459bcc4ed172afa8fd/skills/ce-resolve-pr-feedback`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/compound-engineering/dd1bf2b8d905fb9283ca16459bcc4ed172afa8fd/skills/ce-resolve-pr-feedback`.
- Package source: `~/.cursor/plugins/cache/cursor-public/compound-engineering/dd1bf2b8d905fb9283ca16459bcc4ed172afa8fd`.
- Upstream repository: https://github.com/EveryInc/compound-engineering-plugin.
- Stable archive entry: `cursor-5396702d7cec`.
- Skill content SHA-256: `395c4c79af351a14ed5659c199587453055b07cd010a75906bee113b8f5a00b3`.
- Support bundle: `93b94dddd19f6aa684336c7ac44c916888e276a8de7529ab1858e4d529f45769`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-5396702d7cec
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


