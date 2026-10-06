# build-zoom-rest-api-app

Use when calling REST APIs.

Read the [complete installed instructions](../../bundles/04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8/skills/rest-api/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $build-zoom-rest-api-app for <your task and constraints>.`
- Cursor or Claude Code: `/build-zoom-rest-api-app <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/build-zoom-rest-api-app`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8/skills/rest-api`.
- Package source: `~/.local/share/personal-ai-skills/bundles/04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-8cd95f3c94f5`.
- Skill content SHA-256: `b96b38e5696f4e08f6e2cce318b60b0087557bb943dfa175e912e3dad9e7a221`.
- Support bundle: `04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-8cd95f3c94f5
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
