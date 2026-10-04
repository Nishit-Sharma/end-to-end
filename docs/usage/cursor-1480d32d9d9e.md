# check-link-wallet

Reads the connected Link account, the cards and bank accounts saved in its wallet, its saved shipping addresses, and the status of existing spend requests. Use when the user asks which Link account is connected, what payment methods or addresses Link has saved, or whether a Link purchase has been approved yet.

Read the [complete installed instructions](../../bundles/0480e9088a31a3424090bcb394153b154acfdfa08313945e6ade8edda63e37e0/skills/check-link-wallet/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $check-link-wallet for <your task and constraints>.`
- Cursor or Claude Code: `/check-link-wallet <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/link/72991457e7cbd7b5153bec3a28daa6ee954a4ea2/skills/check-link-wallet`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/link/72991457e7cbd7b5153bec3a28daa6ee954a4ea2/skills/check-link-wallet`.
- Package source: `~/.cursor/plugins/cache/cursor-public/link/72991457e7cbd7b5153bec3a28daa6ee954a4ea2`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-1480d32d9d9e`.
- Skill content SHA-256: `aadb752ae39558643b69fe164614a5145829953a44591d111a1b81ffe2942303`.
- Support bundle: `0480e9088a31a3424090bcb394153b154acfdfa08313945e6ade8edda63e37e0`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-1480d32d9d9e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
