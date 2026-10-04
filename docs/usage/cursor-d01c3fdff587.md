# wtf

Explain the last message, or a supplied file, link, or passage, in plain language a person follows on the first read. Use when the user invokes wtf because they did not follow something. Use ce-explain to investigate how or why code works, and ce-noslop to rewrite prose.

Read the [complete installed instructions](../../bundles/93b94dddd19f6aa684336c7ac44c916888e276a8de7529ab1858e4d529f45769/skills/wtf/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $wtf for <your task and constraints>.`
- Cursor or Claude Code: `/wtf <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.cursor/plugins/cache/cursor-public/compound-engineering/dd1bf2b8d905fb9283ca16459bcc4ed172afa8fd/skills/wtf`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/compound-engineering/dd1bf2b8d905fb9283ca16459bcc4ed172afa8fd/skills/wtf`.
- Package source: `~/.cursor/plugins/cache/cursor-public/compound-engineering/dd1bf2b8d905fb9283ca16459bcc4ed172afa8fd`.
- Upstream repository: https://github.com/EveryInc/compound-engineering-plugin.
- Stable archive entry: `cursor-d01c3fdff587`.
- Skill content SHA-256: `2cc4972de938d496ef759ca69e09a9874a92de91ba0664f0269e3ad064192fe0`.
- Support bundle: `93b94dddd19f6aa684336c7ac44c916888e276a8de7529ab1858e4d529f45769`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-d01c3fdff587
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


