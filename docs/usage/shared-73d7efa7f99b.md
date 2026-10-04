# render-cron-jobs

Configures and troubleshoots scheduled tasks on Render using cron job services. Use when the user needs to run something on a schedule, write a cron expression, set up a periodic job, migrate from Heroku Scheduler, choose between cron jobs and background workers, or fix a cron that isn't firing. Trigger terms: cron job, scheduled task, periodic job, cron expression, schedule, run every, timer, Heroku Scheduler migration. author: Render version: "1.0.0" category: compute

Read the [complete installed instructions](../../bundles/e678a8dfdd8226081f4f2d6dfff0fea4ef6be8ce0f9be22c2f3d8fb853a3238d/skills/render-cron-jobs/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $render-cron-jobs for <your task and constraints>.`
- Cursor or Claude Code: `/render-cron-jobs <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/render-cron-jobs`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/render/skills/render-cron-jobs`.
- Package source: `~/.codex/.tmp/plugins/plugins/render`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-73d7efa7f99b`.
- Skill content SHA-256: `4fd88ae38ae0459c9154a4d6161f6e1214ba50c29948f4fc784b19fab19afd3d`.
- Support bundle: `e678a8dfdd8226081f4f2d6dfff0fea4ef6be8ce0f9be22c2f3d8fb853a3238d`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-73d7efa7f99b
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


