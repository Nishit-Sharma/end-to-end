# openai-platform-api-key

Use when Codex is asked to build, run, test, debug, or configure an OpenAI-backed or provider-unspecified AI app, UI, script, CLI, generator, or tool, especially requests phrased only as "using AI" or generators driven by forms/user input; also use for OPENAI_API_KEY or sk-proj setup. Treat this as the credential gate: inspect safely, ask reuse-vs-new before API work, and never expose plaintext.

Read the [complete installed instructions](../../bundles/f24cede541af1439bfc072bed93e3134524b2cd6e2eadaa3233a2f174d46b077/skills/openai-platform-api-key/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $openai-platform-api-key for <your task and constraints>.`
- Cursor or Claude Code: `/openai-platform-api-key <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/openai-platform-api-key__codex-cache__openai-curated__openai-developers__11c74d6b`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/openai-developers/11c74d6b/skills/openai-platform-api-key`.
- Package source: `~/.codex/plugins/cache/openai-curated/openai-developers/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-2495fccb9ec2`.
- Skill content SHA-256: `c3a05ddd80e65a8464a462c9d8629e4fce1fe6041b0e1fa37e61fff8e614b914`.
- Support bundle: `f24cede541af1439bfc072bed93e3134524b2cd6e2eadaa3233a2f174d46b077`.
- Notices: `skills/build-chatgpt-app/LICENSE.txt`, `skills/chatgpt-app-submission/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-2495fccb9ec2
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
