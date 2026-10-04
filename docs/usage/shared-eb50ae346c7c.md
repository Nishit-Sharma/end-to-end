# gh-address-comments

Address actionable GitHub pull request review feedback. Use when the user wants to inspect unresolved review threads, requested changes, or inline review comments on a PR, then implement selected fixes. Use the GitHub app for PR metadata and flat comment reads, and use the bundled GraphQL script via `gh` whenever thread-level state, resolution status, or inline review context matters.

Read the [complete installed instructions](../../bundles/2366ff8d6aece5c5e6117881caa85dd190e4f658cc8498be29f2698e83f28876/skills/gh-address-comments/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $gh-address-comments for <your task and constraints>.`
- Cursor or Claude Code: `/gh-address-comments <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/gh-address-comments__codex-cache__openai-curated__github__11c74d6b`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/github/11c74d6b/skills/gh-address-comments`.
- Package source: `~/.codex/plugins/cache/openai-curated/github/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-eb50ae346c7c`.
- Skill content SHA-256: `2f3083b3c1fec631ff3cffad080969233689173b3e21a0144540984fd47e0b0a`.
- Support bundle: `2366ff8d6aece5c5e6117881caa85dd190e4f658cc8498be29f2698e83f28876`.
- Notices: `skills/gh-address-comments/LICENSE.txt`, `skills/gh-fix-ci/LICENSE.txt`, `skills/yeet/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-eb50ae346c7c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
