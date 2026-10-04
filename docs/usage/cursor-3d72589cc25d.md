# convex-quickstart

Initialize a new Convex backend from scratch with schema, auth, and basic CRUD operations. Use when starting a new project or adding Convex to an existing app.

Read the [complete installed instructions](../../bundles/a8aea0be6f7747418b08e34fad4487750e563da71a9c724a999ff8a6bc8c441f/skills/convex-quickstart/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $convex-quickstart for <your task and constraints>.`
- Cursor or Claude Code: `/convex-quickstart <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/convex/f104efb49a787a1ef4a6c84df496d58800ce334a/skills/convex-quickstart`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/convex/f104efb49a787a1ef4a6c84df496d58800ce334a/skills/convex-quickstart`.
- Package source: `~/.cursor/plugins/cache/cursor-public/convex/f104efb49a787a1ef4a6c84df496d58800ce334a`.
- Upstream repository: https://github.com/get-convex/convex-agent-plugins.
- Stable archive entry: `cursor-3d72589cc25d`.
- Skill content SHA-256: `c6d09919bd340ca2f779ed58a71fe8951ac5791942140a281b18755790f4aaa5`.
- Support bundle: `a8aea0be6f7747418b08e34fad4487750e563da71a9c724a999ff8a6bc8c441f`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-3d72589cc25d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


