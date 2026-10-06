# build-chatgpt-app

Build, scaffold, refactor, and troubleshoot ChatGPT Apps SDK applications that combine an MCP server and widget UI. Use when Codex needs to design tools, register UI resources, wire the MCP Apps bridge or ChatGPT compatibility APIs, apply Apps SDK metadata or CSP or domain settings, or produce a docs-aligned project scaffold. Prefer a docs-first workflow by invoking the openai-docs skill or OpenAI developer docs MCP tools before generating code.

Read the [complete installed instructions](../../bundles/f24cede541af1439bfc072bed93e3134524b2cd6e2eadaa3233a2f174d46b077/skills/build-chatgpt-app/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $build-chatgpt-app for <your task and constraints>.`
- Cursor or Claude Code: `/build-chatgpt-app <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/openai-developers/skills/build-chatgpt-app`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/openai-developers/skills/build-chatgpt-app`.
- Package source: `~/.codex/.tmp/plugins/plugins/openai-developers`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-0407bfed95e2`.
- Skill content SHA-256: `6dcb8220194b12e5caa6ff97ca82feafa8b01f5d155301e10b5d71d7f798a394`.
- Support bundle: `f24cede541af1439bfc072bed93e3134524b2cd6e2eadaa3233a2f174d46b077`.
- Notices: `skills/build-chatgpt-app/LICENSE.txt`, `skills/chatgpt-app-submission/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-0407bfed95e2
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
