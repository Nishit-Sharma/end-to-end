# yeet

Publish local changes to GitHub by confirming scope, committing intentionally, pushing the branch, and opening a draft PR through the GitHub app from this plugin, with `gh` used only as a fallback where connector coverage is insufficient.

Read the [complete installed instructions](../../bundles/2366ff8d6aece5c5e6117881caa85dd190e4f658cc8498be29f2698e83f28876/skills/yeet/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $yeet for <your task and constraints>.`
- Cursor or Claude Code: `/yeet <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/yeet__codex-cache__openai-curated__github__11c74d6b`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/github/11c74d6b/skills/yeet`.
- Package source: `~/.codex/plugins/cache/openai-curated/github/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-1603a3cbbe03`.
- Skill content SHA-256: `f14ee6e75d989cbe281f0150b0cc0872ddee83e5fd27f56dc929a206ac8f4fe0`.
- Support bundle: `2366ff8d6aece5c5e6117881caa85dd190e4f658cc8498be29f2698e83f28876`.
- Notices: `skills/gh-address-comments/LICENSE.txt`, `skills/gh-fix-ci/LICENSE.txt`, `skills/yeet/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-1603a3cbbe03
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
