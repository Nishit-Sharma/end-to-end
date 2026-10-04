# ce-prototype

Build a throwaway prototype to answer how something should work, feel, or read. Use when committing the wrong answer would be expensive to unravel and a cheap sketch cannot settle it. Not a rough visual probe during brainstorming, not for deciding what to build, not polishing a feature that already works, not implementing the real thing.

Read the [complete installed instructions](../../bundles/93b94dddd19f6aa684336c7ac44c916888e276a8de7529ab1858e4d529f45769/skills/ce-prototype/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ce-prototype for <your task and constraints>.`
- Cursor or Claude Code: `/ce-prototype <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/compound-engineering/skills/ce-prototype`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/compound-engineering/dd1bf2b8d905fb9283ca16459bcc4ed172afa8fd/skills/ce-prototype`.
- Package source: `~/.cursor/plugins/cache/cursor-public/compound-engineering/dd1bf2b8d905fb9283ca16459bcc4ed172afa8fd`.
- Upstream repository: https://github.com/EveryInc/compound-engineering-plugin.
- Stable archive entry: `cursor-f1e723ed67cb`.
- Skill content SHA-256: `b0075ef5256d5340714534d09c3eefce22c708f03fa7c0a3cd43304c73c17eb3`.
- Support bundle: `93b94dddd19f6aa684336c7ac44c916888e276a8de7529ab1858e4d529f45769`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-f1e723ed67cb
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


