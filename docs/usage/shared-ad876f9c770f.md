# to-tickets

Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native blocking links on a real tracker).

Read the [complete installed instructions](../../bundles/1fa3a0bc00d2a55ca1ba71ab2854e7a67dd4b35c4558a5bbc8d90e19c3c2926b/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $to-tickets for <your task and constraints>.`
- Cursor or Claude Code: `/to-tickets <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/skills/to-tickets`.
- Resolved source: `~/.agents/skills/to-tickets`.
- Package source: `~/.agents/skills/to-tickets`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-ad876f9c770f`.
- Skill content SHA-256: `1fa3a0bc00d2a55ca1ba71ab2854e7a67dd4b35c4558a5bbc8d90e19c3c2926b`.
- Support bundle: `1fa3a0bc00d2a55ca1ba71ab2854e7a67dd4b35c4558a5bbc8d90e19c3c2926b`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-ad876f9c770f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
