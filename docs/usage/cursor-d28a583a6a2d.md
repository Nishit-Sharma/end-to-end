# interrogate

Use for \"interrogate\", \"adversarial review\", \"multi-model review\", \"challenge this\", \"stress test this code\", \"find blind spots\", or \"tear this apart\". Multiple LLM reviewers challenge changes from independent angles.

Read the [complete installed instructions](../../bundles/f4b6d9f4d500d1836780cdd740e9758d19634d4e143b79f75df173ebb1539634/skills/interrogate/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $interrogate for <your task and constraints>.`
- Cursor or Claude Code: `/interrogate <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.cursor/plugins/cache/cursor-public/pstack/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/skills/interrogate`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/pstack/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/skills/interrogate`.
- Package source: `~/.cursor/plugins/cache/cursor-public/pstack/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-d28a583a6a2d`.
- Skill content SHA-256: `dfb4275c8f7db97d098b72bbdc1b2e004245508e429e58c8db3c51e90e1ba578`.
- Support bundle: `f4b6d9f4d500d1836780cdd740e9758d19634d4e143b79f75df173ebb1539634`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-d28a583a6a2d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


