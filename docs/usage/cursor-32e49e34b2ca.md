# what-did-i-get-done

Summarize authored commits over a user-specified time period into a concise update

Read the [complete installed instructions](../../bundles/8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5/skills/what-did-i-get-done/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $what-did-i-get-done for <your task and constraints>.`
- Cursor or Claude Code: `/what-did-i-get-done <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/skills/what-did-i-get-done`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/skills/what-did-i-get-done`.
- Package source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-32e49e34b2ca`.
- Skill content SHA-256: `9d70745581c2ba5e59abf3c3e809820a3ff6bb1b4761635b62d727d4d881d963`.
- Support bundle: `8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-32e49e34b2ca
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


