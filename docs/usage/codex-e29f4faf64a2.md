# sentry

Use when the user asks to inspect Sentry issues or events, summarize recent production errors, or pull basic Sentry health data via the Sentry API; perform read-only queries with the bundled script and require `SENTRY_AUTH_TOKEN`.

Read the [complete installed instructions](../../bundles/6944a3da2e6d19894ea51dd126c7c0c51893deff8d3e9e95f8b562340041bd97/skills/sentry/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $sentry for <your task and constraints>.`
- Cursor or Claude Code: `/sentry <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/sentry/skills/sentry`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/sentry/skills/sentry`.
- Package source: `~/.codex/.tmp/plugins/plugins/sentry`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-e29f4faf64a2`.
- Skill content SHA-256: `1219f12b706fd2435d2426f056d6920d88d623f2796dddb014104212e374b16f`.
- Support bundle: `6944a3da2e6d19894ea51dd126c7c0c51893deff8d3e9e95f8b562340041bd97`.
- Notices: `skills/sentry/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-e29f4faf64a2
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
