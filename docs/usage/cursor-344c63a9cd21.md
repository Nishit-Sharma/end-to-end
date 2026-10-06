# deployments-cicd

Vercel deployment and CI/CD expert guidance. Use when deploying, promoting, rolling back, inspecting deployments, building with --prebuilt, or configuring CI workflow files for Vercel.

Read the [complete installed instructions](../../bundles/bb76de8f18ec04154d93708bb51882df3b77c3f2f6bb90495cb0a5e4082651ba/skills/deployments-cicd/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $deployments-cicd for <your task and constraints>.`
- Cursor or Claude Code: `/deployments-cicd <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/vercel/3b472643cbb1a42479d99b0c9a1d27b8bc84aaa7/skills/deployments-cicd`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/vercel/3b472643cbb1a42479d99b0c9a1d27b8bc84aaa7/skills/deployments-cicd`.
- Package source: `~/.cursor/plugins/cache/cursor-public/vercel/3b472643cbb1a42479d99b0c9a1d27b8bc84aaa7`.
- Upstream repository: https://github.com/vercel/vercel-plugin.
- Stable archive entry: `cursor-344c63a9cd21`.
- Skill content SHA-256: `77b0e40fd539cf5065f5ffb4eafdc739336c039bf4c3f8d2b85b25d58da74e2d`.
- Support bundle: `bb76de8f18ec04154d93708bb51882df3b77c3f2f6bb90495cb0a5e4082651ba`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-344c63a9cd21
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
