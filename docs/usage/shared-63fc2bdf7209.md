# thermos

Launch both thermo-nuclear review subagents in parallel, then synthesize their findings. Use for thermos, double thermo review, or combined bug/security and code-quality branch audits.

Read the [complete installed instructions](../../bundles/a8820c1a1531b310b66bbb801090577ec61c5672cc65e7d3e1e44c27dedc70b1/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $thermos for <your task and constraints>.`
- Cursor or Claude Code: `/thermos <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/skills/thermos`.
- Resolved source: `~/.agents/skills/thermos`.
- Package source: `~/.agents/skills/thermos`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-63fc2bdf7209`.
- Skill content SHA-256: `a8820c1a1531b310b66bbb801090577ec61c5672cc65e7d3e1e44c27dedc70b1`.
- Support bundle: `a8820c1a1531b310b66bbb801090577ec61c5672cc65e7d3e1e44c27dedc70b1`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-63fc2bdf7209
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
