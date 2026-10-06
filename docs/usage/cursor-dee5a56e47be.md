# fix-ci

Find failing PR checks, inspect logs or external check links, and apply focused fixes

Read the [complete installed instructions](../../bundles/8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5/skills/fix-ci/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $fix-ci for <your task and constraints>.`
- Cursor or Claude Code: `/fix-ci <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e5a8186d7b43be8d6ac4452440fbead5f1a51c70/skills/fix-ci`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e5a8186d7b43be8d6ac4452440fbead5f1a51c70/skills/fix-ci`.
- Package source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e5a8186d7b43be8d6ac4452440fbead5f1a51c70`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-dee5a56e47be`.
- Skill content SHA-256: `21090e28ae1ac72f9004cccee0cb3f3ea72c8d5c9884695d0ffb04b36420e77f`.
- Support bundle: `8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-dee5a56e47be
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
