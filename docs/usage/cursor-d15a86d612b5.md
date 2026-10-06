# verification

Full-story verification — infers what the user is building, then verifies the complete flow end-to-end: browser → API → data → response. Triggers on dev server start and 'why isn't this working' signals.

Read the [complete installed instructions](../../bundles/7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23/skills/verification/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $verification for <your task and constraints>.`
- Cursor or Claude Code: `/verification <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/marketplaces/github.com/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97/skills/verification`.
- Resolved source: `~/.cursor/plugins/marketplaces/github.com/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97/skills/verification`.
- Package source: `~/.cursor/plugins/marketplaces/github.com/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-d15a86d612b5`.
- Skill content SHA-256: `6e7795dff80f3d582be434de5ebcb95d945c5dfb91bf7ef6c8ba6cdfaee0b50d`.
- Support bundle: `7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-d15a86d612b5
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
