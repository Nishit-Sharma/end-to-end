# make-pr-easy-to-review

Prepare PRs for review by cleaning noisy history, improving PR descriptions, and adding reviewer guidance without changing code behavior. Use for "make this easy to review", "tidy this PR", "clean up commits", or "annotate the diff".

Read the [complete installed instructions](../../bundles/8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5/skills/make-pr-easy-to-review/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $make-pr-easy-to-review for <your task and constraints>.`
- Cursor or Claude Code: `/make-pr-easy-to-review <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e5a8186d7b43be8d6ac4452440fbead5f1a51c70/skills/make-pr-easy-to-review`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e5a8186d7b43be8d6ac4452440fbead5f1a51c70/skills/make-pr-easy-to-review`.
- Package source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e5a8186d7b43be8d6ac4452440fbead5f1a51c70`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-5fe0265ea395`.
- Skill content SHA-256: `831ce4e26668fcda252a37e764c086a83e4e0e5ca236a730442e0949ceb738e5`.
- Support bundle: `8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-5fe0265ea395
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
