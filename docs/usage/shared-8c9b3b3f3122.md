# vercel-cli

Deploy, manage, inspect, and troubleshoot Vercel projects from the command line. Use for Vercel deployments, Vercel Toolbar comments, build failures, projects and teams, environment variables, domains and DNS, logs, metrics, Speed Insights, Core Web Vitals, request traces, usage, activity, alerts, firewall rules, cache, cron jobs, deploy hooks, Edge Config, feature flags (`vercel flags`), integrations, connectors, Blob storage, Container Registry (VCR), microfrontends, rolling releases, custom environments, Sandbox, agent/MCP setup, preview access, local development, or `vercel api` fallback.

Read the [complete installed instructions](../../bundles/bb76de8f18ec04154d93708bb51882df3b77c3f2f6bb90495cb0a5e4082651ba/skills/vercel-cli/upstream/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $vercel-cli for <your task and constraints>.`
- Cursor or Claude Code: `/vercel-cli <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/vercel-cli__cursor-plugin__cache__cursor-public__vercel__11c32588786a9d49791372657433b88d49561874/upstream`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/vercel/3b472643cbb1a42479d99b0c9a1d27b8bc84aaa7/skills/vercel-cli/upstream`.
- Package source: `~/.cursor/plugins/cache/cursor-public/vercel/3b472643cbb1a42479d99b0c9a1d27b8bc84aaa7`.
- Upstream repository: https://github.com/vercel/vercel-plugin.
- Stable archive entry: `shared-8c9b3b3f3122`.
- Skill content SHA-256: `ab0fce3e5749ae1b776fd0811b41f9e9d2e52e1dd888b2424c54bb3cfe149c6e`.
- Support bundle: `bb76de8f18ec04154d93708bb51882df3b77c3f2f6bb90495cb0a5e4082651ba`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-8c9b3b3f3122
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
