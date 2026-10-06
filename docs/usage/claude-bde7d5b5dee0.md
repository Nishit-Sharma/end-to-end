# jupyter-notebook

Use when the user asks to create, scaffold, or edit Jupyter notebooks (`.ipynb`) for experiments, explorations, or tutorials; prefer the bundled templates and run the helper script `new_notebook.py` to generate a clean starting notebook.

Read the [complete installed instructions](../../bundles/4e20df0b5fe346ce3d4a51981fb947cbcfa09170545cfcfa099ebb8d2af07b11/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $jupyter-notebook for <your task and constraints>.`
- Cursor or Claude Code: `/jupyter-notebook <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/jupyter-notebook`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/jupyter-notebook`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/jupyter-notebook`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-bde7d5b5dee0`.
- Skill content SHA-256: `4e20df0b5fe346ce3d4a51981fb947cbcfa09170545cfcfa099ebb8d2af07b11`.
- Support bundle: `4e20df0b5fe346ce3d4a51981fb947cbcfa09170545cfcfa099ebb8d2af07b11`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-bde7d5b5dee0
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
