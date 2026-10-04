# schema-builder

Design and generate Convex database schemas with proper validation, indexes, and relationships. Use when creating schema.ts or modifying table definitions.

Read the [complete installed instructions](../../bundles/a8aea0be6f7747418b08e34fad4487750e563da71a9c724a999ff8a6bc8c441f/skills/schema-builder/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $schema-builder for <your task and constraints>.`
- Cursor or Claude Code: `/schema-builder <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/convex/f104efb49a787a1ef4a6c84df496d58800ce334a/skills/schema-builder`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/convex/f104efb49a787a1ef4a6c84df496d58800ce334a/skills/schema-builder`.
- Package source: `~/.cursor/plugins/cache/cursor-public/convex/f104efb49a787a1ef4a6c84df496d58800ce334a`.
- Upstream repository: https://github.com/get-convex/convex-agent-plugins.
- Stable archive entry: `cursor-0bf32077d8c2`.
- Skill content SHA-256: `c4a2b5ef3431268d9bc55a7d94d68708634d9cbbcc90c8ba50837dd2d8f32b16`.
- Support bundle: `a8aea0be6f7747418b08e34fad4487750e563da71a9c724a999ff8a6bc8c441f`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-0bf32077d8c2
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


