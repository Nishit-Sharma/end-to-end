# skill-installer

Install Codex skills into $CODEX_HOME/skills from a curated list or a GitHub repo path. Use when a user asks to list installable skills, install a curated skill, or install a skill from another repo (including private repos).

Read the [complete installed instructions](../../bundles/740282a75e8218d5078cd33b6257a898a642355123d011ceeb2ff89fbe8793ff/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $skill-installer for <your task and constraints>.`
- Cursor or Claude Code: `/skill-installer <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/skills/.system/skill-installer`.
- Resolved source: `~/.codex/skills/.system/skill-installer`.
- Package source: `~/.codex/skills/.system/skill-installer`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-1314bedf06f8`.
- Skill content SHA-256: `740282a75e8218d5078cd33b6257a898a642355123d011ceeb2ff89fbe8793ff`.
- Support bundle: `740282a75e8218d5078cd33b6257a898a642355123d011ceeb2ff89fbe8793ff`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-1314bedf06f8
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a host-managed built-in. Prefer the built-in from the destination app; this archived copy documents the installed version.
