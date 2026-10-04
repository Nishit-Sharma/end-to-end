# render-monitor

Monitor Render services in real-time. Check health, performance metrics, logs, and resource usage. Use when users want to check service status, view metrics, monitor performance, or verify deployments are healthy.

Read the [complete installed instructions](../../bundles/e678a8dfdd8226081f4f2d6dfff0fea4ef6be8ce0f9be22c2f3d8fb853a3238d/skills/render-monitor/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $render-monitor for <your task and constraints>.`
- Cursor or Claude Code: `/render-monitor <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/render-monitor`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/render/skills/render-monitor`.
- Package source: `~/.codex/.tmp/plugins/plugins/render`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-2e4fa59f006f`.
- Skill content SHA-256: `39065096cadbff6fa5e1986d3498089626fe62b7b7a24db829afbad772333896`.
- Support bundle: `e678a8dfdd8226081f4f2d6dfff0fea4ef6be8ce0f9be22c2f3d8fb853a3238d`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-2e4fa59f006f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


