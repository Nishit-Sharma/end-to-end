# template-creator

Create or update a reusable personal Codex artifact-template skill. Use when the user invokes $template-creator or asks in natural language to create a reusable template from a reference document, presentation, spreadsheet, Google Docs, Slides, or Sheets link, ImageGen or Product Design image, email, Slack message, or Site project, or explicitly asks to edit or update a passed artifact-template skill. Do not use for one-off creation from an existing template.

Read the [complete installed instructions](../../bundles/df06268e266bc560e0fd83aff0793c933260c22513a2dd36b0a128f0ba5cfe79/skills/template-creator/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $template-creator for <your task and constraints>.`
- Cursor or Claude Code: `/template-creator <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/plugins/cache/openai-primary-runtime/template-creator/26.921.10847/skills/template-creator`.
- Resolved source: `~/.codex/plugins/cache/openai-primary-runtime/template-creator/26.921.10847/skills/template-creator`.
- Package source: `~/.codex/plugins/cache/openai-primary-runtime/template-creator/26.921.10847`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-a04e0b1fe310`.
- Skill content SHA-256: `f527774a53927972bf3774ff7d225d684a73cf05d4a1423c7771dd207ef1e27e`.
- Support bundle: `df06268e266bc560e0fd83aff0793c933260c22513a2dd36b0a128f0ba5cfe79`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-a04e0b1fe310
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
