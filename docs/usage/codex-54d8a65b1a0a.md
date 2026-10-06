# heygen-video

Generate HeyGen presenter videos via the v3 Video Agent pipeline — handles Frame Check (aspect ratio correction), prompt engineering, avatar resolution, and voice selection. Required for any HeyGen video generation. Replaces deprecated endpoints with v3. Use when: (1) generating any HeyGen video (via API or otherwise), (2) sending a personalized video message (outreach, update, announcement, pitch, knowledge), (3) creating a HeyGen presenter-led explainer, tutorial, or product demo with a human face, (4) "make a video of me saying...", "send a video to my leads", "record an update for my team", "create a video pitch", "make a loom-style message", "I want to appear in this video", "generate a HeyGen video", "make a talking head video". Accepts avatar_id from heygen-avatar for identity-first HeyGen videos, or uses a stock presenter. Returns video share URL + HeyGen session URL for iteration. Chain signal: when the user wants to create/design an avatar AND make a video in the same request, run heygen-avatar first, then return here. Conjunctions to watch: "and then", "and immediately", "first...then", "X and make a video", "design [presenter] and record" = always CHAIN. If the user provides a photo AND wants a video, route to heygen-avatar first. NOT for: avatar creation or identity setup (use heygen-avatar first), cinematic footage or b-roll without a presenter, translating videos, TTS-only, or streaming avatars.

Read the [complete installed instructions](../../bundles/57422728288706227a0bc842b1ec4ad8ba69f7e2e9aa78cd587f59e0f7ec5eb1/skills/heygen-video/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $heygen-video for <your task and constraints>.`
- Cursor or Claude Code: `/heygen-video <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/heygen/skills/heygen-video`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/heygen/skills/heygen-video`.
- Package source: `~/.codex/.tmp/plugins/plugins/heygen`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-54d8a65b1a0a`.
- Skill content SHA-256: `bc8224dfbdedfcb5f1567857e7230e097b0b55b70c5fa7efd2c26e161defa918`.
- Support bundle: `57422728288706227a0bc842b1ec4ad8ba69f7e2e9aa78cd587f59e0f7ec5eb1`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-54d8a65b1a0a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
