# security-threat-model

Repository-grounded threat modeling that enumerates trust boundaries, assets, attacker capabilities, abuse paths, and mitigations, and writes a concise Markdown threat model. Trigger only when the user explicitly asks to threat model a codebase or path, enumerate threats/abuse paths, or perform AppSec threat modeling. Do not trigger for general architecture summaries, code review, or non-security design work.

Read the [complete installed instructions](../../bundles/e98da94dfeb942dde2ceca36dceae76740b0036012abd6ac06891bda31d0ebea/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $security-threat-model for <your task and constraints>.`
- Cursor or Claude Code: `/security-threat-model <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/security-threat-model`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/security-threat-model`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/security-threat-model`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-fdc73766c3ed`.
- Skill content SHA-256: `e98da94dfeb942dde2ceca36dceae76740b0036012abd6ac06891bda31d0ebea`.
- Support bundle: `e98da94dfeb942dde2ceca36dceae76740b0036012abd6ac06891bda31d0ebea`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-fdc73766c3ed
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


