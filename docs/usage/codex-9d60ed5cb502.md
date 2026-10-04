# gh-fix-ci

Use when a user asks to debug or fix failing GitHub PR checks that run in GitHub Actions. Use the GitHub app from this plugin for PR metadata and patch context, and use `gh` for Actions check and log inspection before implementing any approved fix.

Read the [complete installed instructions](../../bundles/2366ff8d6aece5c5e6117881caa85dd190e4f658cc8498be29f2698e83f28876/skills/gh-fix-ci/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $gh-fix-ci for <your task and constraints>.`
- Cursor or Claude Code: `/gh-fix-ci <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/codex/openai-curated/github/skills/gh-fix-ci`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/github/11c74d6b/skills/gh-fix-ci`.
- Package source: `~/.codex/plugins/cache/openai-curated/github/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-9d60ed5cb502`.
- Skill content SHA-256: `bfe65db597ceae4adfa663020a7aa1960ef70d0aadda7418fd965dafe4b9ca2e`.
- Support bundle: `2366ff8d6aece5c5e6117881caa85dd190e4f658cc8498be29f2698e83f28876`.
- Notices: `skills/gh-address-comments/LICENSE.txt`, `skills/gh-fix-ci/LICENSE.txt`, `skills/yeet/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-9d60ed5cb502
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
