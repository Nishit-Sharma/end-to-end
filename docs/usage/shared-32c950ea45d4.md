# yeet

Use only when the user explicitly asks to stage, commit, push, and open a GitHub pull request in one flow using the GitHub CLI (`gh`).

Read the [complete installed instructions](../../bundles/ccdea78f32bf1ea5a1f255d0b4f3f0e9a8ca37bf840a2e1ac06679cbc060e659/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $yeet for <your task and constraints>.`
- Cursor or Claude Code: `/yeet <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/yeet__source____Users__sharm1__.codex__vendor_imports__skills__skills__.curated`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/yeet`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/yeet`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-32c950ea45d4`.
- Skill content SHA-256: `ccdea78f32bf1ea5a1f255d0b4f3f0e9a8ca37bf840a2e1ac06679cbc060e659`.
- Support bundle: `ccdea78f32bf1ea5a1f255d0b4f3f0e9a8ca37bf840a2e1ac06679cbc060e659`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-32c950ea45d4
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


