# pr-review-canvas

Generate an interactive PR review walkthrough as an HTML page. Fetches PR data via gh API, categorizes files into core vs mechanical changes, adds reviewer annotations, and renders diffs with moved-code detection. Use when the user pastes a GitHub PR URL and asks for a review, walkthrough, or summary, or says "review this PR".

Read the [complete installed instructions](../../bundles/8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5/skills/pr-review-canvas/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $pr-review-canvas for <your task and constraints>.`
- Cursor or Claude Code: `/pr-review-canvas <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e5a8186d7b43be8d6ac4452440fbead5f1a51c70/skills/pr-review-canvas`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e5a8186d7b43be8d6ac4452440fbead5f1a51c70/skills/pr-review-canvas`.
- Package source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e5a8186d7b43be8d6ac4452440fbead5f1a51c70`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-fe6e2631a64c`.
- Skill content SHA-256: `169efe251e404fa9d29435f68c03b355b76c00914d35e92d0833f270b4457a5b`.
- Support bundle: `8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-fe6e2631a64c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
