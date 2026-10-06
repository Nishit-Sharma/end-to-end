# create-verification-skill

Generate a project-local verification skill that drives your app the way a user does — any language, framework, or platform. Use for /create-verification-skill, \"make a control skill for this repo\", or when a project has no scripted way to prove UI/CLI/service behavior.

Read the [complete installed instructions](../../bundles/ceaeab6dc92b5c6c1a5460ee3b0bb4817cb120215af45d6ca45de7c7be3f36d4/skills/create-verification-skill/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $create-verification-skill for <your task and constraints>.`
- Cursor or Claude Code: `/create-verification-skill <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.cursor/plugins/cache/cursor-public/pstack/e5a8186d7b43be8d6ac4452440fbead5f1a51c70/skills/create-verification-skill`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/pstack/e5a8186d7b43be8d6ac4452440fbead5f1a51c70/skills/create-verification-skill`.
- Package source: `~/.cursor/plugins/cache/cursor-public/pstack/e5a8186d7b43be8d6ac4452440fbead5f1a51c70`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-22b5eee3d390`.
- Skill content SHA-256: `5850845af5ad6389fbb4574f6a50e3c2f641d4a12ca60b07ef098361a66325cf`.
- Support bundle: `ceaeab6dc92b5c6c1a5460ee3b0bb4817cb120215af45d6ca45de7c7be3f36d4`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-22b5eee3d390
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
