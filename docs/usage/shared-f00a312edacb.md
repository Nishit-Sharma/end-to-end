# receiving-code-review

Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technical rigor and verification, not performative agreement or blind implementation

Read the [complete installed instructions](../../bundles/f0ca120bf6a72abd71c075af749c793916a13b94af551ab0e6c49c6c0304a516/skills/receiving-code-review/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $receiving-code-review for <your task and constraints>.`
- Cursor or Claude Code: `/receiving-code-review <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/receiving-code-review__cursor-plugin__cache__cursor-public__superpowers__d884ae04edebef577e82ff7c4e143debd0bbec99`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/superpowers/d884ae04edebef577e82ff7c4e143debd0bbec99/skills/receiving-code-review`.
- Package source: `~/.cursor/plugins/cache/cursor-public/superpowers/d884ae04edebef577e82ff7c4e143debd0bbec99`.
- Upstream repository: https://github.com/obra/superpowers.
- Stable archive entry: `shared-f00a312edacb`.
- Skill content SHA-256: `79383fde4e0a74171f738e171386e408c889839f9c7e53ca12096c53e004aeaf`.
- Support bundle: `f0ca120bf6a72abd71c075af749c793916a13b94af551ab0e6c49c6c0304a516`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-f00a312edacb
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


