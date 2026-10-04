# migration-helper

Plan and execute Convex schema migrations safely, including adding fields, creating tables, and data transformations. Use when schema changes affect existing data.

Read the [complete installed instructions](../../bundles/a8aea0be6f7747418b08e34fad4487750e563da71a9c724a999ff8a6bc8c441f/skills/migration-helper/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $migration-helper for <your task and constraints>.`
- Cursor or Claude Code: `/migration-helper <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/convex/f104efb49a787a1ef4a6c84df496d58800ce334a/skills/migration-helper`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/convex/f104efb49a787a1ef4a6c84df496d58800ce334a/skills/migration-helper`.
- Package source: `~/.cursor/plugins/cache/cursor-public/convex/f104efb49a787a1ef4a6c84df496d58800ce334a`.
- Upstream repository: https://github.com/get-convex/convex-agent-plugins.
- Stable archive entry: `cursor-78e2b23d14ee`.
- Skill content SHA-256: `4b1f210c3c36bcdf8c91fb2d0465554fdbdf3b13457cd949382295e034ebba1f`.
- Support bundle: `a8aea0be6f7747418b08e34fad4487750e563da71a9c724a999ff8a6bc8c441f`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-78e2b23d14ee
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


