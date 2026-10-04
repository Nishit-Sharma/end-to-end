# setup-matt-pocock-skills

Configure this repo for the engineering skills: set up its issue tracker, triage label vocabulary, and domain doc layout. Run once before first use of the other engineering skills.

Read the [complete installed instructions](../../bundles/7d5b774bffdc93daebf18935614d83d285747dd31286dcfe2f7766cdd98418e8/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $setup-matt-pocock-skills for <your task and constraints>.`
- Cursor or Claude Code: `/setup-matt-pocock-skills <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/skills/setup-matt-pocock-skills`.
- Resolved source: `~/.agents/skills/setup-matt-pocock-skills`.
- Package source: `~/.agents/skills/setup-matt-pocock-skills`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-2b3e5ec19ad0`.
- Skill content SHA-256: `7d5b774bffdc93daebf18935614d83d285747dd31286dcfe2f7766cdd98418e8`.
- Support bundle: `7d5b774bffdc93daebf18935614d83d285747dd31286dcfe2f7766cdd98418e8`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-2b3e5ec19ad0
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
