# chatgpt-apps

Build, scaffold, refactor, and troubleshoot ChatGPT Apps SDK applications that combine an MCP server and widget UI. Use when Codex needs to design tools, register UI resources, wire the MCP Apps bridge or ChatGPT compatibility APIs, apply Apps SDK metadata or CSP or domain settings, or produce a docs-aligned project scaffold. Prefer a docs-first workflow by invoking the openai-docs skill or OpenAI developer docs MCP tools before generating code.

Read the [complete installed instructions](../../bundles/9337b263818bbdc591b68c9b3c76065fc139ad4a6be4f97f7a7f9dc8d5682609/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $chatgpt-apps for <your task and constraints>.`
- Cursor or Claude Code: `/chatgpt-apps <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/chatgpt-apps`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/chatgpt-apps`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/chatgpt-apps`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-5ad51ed2f39e`.
- Skill content SHA-256: `9337b263818bbdc591b68c9b3c76065fc139ad4a6be4f97f7a7f9dc8d5682609`.
- Support bundle: `9337b263818bbdc591b68c9b3c76065fc139ad4a6be4f97f7a7f9dc8d5682609`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-5ad51ed2f39e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
