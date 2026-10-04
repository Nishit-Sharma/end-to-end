# ce-test-xcode

Test iOS apps in a simulator with XcodeBuildMCP. Use when iOS changes need simulator evidence before handoff.

Read the [complete installed instructions](../../bundles/93b94dddd19f6aa684336c7ac44c916888e276a8de7529ab1858e4d529f45769/skills/ce-test-xcode/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ce-test-xcode for <your task and constraints>.`
- Cursor or Claude Code: `/ce-test-xcode <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/compound-engineering/skills/ce-test-xcode`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/compound-engineering/dd1bf2b8d905fb9283ca16459bcc4ed172afa8fd/skills/ce-test-xcode`.
- Package source: `~/.cursor/plugins/cache/cursor-public/compound-engineering/dd1bf2b8d905fb9283ca16459bcc4ed172afa8fd`.
- Upstream repository: https://github.com/EveryInc/compound-engineering-plugin.
- Stable archive entry: `cursor-8fff19d3e6b4`.
- Skill content SHA-256: `bd7580efbfaf29c339c9e90556505c30cecf0e472c5c5b8a32201d51c6733888`.
- Support bundle: `93b94dddd19f6aa684336c7ac44c916888e276a8de7529ab1858e4d529f45769`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-8fff19d3e6b4
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


