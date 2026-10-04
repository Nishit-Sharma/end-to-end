# agents-sdk

Build, run, deploy, and evaluate OpenAI Agents SDK apps from Codex. Use when the user asks to create or adapt an Agents SDK app, build from a prompt or Codex thread, prepare a runnable agent prototype, add a focused eval harness, or deploy locally through the Agents SDK Deployment Manager.

Read the [complete installed instructions](../../bundles/f24cede541af1439bfc072bed93e3134524b2cd6e2eadaa3233a2f174d46b077/skills/agents-sdk/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $agents-sdk for <your task and constraints>.`
- Cursor or Claude Code: `/agents-sdk <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/agents-sdk__codex-cache__openai-curated__openai-developers__11c74d6b`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/openai-developers/11c74d6b/skills/agents-sdk`.
- Package source: `~/.codex/plugins/cache/openai-curated/openai-developers/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-c661c986d2f0`.
- Skill content SHA-256: `b27524bf9a3d195b16336c7d264235c6e7fc6438609754bab9209e6bf2cee557`.
- Support bundle: `f24cede541af1439bfc072bed93e3134524b2cd6e2eadaa3233a2f174d46b077`.
- Notices: `skills/build-chatgpt-app/LICENSE.txt`, `skills/chatgpt-app-submission/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-c661c986d2f0
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
