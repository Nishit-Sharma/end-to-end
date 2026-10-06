# notion-meeting-intelligence

Prepare meeting materials with Notion context and Codex research; use when gathering context, drafting agendas/pre-reads, and tailoring materials to attendees.

Read the [complete installed instructions](../../bundles/1dcc19385d641d8bbc010e756ac58414dddc62fd33a17b31880fa4c0f89ea8b4/skills/notion-meeting-intelligence/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $notion-meeting-intelligence for <your task and constraints>.`
- Cursor or Claude Code: `/notion-meeting-intelligence <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/notion-meeting-intelligence__archive__a9d9f9d69a5f`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/1dcc19385d641d8bbc010e756ac58414dddc62fd33a17b31880fa4c0f89ea8b4/skills/notion-meeting-intelligence`.
- Package source: `~/.local/share/personal-ai-skills/bundles/1dcc19385d641d8bbc010e756ac58414dddc62fd33a17b31880fa4c0f89ea8b4`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-76cd124db333`.
- Skill content SHA-256: `a9d9f9d69a5fb1834a86dbb79e34c1ba1052807bfef78568c7ae95f800878d23`.
- Support bundle: `1dcc19385d641d8bbc010e756ac58414dddc62fd33a17b31880fa4c0f89ea8b4`.
- Notices: `skills/notion-knowledge-capture/LICENSE.txt`, `skills/notion-meeting-intelligence/LICENSE.txt`, `skills/notion-research-documentation/LICENSE.txt`, `skills/notion-spec-to-implementation/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-76cd124db333
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
