# posthog

Analyze product data and manage product tooling in PostHog. Use when the user wants product analytics or insights, HogQL/SQL queries, feature flags, experiments and A/B tests, error tracking, session replay, surveys, LLM analytics, dashboards, data warehouse, or PostHog documentation.

Read the [complete installed instructions](../../bundles/7842de7315d38e87350125dfc2b33842b49f474aa0d96deb757871dbb0687f9b/skills/posthog/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $posthog for <your task and constraints>.`
- Cursor or Claude Code: `/posthog <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/posthog/skills/posthog`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/posthog/skills/posthog`.
- Package source: `~/.codex/.tmp/plugins/plugins/posthog`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-690c35e843ea`.
- Skill content SHA-256: `5b1e3b6ffeee409a88b7c29206d1df01d9dc03dd6cdd44357ad7b4999e309147`.
- Support bundle: `7842de7315d38e87350125dfc2b33842b49f474aa0d96deb757871dbb0687f9b`.
- Notices: `skills/posthog/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-690c35e843ea
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
