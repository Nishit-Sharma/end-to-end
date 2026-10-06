# sharepoint-site-discovery

Resolve the right SharePoint site, library, and folder before file work. Use when the user needs to find the right site context, browse a known site, inspect document libraries, or narrow the correct folder before fetching or editing a file.

Read the [complete installed instructions](../../bundles/a90f77d92f6eca20bac2e8e72d9c58510da0ca49c6309fe1f3842ad5dc105071/skills/sharepoint-site-discovery/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $sharepoint-site-discovery for <your task and constraints>.`
- Cursor or Claude Code: `/sharepoint-site-discovery <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/sharepoint-site-discovery`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/sharepoint/skills/sharepoint-site-discovery`.
- Package source: `~/.codex/.tmp/plugins/plugins/sharepoint`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-8fae017d6afb`.
- Skill content SHA-256: `e42547f9e31f57ae11f2b6724dbdfa7d7ae44d1eb8bfa21a4171b5532df73cf9`.
- Support bundle: `a90f77d92f6eca20bac2e8e72d9c58510da0ca49c6309fe1f3842ad5dc105071`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-8fae017d6afb
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
