# logolink

Use Context.dev Logo Link to dynamically pull in logos. Use when embedding company logos in UI (img tags, React components, CSS backgrounds, email HTML, spreadsheets), building logo walls, CRM avatars, or merchant icons — without calling the brand API from the frontend.

Read the [complete installed instructions](../../bundles/37c632097bd532d3880c95045f201103fae6801a0ece877f8a066cfdb7fc3302/skills/logolink/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $logolink for <your task and constraints>.`
- Cursor or Claude Code: `/logolink <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/context-dev/skills/logolink`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/context-dev/2e294f97892bd24ea2dbcd41fbfc7434c993ec3e/skills/logolink`.
- Package source: `~/.cursor/plugins/cache/cursor-public/context-dev/2e294f97892bd24ea2dbcd41fbfc7434c993ec3e`.
- Upstream repository: https://github.com/context-dot-dev/cursor-plugin.
- Stable archive entry: `cursor-d8d9f72347c6`.
- Skill content SHA-256: `505be7467e5806ade7a1e12d36ae1d3e55004d8a6718be3913c571f2d9b80584`.
- Support bundle: `37c632097bd532d3880c95045f201103fae6801a0ece877f8a066cfdb7fc3302`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-d8d9f72347c6
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


