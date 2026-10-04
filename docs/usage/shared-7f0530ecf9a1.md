# pdf

Use when tasks involve reading, creating, or reviewing PDF files where rendering and layout matter; prefer visual checks by rendering pages (Poppler) and use Python tools such as `reportlab`, `pdfplumber`, and `pypdf` for generation and extraction.

Read the [complete installed instructions](../../bundles/339309322e7e0391dc8cb5af96be8cba67fd810666d68a65a6e9870c418260cd/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $pdf for <your task and constraints>.`
- Cursor or Claude Code: `/pdf <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/pdf__source____Users__sharm1__.codex__vendor_imports__skills__skills__.curated`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/pdf`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/pdf`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-7f0530ecf9a1`.
- Skill content SHA-256: `339309322e7e0391dc8cb5af96be8cba67fd810666d68a65a6e9870c418260cd`.
- Support bundle: `339309322e7e0391dc8cb5af96be8cba67fd810666d68a65a6e9870c418260cd`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-7f0530ecf9a1
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


