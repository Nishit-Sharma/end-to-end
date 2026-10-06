# github

Triage and orient GitHub repository, pull request, and issue work through the connected GitHub app. Use when the user asks for general GitHub help, wants PR or issue summaries, or needs repository context before choosing a more specific GitHub workflow.

Read the [complete installed instructions](../../bundles/2366ff8d6aece5c5e6117881caa85dd190e4f658cc8498be29f2698e83f28876/skills/github/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $github for <your task and constraints>.`
- Cursor or Claude Code: `/github <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/github/skills/github`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/github/skills/github`.
- Package source: `~/.codex/.tmp/plugins/plugins/github`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-13627edf337a`.
- Skill content SHA-256: `5062e872a83b062e9925bb130240494a34b7c5aa1e16268d63f3fcb9d720f902`.
- Support bundle: `2366ff8d6aece5c5e6117881caa85dd190e4f658cc8498be29f2698e83f28876`.
- Notices: `skills/gh-address-comments/LICENSE.txt`, `skills/gh-fix-ci/LICENSE.txt`, `skills/yeet/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-13627edf337a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
