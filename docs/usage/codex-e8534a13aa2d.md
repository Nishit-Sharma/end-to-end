# boltz-check-status

Boltz job status and result recovery. Use when listing jobs, checking progress, resuming downloads, recovering results, or downloading an existing job ID. Not for starting new jobs.

Read the [complete installed instructions](../../bundles/c7ab5c72994ac442fd7e6150053a2b1e1049bf0ba8deebdfd816b9d35b3aacf8/skills/boltz-check-status/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $boltz-check-status for <your task and constraints>.`
- Cursor or Claude Code: `/boltz-check-status <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/boltz-api-cli/skills/boltz-check-status`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/boltz-api-cli/skills/boltz-check-status`.
- Package source: `~/.codex/.tmp/plugins/plugins/boltz-api-cli`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-e8534a13aa2d`.
- Skill content SHA-256: `2dc35a9b41c23dc5d78988cfd49c23adfe175b7888f41479c602b94e0a677300`.
- Support bundle: `c7ab5c72994ac442fd7e6150053a2b1e1049bf0ba8deebdfd816b9d35b3aacf8`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-e8534a13aa2d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
