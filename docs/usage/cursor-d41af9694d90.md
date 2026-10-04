# principle-minimize-reader-load

Apply when reviewing or shaping code that's hard to trace. Count layers between question and answer, and hidden state in the reader's head; collapse one-caller wrappers and shrink mutable scope.

Read the [complete installed instructions](../../bundles/f4b6d9f4d500d1836780cdd740e9758d19634d4e143b79f75df173ebb1539634/skills/principle-minimize-reader-load/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $principle-minimize-reader-load for <your task and constraints>.`
- Cursor or Claude Code: `/principle-minimize-reader-load <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/pstack/skills/principle-minimize-reader-load`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/pstack/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/skills/principle-minimize-reader-load`.
- Package source: `~/.cursor/plugins/cache/cursor-public/pstack/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-d41af9694d90`.
- Skill content SHA-256: `ab64210ccdad6c3604c7911358eeada89b2280d581d67aee13b43b2720d50cef`.
- Support bundle: `f4b6d9f4d500d1836780cdd740e9758d19634d4e143b79f75df173ebb1539634`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-d41af9694d90
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


