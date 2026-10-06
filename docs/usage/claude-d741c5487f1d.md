# hatch-pet

Create, repair, validate, visually QA, and package Codex-compatible v2 animated pets from character art, generated images, company or prospect brand cues, or visual references. Use for any new Codex pet, custom mascot, non-pixel pet style, brand-inspired pet, existing-pet repair, or 8x11 spritesheet workflow requiring all 9 standard animation rows, 16 look directions, deterministic assembly, QA artifacts, and spriteVersionNumber 2 packaging.

Read the [complete installed instructions](../../bundles/162a0a1116369addc056f89fe3880c24dec5704c11e917b7569eaf88902b89d8/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $hatch-pet for <your task and constraints>.`
- Cursor or Claude Code: `/hatch-pet <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/hatch-pet`.
- Resolved source: `~/.codex/skills/hatch-pet`.
- Package source: `~/.codex/skills/hatch-pet`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-d741c5487f1d`.
- Skill content SHA-256: `162a0a1116369addc056f89fe3880c24dec5704c11e917b7569eaf88902b89d8`.
- Support bundle: `162a0a1116369addc056f89fe3880c24dec5704c11e917b7569eaf88902b89d8`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-d741c5487f1d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
