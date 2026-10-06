# fund-screener

Use when screening funds or ETFs by Morningstar category, ratings, fees, assets, returns, or risk.

Read the [complete installed instructions](../../bundles/0a78dd797d7e03c76ddcd631784469d12dadcbc2896b711811cc946baedb4536/skills/fund-screener/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $fund-screener for <your task and constraints>.`
- Cursor or Claude Code: `/fund-screener <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/fund-screener`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/morningstar/skills/fund-screener`.
- Package source: `~/.codex/.tmp/plugins/plugins/morningstar`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-d4fb7bd94dc1`.
- Skill content SHA-256: `df8edf06117eabfd0ab6fa8e7028fd63c206ff1e70a7bf865523338147313617`.
- Support bundle: `0a78dd797d7e03c76ddcd631784469d12dadcbc2896b711811cc946baedb4536`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-d4fb7bd94dc1
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
