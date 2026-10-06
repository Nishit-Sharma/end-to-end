# correct

Find the mistakes agents keep repeating in this repo and make each one impossible. Try architecture first, then types, then a lint whose error names the fix, then a test, and write docs last. Prove each check fails on a real past mistake. Repeat this each time the operator corrects you. Use for /correct.

Read the [complete installed instructions](../../bundles/ceaeab6dc92b5c6c1a5460ee3b0bb4817cb120215af45d6ca45de7c7be3f36d4/skills/correct/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $correct for <your task and constraints>.`
- Cursor or Claude Code: `/correct <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.cursor/plugins/cache/cursor-public/pstack/e5a8186d7b43be8d6ac4452440fbead5f1a51c70/skills/correct`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/pstack/e5a8186d7b43be8d6ac4452440fbead5f1a51c70/skills/correct`.
- Package source: `~/.cursor/plugins/cache/cursor-public/pstack/e5a8186d7b43be8d6ac4452440fbead5f1a51c70`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-38bd57d9ffb2`.
- Skill content SHA-256: `ed29728ef4c8ee10afebe718f6a6f353944ebd804c368684bae84d0c4fce1bbf`.
- Support bundle: `ceaeab6dc92b5c6c1a5460ee3b0bb4817cb120215af45d6ca45de7c7be3f36d4`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-38bd57d9ffb2
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
