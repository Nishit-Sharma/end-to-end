# image-to-code

Elite website image-to-code skill for Codex. For visually important web tasks, it must first generate the design image(s) itself, deeply analyze them, then implement the website to match them as closely as possible. In Codex, it must prefer large, readable, section-specific images instead of tiny compressed boards, generate fresh standalone images for sections or detail views instead of cropping old ones, avoid lazy under-generation, avoid cards-inside-cards-inside-cards UI, and keep the hero clean, spacious, readable, and visible on a small laptop.

Read the [complete installed instructions](../../bundles/239d1f4298500f02796c85c4acd73615298361da397b74c0a6722bd56064fc72/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $image-to-code for <your task and constraints>.`
- Cursor or Claude Code: `/image-to-code <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/image-to-code`.
- Resolved source: `~/.agents/skills/image-to-code`.
- Package source: `~/.agents/skills/image-to-code`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-a9497edddb45`.
- Skill content SHA-256: `239d1f4298500f02796c85c4acd73615298361da397b74c0a6722bd56064fc72`.
- Support bundle: `239d1f4298500f02796c85c4acd73615298361da397b74c0a6722bd56064fc72`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-a9497edddb45
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
