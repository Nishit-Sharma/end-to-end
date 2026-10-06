# principle-explain-the-number

Apply before you trust, report, or act on a number you measured: a speedup, a regression, a throughput, a latency, or an eval result. Find what limits it, and rule out that it measured something other than the work you think.

Read the [complete installed instructions](../../bundles/ceaeab6dc92b5c6c1a5460ee3b0bb4817cb120215af45d6ca45de7c7be3f36d4/skills/principle-explain-the-number/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $principle-explain-the-number for <your task and constraints>.`
- Cursor or Claude Code: `/principle-explain-the-number <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.claude/skills/principle-explain-the-number`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/ceaeab6dc92b5c6c1a5460ee3b0bb4817cb120215af45d6ca45de7c7be3f36d4/skills/principle-explain-the-number`.
- Package source: `~/.local/share/personal-ai-skills/bundles/ceaeab6dc92b5c6c1a5460ee3b0bb4817cb120215af45d6ca45de7c7be3f36d4`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-f0e00c8919a7`.
- Skill content SHA-256: `dca4bf3215c8817b978bd465ee87eaca2e7b8839054b17dfedc59b3d041ff5ca`.
- Support bundle: `ceaeab6dc92b5c6c1a5460ee3b0bb4817cb120215af45d6ca45de7c7be3f36d4`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-f0e00c8919a7
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
