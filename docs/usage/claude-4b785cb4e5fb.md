# build-zoom-contact-center-app

Use when using Contact Center.

Read the [complete installed instructions](../../bundles/04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8/skills/contact-center/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $build-zoom-contact-center-app for <your task and constraints>.`
- Cursor or Claude Code: `/build-zoom-contact-center-app <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/build-zoom-contact-center-app`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8/skills/contact-center`.
- Package source: `~/.local/share/personal-ai-skills/bundles/04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-4b785cb4e5fb`.
- Skill content SHA-256: `37ea11bc4c6fce4ce0ff6d450cf72272cba19c46e591b1abba43af7df1015cce`.
- Support bundle: `04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-4b785cb4e5fb
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
