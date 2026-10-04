# openai-api-troubleshooting

Use when an OpenAI API request fails and Codex needs to classify the likely cause, explain the next step, and route to the right follow-up. Covers common runtime failures such as blocked outbound network access, invalid credentials, exhausted API quota or credits, rate limits, and model, project, or organization access issues; delegate key provisioning to openai-platform-api-key and current documentation lookups to openai-docs.

Read the [complete installed instructions](../../bundles/f24cede541af1439bfc072bed93e3134524b2cd6e2eadaa3233a2f174d46b077/skills/openai-api-troubleshooting/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $openai-api-troubleshooting for <your task and constraints>.`
- Cursor or Claude Code: `/openai-api-troubleshooting <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/openai-api-troubleshooting__codex-cache__openai-curated__openai-developers__11c74d6b`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/openai-developers/11c74d6b/skills/openai-api-troubleshooting`.
- Package source: `~/.codex/plugins/cache/openai-curated/openai-developers/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-1fd07feeabfa`.
- Skill content SHA-256: `56b417aebfb1da237a4c4fe9050100affe5878b7a3322ec11e9696982e662c6c`.
- Support bundle: `f24cede541af1439bfc072bed93e3134524b2cd6e2eadaa3233a2f174d46b077`.
- Notices: `skills/build-chatgpt-app/LICENSE.txt`, `skills/chatgpt-app-submission/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-1fd07feeabfa
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


