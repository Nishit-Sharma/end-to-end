# verification-before-completion

Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any success claims; evidence before assertions always

Read the [complete installed instructions](../../bundles/d0dffba087db830a4ff140389db11a814705be0c3ce611f0fea89b9470f60403/skills/verification-before-completion/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $verification-before-completion for <your task and constraints>.`
- Cursor or Claude Code: `/verification-before-completion <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/superpowers/skills/verification-before-completion`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/superpowers/skills/verification-before-completion`.
- Package source: `~/.codex/.tmp/plugins/plugins/superpowers`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-3abb465aa41e`.
- Skill content SHA-256: `f0e6ef435b091949511ad20e02a1ee2c8c2aaba4904215808f13e2d4317b5c70`.
- Support bundle: `d0dffba087db830a4ff140389db11a814705be0c3ce611f0fea89b9470f60403`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-3abb465aa41e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
