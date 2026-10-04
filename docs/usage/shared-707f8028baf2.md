# fund-comparison

Use when comparing 2 to 4 funds or ETFs with Morningstar ratings, returns, risk, and holdings data.

Read the [complete installed instructions](../../bundles/0a78dd797d7e03c76ddcd631784469d12dadcbc2896b711811cc946baedb4536/skills/fund-comparison/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $fund-comparison for <your task and constraints>.`
- Cursor or Claude Code: `/fund-comparison <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/fund-comparison`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/morningstar/skills/fund-comparison`.
- Package source: `~/.codex/.tmp/plugins/plugins/morningstar`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-707f8028baf2`.
- Skill content SHA-256: `6b9caa709bb2432a7c8d097d0023f17923bc01628f51e6e29bf4a3808c977325`.
- Support bundle: `0a78dd797d7e03c76ddcd631784469d12dadcbc2896b711811cc946baedb4536`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-707f8028baf2
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
