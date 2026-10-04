# transitions-polish

Polish and refine existing motion against the transitions.dev motion-token scale — duration, distance, scale, blur, and easing — plus the rules for WHEN each token applies (open/close asymmetry, hover-in vs hover-out, stagger offsets, and intent delays). An add-on to the transitions-dev skill, focused on tuning what already animates rather than adding new transitions. Use when the user asks to "polish my transitions", "refine the motion", "tune the timing / easing", "make the animation feel better / less janky", "tighten the durations", "fix the stagger", "align to the motion tokens", "audit the motion", "review my animations", "scan for ad-hoc transitions", "tokenize my animations", or runs the commands transitions review or transitions polish. Also drives the Refine panel's Small refinement feature. Triggers on "motion polish", "transition polish", "refine motion", "timing feels off", "too slow / too fast", "stagger", "delay", "open close timing", "hover in out".

Read the [complete installed instructions](../../bundles/dfc924263ec61308ed3d144d8c4b8a540bbb0792b9bb0571b450abb3b39e6f9b/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $transitions-polish for <your task and constraints>.`
- Cursor or Claude Code: `/transitions-polish <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/transitions-polish`.
- Resolved source: `~/.agents/skills/transitions-polish`.
- Package source: `~/.agents/skills/transitions-polish`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-6c60e27ec46e`.
- Skill content SHA-256: `dfc924263ec61308ed3d144d8c4b8a540bbb0792b9bb0571b450abb3b39e6f9b`.
- Support bundle: `dfc924263ec61308ed3d144d8c4b8a540bbb0792b9bb0571b450abb3b39e6f9b`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-6c60e27ec46e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


