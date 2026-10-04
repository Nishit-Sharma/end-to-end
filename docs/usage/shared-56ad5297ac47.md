# gh-address-comments

Help address review/issue comments on the open GitHub PR for the current branch using gh CLI; verify gh auth first and prompt the user to authenticate if not logged in.

Read the [complete installed instructions](../../bundles/426ac596cf22d1cc4fd37b75cd23e7e557371e9b6be726b28f2f0853c3a913ca/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $gh-address-comments for <your task and constraints>.`
- Cursor or Claude Code: `/gh-address-comments <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/gh-address-comments__source____Users__sharm1__.codex__vendor_imports__skills__skills__.curated`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/gh-address-comments`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/gh-address-comments`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-56ad5297ac47`.
- Skill content SHA-256: `426ac596cf22d1cc4fd37b75cd23e7e557371e9b6be726b28f2f0853c3a913ca`.
- Support bundle: `426ac596cf22d1cc4fd37b75cd23e7e557371e9b6be726b28f2f0853c3a913ca`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-56ad5297ac47
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


