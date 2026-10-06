# notion-spec-to-implementation

Turn Notion specs into implementation plans, tasks, and progress tracking; use when implementing PRDs/feature specs and creating Notion plans + tasks from them.

Read the [complete installed instructions](../../bundles/1dcc19385d641d8bbc010e756ac58414dddc62fd33a17b31880fa4c0f89ea8b4/skills/notion-spec-to-implementation/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $notion-spec-to-implementation for <your task and constraints>.`
- Cursor or Claude Code: `/notion-spec-to-implementation <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/notion/skills/notion-spec-to-implementation`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/notion/skills/notion-spec-to-implementation`.
- Package source: `~/.codex/.tmp/plugins/plugins/notion`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-4cdf076472a3`.
- Skill content SHA-256: `226ee9007188be3265a0b25d1b67206fcd5526fc891baf5deb583a0ae2747864`.
- Support bundle: `1dcc19385d641d8bbc010e756ac58414dddc62fd33a17b31880fa4c0f89ea8b4`.
- Notices: `skills/notion-knowledge-capture/LICENSE.txt`, `skills/notion-meeting-intelligence/LICENSE.txt`, `skills/notion-research-documentation/LICENSE.txt`, `skills/notion-spec-to-implementation/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-4cdf076472a3
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
