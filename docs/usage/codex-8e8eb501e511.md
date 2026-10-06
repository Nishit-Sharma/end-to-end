# debug-zoom-integration

Use when isolating failures.

Read the [complete installed instructions](../../bundles/04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8/skills/debug-zoom-integration/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $debug-zoom-integration for <your task and constraints>.`
- Cursor or Claude Code: `/debug-zoom-integration <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/zoom/skills/debug-zoom-integration`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/zoom/skills/debug-zoom-integration`.
- Package source: `~/.codex/.tmp/plugins/plugins/zoom`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-8e8eb501e511`.
- Skill content SHA-256: `17b98fd2f8e6c25d6276b80daf79eebe88fe76ce09f82d41df73299a97eb626e`.
- Support bundle: `04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-8e8eb501e511
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
