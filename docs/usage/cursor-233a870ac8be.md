# principle-prove-it-works

Apply after completing a task, before declaring done. Verify against the real artifact (run the feature, read the actual value, inspect the diff), not a proxy, self-report, or 'it compiles.

Read the [complete installed instructions](../../bundles/f4b6d9f4d500d1836780cdd740e9758d19634d4e143b79f75df173ebb1539634/skills/principle-prove-it-works/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $principle-prove-it-works for <your task and constraints>.`
- Cursor or Claude Code: `/principle-prove-it-works <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/pstack/skills/principle-prove-it-works`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/pstack/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/skills/principle-prove-it-works`.
- Package source: `~/.cursor/plugins/cache/cursor-public/pstack/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-233a870ac8be`.
- Skill content SHA-256: `5e0e2aebfbeeed19f13dd74566382180b4f4b852b8972f007fba068d1b095acf`.
- Support bundle: `f4b6d9f4d500d1836780cdd740e9758d19634d4e143b79f75df173ebb1539634`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-233a870ac8be
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


