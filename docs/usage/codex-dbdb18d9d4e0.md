# fund-summarizer

Use when summarizing a fund or ETF with Morningstar ratings, returns, risk, holdings, fees, and caveats.

Read the [complete installed instructions](../../bundles/0a78dd797d7e03c76ddcd631784469d12dadcbc2896b711811cc946baedb4536/skills/fund-summarizer/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $fund-summarizer for <your task and constraints>.`
- Cursor or Claude Code: `/fund-summarizer <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/morningstar/skills/fund-summarizer`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/morningstar/skills/fund-summarizer`.
- Package source: `~/.codex/.tmp/plugins/plugins/morningstar`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-dbdb18d9d4e0`.
- Skill content SHA-256: `be1d68e1f49e5dcd3736ac7a3996d205d685f32992edeb53609a1d3670c69862`.
- Support bundle: `0a78dd797d7e03c76ddcd631784469d12dadcbc2896b711811cc946baedb4536`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-dbdb18d9d4e0
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
