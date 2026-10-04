# screenshot

Use when the user explicitly asks for a desktop or system screenshot (full screen, specific app or window, or a pixel region), or when tool-specific capture capabilities are unavailable and an OS-level capture is needed.

Read the [complete installed instructions](../../bundles/7934c167c94ec722b73cef025b51e132da471ed767e2d81887dc1de2409b8d40/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $screenshot for <your task and constraints>.`
- Cursor or Claude Code: `/screenshot <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/screenshot`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/screenshot`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/screenshot`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-1ebb60c819aa`.
- Skill content SHA-256: `7934c167c94ec722b73cef025b51e132da471ed767e2d81887dc1de2409b8d40`.
- Support bundle: `7934c167c94ec722b73cef025b51e132da471ed767e2d81887dc1de2409b8d40`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-1ebb60c819aa
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


