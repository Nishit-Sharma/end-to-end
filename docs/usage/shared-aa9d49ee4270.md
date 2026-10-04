# notion-knowledge-capture

Capture conversations and decisions into structured Notion pages; use when turning chats/notes into wiki entries, how-tos, decisions, or FAQs with proper linking.

Read the [complete installed instructions](../../bundles/ddb266804d0756b1923992c566dba0dabe84a45d009c4297cdf14bb7eb50f822/skills/notion-knowledge-capture/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $notion-knowledge-capture for <your task and constraints>.`
- Cursor or Claude Code: `/notion-knowledge-capture <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/notion-knowledge-capture__codex-cache__openai-curated-remote__notion__0.1.7`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/notion/0.1.8/skills/notion-knowledge-capture`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/notion/0.1.8`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-aa9d49ee4270`.
- Skill content SHA-256: `c3926aab48c0e88d9cb35d57944db11a51853982757f00f86c4064fe9923f131`.
- Support bundle: `ddb266804d0756b1923992c566dba0dabe84a45d009c4297cdf14bb7eb50f822`.
- Notices: `skills/notion-knowledge-capture/LICENSE.txt`, `skills/notion-meeting-intelligence/LICENSE.txt`, `skills/notion-research-documentation/LICENSE.txt`, `skills/notion-spec-to-implementation/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-aa9d49ee4270
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


