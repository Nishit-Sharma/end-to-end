# render-workflows

Sets up, develops, tests, and deploys Render Workflows. Covers first-time scaffolding (via CLI or manual), SDK installation (Python or TypeScript), task patterns (retries, subtasks, fan-out), local development, Dashboard deployment, and troubleshooting. Use when a user wants to set up Render Workflows for the first time, scaffold a workflow service, add or modify workflow tasks, test workflows locally, or deploy workflows to Render.

Read the [complete installed instructions](../../bundles/e678a8dfdd8226081f4f2d6dfff0fea4ef6be8ce0f9be22c2f3d8fb853a3238d/skills/render-workflows/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $render-workflows for <your task and constraints>.`
- Cursor or Claude Code: `/render-workflows <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/render-workflows`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/render/skills/render-workflows`.
- Package source: `~/.codex/.tmp/plugins/plugins/render`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-ca2c08bdc96c`.
- Skill content SHA-256: `3358bdf6340a70a5881bd08c4c77e2cc1497aad541d8e711f7b53646770e2c6d`.
- Support bundle: `e678a8dfdd8226081f4f2d6dfff0fea4ef6be8ce0f9be22c2f3d8fb853a3238d`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-ca2c08bdc96c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


