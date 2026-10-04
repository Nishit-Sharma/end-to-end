# to-spec

Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed.

Read the [complete installed instructions](../../bundles/a14966ab384a6055fb7469981785d22fb3b97b7a93e58124e75393d7d11dae79/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $to-spec for <your task and constraints>.`
- Cursor or Claude Code: `/to-spec <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/skills/to-spec`.
- Resolved source: `~/.agents/skills/to-spec`.
- Package source: `~/.agents/skills/to-spec`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-ea844fd72adf`.
- Skill content SHA-256: `a14966ab384a6055fb7469981785d22fb3b97b7a93e58124e75393d7d11dae79`.
- Support bundle: `a14966ab384a6055fb7469981785d22fb3b97b7a93e58124e75393d7d11dae79`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-ea844fd72adf
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
