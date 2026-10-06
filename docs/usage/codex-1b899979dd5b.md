# yeet

Publish local changes to GitHub by confirming scope, committing intentionally, pushing the branch, and opening a draft PR through the GitHub app from this plugin, with `gh` used only as a fallback where connector coverage is insufficient.

Read the [complete installed instructions](../../bundles/2366ff8d6aece5c5e6117881caa85dd190e4f658cc8498be29f2698e83f28876/skills/yeet/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $yeet for <your task and constraints>.`
- Cursor or Claude Code: `/yeet <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/github/skills/yeet`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/github/skills/yeet`.
- Package source: `~/.codex/.tmp/plugins/plugins/github`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-1b899979dd5b`.
- Skill content SHA-256: `f14ee6e75d989cbe281f0150b0cc0872ddee83e5fd27f56dc929a206ac8f4fe0`.
- Support bundle: `2366ff8d6aece5c5e6117881caa85dd190e4f658cc8498be29f2698e83f28876`.
- Notices: `skills/gh-address-comments/LICENSE.txt`, `skills/gh-fix-ci/LICENSE.txt`, `skills/yeet/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-1b899979dd5b
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
