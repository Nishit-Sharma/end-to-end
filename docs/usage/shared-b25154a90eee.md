# principle-outcome-oriented-execution

Apply during planned rewrites and migrations with explicit phase boundaries. Converge on the target architecture; don't preserve smooth intermediate states with throwaway compatibility code.

Read the [complete installed instructions](../../bundles/ceaeab6dc92b5c6c1a5460ee3b0bb4817cb120215af45d6ca45de7c7be3f36d4/skills/principle-outcome-oriented-execution/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $principle-outcome-oriented-execution for <your task and constraints>.`
- Cursor or Claude Code: `/principle-outcome-oriented-execution <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/skills/principle-outcome-oriented-execution`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/pstack/e5a8186d7b43be8d6ac4452440fbead5f1a51c70/skills/principle-outcome-oriented-execution`.
- Package source: `~/.cursor/plugins/cache/cursor-public/pstack/e5a8186d7b43be8d6ac4452440fbead5f1a51c70`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-b25154a90eee`.
- Skill content SHA-256: `001d824a601a251e05ed9057e049f325d2106ba93e2ec758bf3d2beed3d9dd46`.
- Support bundle: `ceaeab6dc92b5c6c1a5460ee3b0bb4817cb120215af45d6ca45de7c7be3f36d4`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-b25154a90eee
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
