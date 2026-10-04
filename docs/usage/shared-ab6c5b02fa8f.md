# verification-before-completion

Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any success claims; evidence before assertions always

Read the [complete installed instructions](../../bundles/f0ca120bf6a72abd71c075af749c793916a13b94af551ab0e6c49c6c0304a516/skills/verification-before-completion/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $verification-before-completion for <your task and constraints>.`
- Cursor or Claude Code: `/verification-before-completion <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/verification-before-completion__cursor-plugin__cache__cursor-public__superpowers__d884ae04edebef577e82ff7c4e143debd0bbec99`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/superpowers/d884ae04edebef577e82ff7c4e143debd0bbec99/skills/verification-before-completion`.
- Package source: `~/.cursor/plugins/cache/cursor-public/superpowers/d884ae04edebef577e82ff7c4e143debd0bbec99`.
- Upstream repository: https://github.com/obra/superpowers.
- Stable archive entry: `shared-ab6c5b02fa8f`.
- Skill content SHA-256: `0247bfc21bfb285d9df80f38c4bb6255caf0996a0d1fb12837602777a41f87a3`.
- Support bundle: `f0ca120bf6a72abd71c075af749c793916a13b94af551ab0e6c49c6c0304a516`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-ab6c5b02fa8f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


