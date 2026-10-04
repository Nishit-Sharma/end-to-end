# document-release

Post-ship documentation update. Reads all project docs, cross-references the diff, builds a Diataxis coverage map (reference/how-to/tutorial/explanation), updates README/ARCHITECTURE/CONTRIBUTING/CLAUDE.md to match what shipped, detects architecture diagram drift, polishes CHANGELOG voice with a sell-test rubric, cleans up TODOS, and optionally bumps VERSION. Surfaces documentation debt in the PR body. Use when asked to "update the docs", "sync documentation", or "post-ship docs". Proactively suggest after a PR is merged or code is shipped. (gstack)

Read the [complete installed instructions](../../bundles/882c245b3b0ade479db961a68a9cb32e08146256933c516f63a914749f93c668/.agents/skills/gstack-document-release/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $document-release for <your task and constraints>.`
- Cursor or Claude Code: `/document-release <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/gstack/.agents/skills/gstack-document-release`.
- Resolved source: `~/.agents/skills/gstack/.agents/skills/gstack-document-release`.
- Package source: `~/.agents/skills/gstack`.
- Upstream repository: https://github.com/garrytan/gstack.
- Stable archive entry: `shared-f5a0cb85d37e`.
- Skill content SHA-256: `c04682317a4d88d2001e53bd1ca50237cd0cbd11146912441612a0f8daa63ce5`.
- Support bundle: `882c245b3b0ade479db961a68a9cb32e08146256933c516f63a914749f93c668`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-f5a0cb85d37e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
