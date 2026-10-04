# openai-docs

Use for Codex models/pricing, scheduled tasks, skills, settings, setup, troubleshooting, customization, automations, and self-knowledge—including 'you,' 'your,' 'this app,' or 'this coding agent' when they refer to Codex—and for OpenAI APIs/products and ChatGPT Work. Also use for model choice/migration, prompting, SDKs, Responses, Realtime, agents, evals, and Chat/Work/Codex comparisons. Do not use for generic app/software tasks that merely mention Codex.

Read the [complete installed instructions](../../bundles/0d1e1956b5874f6d1df3ac8b40c1b363106675c4a61d5704e6ab36f8c690d2c0/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $openai-docs for <your task and constraints>.`
- Cursor or Claude Code: `/openai-docs <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/openai-docs`.
- Resolved source: `~/.codex/skills/.system/openai-docs`.
- Package source: `~/.codex/skills/.system/openai-docs`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-4fc1df44990f`.
- Skill content SHA-256: `0d1e1956b5874f6d1df3ac8b40c1b363106675c4a61d5704e6ab36f8c690d2c0`.
- Support bundle: `0d1e1956b5874f6d1df3ac8b40c1b363106675c4a61d5704e6ab36f8c690d2c0`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-4fc1df44990f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


