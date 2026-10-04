# reproduce-and-fix-issues

Reproduce triaged Slack bugs through a configured app-control adapter, verify existing fixes, and open a bounded draft pull request only after before-and-after proof. Use only from the configured Benny repro automation.

Read the [complete installed instructions](../../bundles/f4b6d9f4d500d1836780cdd740e9758d19634d4e143b79f75df173ebb1539634/automations/benny/skills/reproduce-and-fix-issues/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $reproduce-and-fix-issues for <your task and constraints>.`
- Cursor or Claude Code: `/reproduce-and-fix-issues <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.cursor/plugins/cache/cursor-public/pstack/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/automations/benny/skills/reproduce-and-fix-issues`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/pstack/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/automations/benny/skills/reproduce-and-fix-issues`.
- Package source: `~/.cursor/plugins/cache/cursor-public/pstack/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-13d73aa0a886`.
- Skill content SHA-256: `30294fb3302a3d4676ef10ff9cc05d1c572d81ac028452675bc0a4be85623321`.
- Support bundle: `f4b6d9f4d500d1836780cdd740e9758d19634d4e143b79f75df173ebb1539634`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-13d73aa0a886
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


