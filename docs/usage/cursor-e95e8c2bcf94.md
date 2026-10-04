# thermos

Launch both thermo-nuclear review subagents in parallel, then synthesize their findings. Use for thermos, double thermo review, or combined bug/security and code-quality branch audits.

Read the [complete installed instructions](../../bundles/61457324d31d604da16a73b0fa3de740635650ba6b66885377ee5b3b0be5341d/skills/thermos/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $thermos for <your task and constraints>.`
- Cursor or Claude Code: `/thermos <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.cursor/plugins/cache/cursor-public/thermos/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/skills/thermos`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/thermos/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/skills/thermos`.
- Package source: `~/.cursor/plugins/cache/cursor-public/thermos/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-e95e8c2bcf94`.
- Skill content SHA-256: `a8820c1a1531b310b66bbb801090577ec61c5672cc65e7d3e1e44c27dedc70b1`.
- Support bundle: `61457324d31d604da16a73b0fa3de740635650ba6b66885377ee5b3b0be5341d`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-e95e8c2bcf94
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


