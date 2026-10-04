# notion-spec-to-implementation

Turn Notion specs into implementation plans, tasks, and progress tracking; use when implementing PRDs/feature specs and creating Notion plans + tasks from them.

Read the [complete installed instructions](../../bundles/ddb266804d0756b1923992c566dba0dabe84a45d009c4297cdf14bb7eb50f822/skills/notion-spec-to-implementation/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $notion-spec-to-implementation for <your task and constraints>.`
- Cursor or Claude Code: `/notion-spec-to-implementation <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/codex/openai-curated-remote/notion/skills/notion-spec-to-implementation`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/notion/0.1.8/skills/notion-spec-to-implementation`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/notion/0.1.8`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-d2cc51fe098d`.
- Skill content SHA-256: `f79cd0673763a5e7736d60cdaf1ef2da007af216189620316bb9631c3b05926c`.
- Support bundle: `ddb266804d0756b1923992c566dba0dabe84a45d009c4297cdf14bb7eb50f822`.
- Notices: `skills/notion-knowledge-capture/LICENSE.txt`, `skills/notion-meeting-intelligence/LICENSE.txt`, `skills/notion-research-documentation/LICENSE.txt`, `skills/notion-spec-to-implementation/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-d2cc51fe098d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


