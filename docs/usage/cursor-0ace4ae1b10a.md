# using-superpowers

Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions

Read the [complete installed instructions](../../bundles/f0ca120bf6a72abd71c075af749c793916a13b94af551ab0e6c49c6c0304a516/skills/using-superpowers/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $using-superpowers for <your task and constraints>.`
- Cursor or Claude Code: `/using-superpowers <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/superpowers/d884ae04edebef577e82ff7c4e143debd0bbec99/skills/using-superpowers`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/superpowers/d884ae04edebef577e82ff7c4e143debd0bbec99/skills/using-superpowers`.
- Package source: `~/.cursor/plugins/cache/cursor-public/superpowers/d884ae04edebef577e82ff7c4e143debd0bbec99`.
- Upstream repository: https://github.com/obra/superpowers.
- Stable archive entry: `cursor-0ace4ae1b10a`.
- Skill content SHA-256: `be1af5f471e787b92284b5f397443b1843b74b6246fc84eb20c5cd649c127975`.
- Support bundle: `f0ca120bf6a72abd71c075af749c793916a13b94af551ab0e6c49c6c0304a516`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-0ace4ae1b10a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
