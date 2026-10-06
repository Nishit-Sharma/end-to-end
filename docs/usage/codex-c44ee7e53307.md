# Zotero

Use Zotero Desktop from Codex to enable/probe the local API, search a local Zotero library, list items/collections/tags, export BibTeX, insert citation keys into LaTeX or Markdown drafts, read indexed full text when requested, and import BibTeX/RIS records into Zotero through the connector server. Use when the user mentions Zotero, citations, references.bib, BibTeX export, local Zotero API, localhost:23119, or adding citations from a Zotero library.

Read the [complete installed instructions](../../bundles/23bf678d23119dce54c1aa3d3e4cbe631bfcafcc72612a18b5c6a9f570a0d47a/skills/zotero/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $Zotero for <your task and constraints>.`
- Cursor or Claude Code: `/Zotero <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/zotero/skills/zotero`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/zotero/skills/zotero`.
- Package source: `~/.codex/.tmp/plugins/plugins/zotero`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-c44ee7e53307`.
- Skill content SHA-256: `84f5b3dbe4831c68f167725ee2e4321acfbdb81c49adbb513015c67ac48d3d2c`.
- Support bundle: `23bf678d23119dce54c1aa3d3e4cbe631bfcafcc72612a18b5c6a9f570a0d47a`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-c44ee7e53307
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
