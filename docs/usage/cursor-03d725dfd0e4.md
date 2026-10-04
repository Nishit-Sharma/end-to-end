# setup-benny

Configure Benny and prepare its triage and repro automations. Use when installing Benny or changing its Slack, tracker, repository, routing, control, model, or budget settings.

Read the [complete installed instructions](../../bundles/f4b6d9f4d500d1836780cdd740e9758d19634d4e143b79f75df173ebb1539634/automations/benny/skills/setup-benny/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $setup-benny for <your task and constraints>.`
- Cursor or Claude Code: `/setup-benny <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.cursor/plugins/cache/cursor-public/pstack/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/automations/benny/skills/setup-benny`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/pstack/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/automations/benny/skills/setup-benny`.
- Package source: `~/.cursor/plugins/cache/cursor-public/pstack/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-03d725dfd0e4`.
- Skill content SHA-256: `b17db9818cb15fa5f661cb6d23170c61da5eb7b05cf84bb9713fba52c4682b24`.
- Support bundle: `f4b6d9f4d500d1836780cdd740e9758d19634d4e143b79f75df173ebb1539634`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-03d725dfd0e4
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


