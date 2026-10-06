# gh-address-comments

Address actionable GitHub pull request review feedback. Use when the user wants to inspect unresolved review threads, requested changes, or inline review comments on a PR, then implement selected fixes. Use the GitHub app for PR metadata and flat comment reads, and use the bundled GraphQL script via `gh` whenever thread-level state, resolution status, or inline review context matters.

Read the [complete installed instructions](../../bundles/2366ff8d6aece5c5e6117881caa85dd190e4f658cc8498be29f2698e83f28876/skills/gh-address-comments/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $gh-address-comments for <your task and constraints>.`
- Cursor or Claude Code: `/gh-address-comments <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/github/skills/gh-address-comments`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/github/skills/gh-address-comments`.
- Package source: `~/.codex/.tmp/plugins/plugins/github`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-7d4c9677cc2a`.
- Skill content SHA-256: `2f3083b3c1fec631ff3cffad080969233689173b3e21a0144540984fd47e0b0a`.
- Support bundle: `2366ff8d6aece5c5e6117881caa85dd190e4f658cc8498be29f2698e83f28876`.
- Notices: `skills/gh-address-comments/LICENSE.txt`, `skills/gh-fix-ci/LICENSE.txt`, `skills/yeet/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-7d4c9677cc2a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
