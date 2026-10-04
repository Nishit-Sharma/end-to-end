# notion-meeting-intelligence

Prepare meeting materials with Notion context and supplemental research; use when gathering context, drafting agendas/pre-reads, and tailoring materials to attendees.

Read the [complete installed instructions](../../bundles/ddb266804d0756b1923992c566dba0dabe84a45d009c4297cdf14bb7eb50f822/skills/notion-meeting-intelligence/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $notion-meeting-intelligence for <your task and constraints>.`
- Cursor or Claude Code: `/notion-meeting-intelligence <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/codex/openai-curated-remote/notion/skills/notion-meeting-intelligence`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/notion/0.1.8/skills/notion-meeting-intelligence`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/notion/0.1.8`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-f2cc14ff2595`.
- Skill content SHA-256: `486524df7f039e6c92e313df1ba29ae0948079cd787eb7679b14e2fc71af383b`.
- Support bundle: `ddb266804d0756b1923992c566dba0dabe84a45d009c4297cdf14bb7eb50f822`.
- Notices: `skills/notion-knowledge-capture/LICENSE.txt`, `skills/notion-meeting-intelligence/LICENSE.txt`, `skills/notion-research-documentation/LICENSE.txt`, `skills/notion-spec-to-implementation/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-f2cc14ff2595
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


