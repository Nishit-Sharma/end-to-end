# executing-plans

Use when you have a written implementation plan to execute in a separate session with review checkpoints

Read the [complete installed instructions](../../bundles/f0ca120bf6a72abd71c075af749c793916a13b94af551ab0e6c49c6c0304a516/skills/executing-plans/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $executing-plans for <your task and constraints>.`
- Cursor or Claude Code: `/executing-plans <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/executing-plans__cursor-plugin__cache__cursor-public__superpowers__d884ae04edebef577e82ff7c4e143debd0bbec99`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/superpowers/d884ae04edebef577e82ff7c4e143debd0bbec99/skills/executing-plans`.
- Package source: `~/.cursor/plugins/cache/cursor-public/superpowers/d884ae04edebef577e82ff7c4e143debd0bbec99`.
- Upstream repository: https://github.com/obra/superpowers.
- Stable archive entry: `shared-4d1b401ec190`.
- Skill content SHA-256: `fb9c09da99bdca91f12929d3e1e9627e6c0117a93078547f0779099bbd0b3062`.
- Support bundle: `f0ca120bf6a72abd71c075af749c793916a13b94af551ab0e6c49c6c0304a516`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-4d1b401ec190
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


