# systematic-debugging

Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes

Read the [complete installed instructions](../../bundles/f0ca120bf6a72abd71c075af749c793916a13b94af551ab0e6c49c6c0304a516/skills/systematic-debugging/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $systematic-debugging for <your task and constraints>.`
- Cursor or Claude Code: `/systematic-debugging <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/systematic-debugging__cursor-plugin__cache__cursor-public__superpowers__d884ae04edebef577e82ff7c4e143debd0bbec99`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/superpowers/d884ae04edebef577e82ff7c4e143debd0bbec99/skills/systematic-debugging`.
- Package source: `~/.cursor/plugins/cache/cursor-public/superpowers/d884ae04edebef577e82ff7c4e143debd0bbec99`.
- Upstream repository: https://github.com/obra/superpowers.
- Stable archive entry: `shared-d9c1655e479a`.
- Skill content SHA-256: `63fd810a9440c59ff199121ecc78f5c23178fdc260c98ed3e7e2dc0b1fc3b773`.
- Support bundle: `f0ca120bf6a72abd71c075af749c793916a13b94af551ab0e6c49c6c0304a516`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-d9c1655e479a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


