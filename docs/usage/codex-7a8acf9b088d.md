# render-scaling

Scales Render services—configures autoscaling targets, chooses instance types, sets manual instance counts, and optimizes cost. Use when the user needs to handle more traffic, set up autoscaling, pick the right instance type, reduce costs, or troubleshoot scaling behavior like slow scale-down or stuck instances. author: Render version: "1.0.0" category: operations

Read the [complete installed instructions](../../bundles/e678a8dfdd8226081f4f2d6dfff0fea4ef6be8ce0f9be22c2f3d8fb853a3238d/skills/render-scaling/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $render-scaling for <your task and constraints>.`
- Cursor or Claude Code: `/render-scaling <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/render/skills/render-scaling`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/render/skills/render-scaling`.
- Package source: `~/.codex/.tmp/plugins/plugins/render`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-7a8acf9b088d`.
- Skill content SHA-256: `2e7c1d68940093364def970833040f78c08cceb0fe30985800f2e3fd931bd046`.
- Support bundle: `e678a8dfdd8226081f4f2d6dfff0fea4ef6be8ce0f9be22c2f3d8fb853a3238d`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-7a8acf9b088d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
