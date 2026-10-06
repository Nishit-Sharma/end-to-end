# notion-spec-to-implementation

Turn Notion specs into implementation plans, tasks, and progress tracking; use when implementing PRDs/feature specs and creating Notion plans + tasks from them.

Read the [complete installed instructions](../../bundles/3e45063e7c5cb3f109f1d0337ccf31710dd27160e99f5f80876ec83454223419/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $notion-spec-to-implementation for <your task and constraints>.`
- Cursor or Claude Code: `/notion-spec-to-implementation <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/notion-spec-to-implementation`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/3e45063e7c5cb3f109f1d0337ccf31710dd27160e99f5f80876ec83454223419`.
- Package source: `~/.local/share/personal-ai-skills/bundles/3e45063e7c5cb3f109f1d0337ccf31710dd27160e99f5f80876ec83454223419`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-f74376dbe5f0`.
- Skill content SHA-256: `3e45063e7c5cb3f109f1d0337ccf31710dd27160e99f5f80876ec83454223419`.
- Support bundle: `3e45063e7c5cb3f109f1d0337ccf31710dd27160e99f5f80876ec83454223419`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-f74376dbe5f0
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
