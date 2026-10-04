# openai-docs

Use when the user asks how to build with OpenAI products or APIs, asks about Codex itself or choosing Codex surfaces, needs up-to-date official documentation with citations, help choosing the latest model for a use case, or model upgrade and prompt-upgrade guidance; use OpenAI docs MCP tools for non-Codex docs questions, use the Codex manual helper first for broad Codex self-knowledge, and restrict fallback browsing to official OpenAI domains.

Read the [complete installed instructions](../../bundles/77773c06deaf65a9702c533c7a214da27a5bf0ec9048c1f3561ce4ac67d8bf98/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $openai-docs for <your task and constraints>.`
- Cursor or Claude Code: `/openai-docs <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/openai-docs__source____Users__sharm1__.codex__vendor_imports__skills__skills__.curated`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/openai-docs`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/openai-docs`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-5554ec5729fe`.
- Skill content SHA-256: `77773c06deaf65a9702c533c7a214da27a5bf0ec9048c1f3561ce4ac67d8bf98`.
- Support bundle: `77773c06deaf65a9702c533c7a214da27a5bf0ec9048c1f3561ce4ac67d8bf98`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-5554ec5729fe
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
