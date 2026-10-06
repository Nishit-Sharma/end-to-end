# neon-postgres-egress-optimizer

Diagnose and fix excessive Postgres egress (network data transfer) in a codebase. Use when a user mentions high database bills, unexpected data transfer costs, network transfer charges, egress spikes, "why is my Neon bill so high", "database costs jumped", SELECT * optimization, query overfetching, reduce Neon costs, optimize database usage, or wants to reduce data sent from their database to their application. Also use when reviewing query patterns for cost efficiency, even if the user doesn't explicitly mention egress or data transfer.

Read the [complete installed instructions](../../bundles/39850e3ffef95a7b849f5f45fb26b7ac35e79f074f0a0e57d4cae8b4d66240dd/skills/neon-postgres-egress-optimizer/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $neon-postgres-egress-optimizer for <your task and constraints>.`
- Cursor or Claude Code: `/neon-postgres-egress-optimizer <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/neon-postgres/skills/neon-postgres-egress-optimizer`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/neon-postgres/skills/neon-postgres-egress-optimizer`.
- Package source: `~/.codex/.tmp/plugins/plugins/neon-postgres`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-a57b177d029b`.
- Skill content SHA-256: `aac9174f2e87b1532b606952b59fbe737d58dbb52a5cca46bf1af9ee0b27be50`.
- Support bundle: `39850e3ffef95a7b849f5f45fb26b7ac35e79f074f0a0e57d4cae8b4d66240dd`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-a57b177d029b
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
