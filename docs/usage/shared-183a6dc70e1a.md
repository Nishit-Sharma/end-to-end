# google-docs

Connector-first Google Docs creation and editing in local Codex plugin sessions, with direct native create and batchUpdate workflows for simple docs, DOCX-first import for polished deliverables, target-document checks, smart chip and building-block reconstruction, connector-readback verification, and reference routing for formatting, citations, tables, and write-safety.

Read the [complete installed instructions](../../bundles/9210093b51db37a6138d4da0c07acf8ef94262e3ddd173b97d138725da5dce1b/skills/google-docs/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $google-docs for <your task and constraints>.`
- Cursor or Claude Code: `/google-docs <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/google-docs__archive__c0656edbfa59`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/9210093b51db37a6138d4da0c07acf8ef94262e3ddd173b97d138725da5dce1b/skills/google-docs`.
- Package source: `~/.local/share/personal-ai-skills/bundles/9210093b51db37a6138d4da0c07acf8ef94262e3ddd173b97d138725da5dce1b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-183a6dc70e1a`.
- Skill content SHA-256: `c0656edbfa59905e4a14fdf00568ac9699d2f697349dfaf852b41da43da6e9ea`.
- Support bundle: `9210093b51db37a6138d4da0c07acf8ef94262e3ddd173b97d138725da5dce1b`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-183a6dc70e1a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
