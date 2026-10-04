# context-search

Search the live web with Context.dev and return current, cited sources. Use when the user asks to search, research, look something up, find recent announcements or articles, compare information across sites, or answer a current question without providing a known URL.

Read the [complete installed instructions](../../bundles/37c632097bd532d3880c95045f201103fae6801a0ece877f8a066cfdb7fc3302/skills/context-search/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $context-search for <your task and constraints>.`
- Cursor or Claude Code: `/context-search <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/context-dev/skills/context-search`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/context-dev/2e294f97892bd24ea2dbcd41fbfc7434c993ec3e/skills/context-search`.
- Package source: `~/.cursor/plugins/cache/cursor-public/context-dev/2e294f97892bd24ea2dbcd41fbfc7434c993ec3e`.
- Upstream repository: https://github.com/context-dot-dev/cursor-plugin.
- Stable archive entry: `cursor-794dedba5834`.
- Skill content SHA-256: `616a59bb7a36c1b765cd49c65a1681a169e9807e5b66c70d7f892df70098ddfe`.
- Support bundle: `37c632097bd532d3880c95045f201103fae6801a0ece877f8a066cfdb7fc3302`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-794dedba5834
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


