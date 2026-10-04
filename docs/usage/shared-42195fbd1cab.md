# chatgpt-app-submission

Inspect a ChatGPT Apps MCP server codebase and generate chatgpt-app-submission.json with app info suggestions, tool hint justifications, test cases, and negative test cases, then report review-check findings and outputSchema warnings for submission review.

Read the [complete installed instructions](../../bundles/f24cede541af1439bfc072bed93e3134524b2cd6e2eadaa3233a2f174d46b077/skills/chatgpt-app-submission/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $chatgpt-app-submission for <your task and constraints>.`
- Cursor or Claude Code: `/chatgpt-app-submission <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/chatgpt-app-submission__codex-cache__openai-curated__openai-developers__11c74d6b`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/openai-developers/11c74d6b/skills/chatgpt-app-submission`.
- Package source: `~/.codex/plugins/cache/openai-curated/openai-developers/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-42195fbd1cab`.
- Skill content SHA-256: `8882ca9a7ce4124492954815f6a734075019a75d009b476baf6286deafeb17c2`.
- Support bundle: `f24cede541af1439bfc072bed93e3134524b2cd6e2eadaa3233a2f174d46b077`.
- Notices: `skills/build-chatgpt-app/LICENSE.txt`, `skills/chatgpt-app-submission/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-42195fbd1cab
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


