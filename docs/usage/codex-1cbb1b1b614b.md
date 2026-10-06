# documents

Create, edit, redline, and comment on `.docx`, Word, and Google Docs-targeted document artifacts inside the container, with a strict render-and-verify workflow. Use `render_docx.py` to generate page PNGs (and optional PDF) for visual QA, then iterate until layout is flawless before delivering the final document.

Read the [complete installed instructions](../../bundles/6c3792bf405d4b1ab93abcf8631698cc8a3d76f8fbf97f450a6bc5f929bc9a15/skills/documents/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $documents for <your task and constraints>.`
- Cursor or Claude Code: `/documents <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cache/codex-runtimes/codex-primary-runtime/plugins/openai-primary-runtime/plugins/documents/skills/documents`.
- Resolved source: `~/.cache/codex-runtimes/codex-primary-runtime/plugins/openai-primary-runtime/plugins/documents/skills/documents`.
- Package source: `~/.cache/codex-runtimes/codex-primary-runtime/plugins/openai-primary-runtime/plugins/documents`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-1cbb1b1b614b`.
- Skill content SHA-256: `5c52bb7f97b92d0a25eb4c83d939a7519469ebe5fb0255476be9a52eaf35bcf1`.
- Support bundle: `6c3792bf405d4b1ab93abcf8631698cc8a3d76f8fbf97f450a6bc5f929bc9a15`.
- Notices: `skills/documents/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-1cbb1b1b614b
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
