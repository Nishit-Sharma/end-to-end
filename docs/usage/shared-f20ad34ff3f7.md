# document-generate

Generate missing documentation from scratch for a feature, module, or entire project. Uses the Diataxis framework (tutorial / how-to / reference / explanation) to produce complete, structured documentation. Can be invoked standalone or called by /document-release when it finds coverage gaps. Use when asked to "write docs", "generate documentation", "document this feature", "create a tutorial", or "explain this module". (gstack)

Read the [complete installed instructions](../../bundles/882c245b3b0ade479db961a68a9cb32e08146256933c516f63a914749f93c668/.agents/skills/gstack-document-generate/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $document-generate for <your task and constraints>.`
- Cursor or Claude Code: `/document-generate <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/gstack/.agents/skills/gstack-document-generate`.
- Resolved source: `~/.agents/skills/gstack/.agents/skills/gstack-document-generate`.
- Package source: `~/.agents/skills/gstack`.
- Upstream repository: https://github.com/garrytan/gstack.
- Stable archive entry: `shared-f20ad34ff3f7`.
- Skill content SHA-256: `c02d34b5d0a5e9fe4ec5359c0239e137e540fd0c2f9278c6c2d408f6c81dbce9`.
- Support bundle: `882c245b3b0ade479db961a68a9cb32e08146256933c516f63a914749f93c668`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-f20ad34ff3f7
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
