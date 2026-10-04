# continual-learning

Orchestrate continual learning by delegating transcript mining and AGENTS.md updates to `agents-memory-updater`.

Read the [complete installed instructions](../../bundles/268229be00ca3868cc6b6eb7e6be3c44442a321efc874583ca10894f0575ad25/skills/continual-learning/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $continual-learning for <your task and constraints>.`
- Cursor or Claude Code: `/continual-learning <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/continual-learning/skills/continual-learning`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/continual-learning/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/skills/continual-learning`.
- Package source: `~/.cursor/plugins/cache/cursor-public/continual-learning/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-debd0c8cde4f`.
- Skill content SHA-256: `dcea58b46835938a5fdfdfc78580f484813c0ee446dba1e14f504643b95439ec`.
- Support bundle: `268229be00ca3868cc6b6eb7e6be3c44442a321efc874583ca10894f0575ad25`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-debd0c8cde4f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


