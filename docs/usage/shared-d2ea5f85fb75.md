# heygen-avatar

Create a persistent HeyGen avatar — a reusable face + voice identity for the agent, the user, or any named character — powered by HeyGen Avatar V technology. Prompt-based creation by default (description → HeyGen builds it); photo upload is optional for real-person digital twins. Use when: (1) giving the agent a face + voice so it can present videos ("bring yourself to life", "create your avatar", "give yourself an avatar", "design a presenter", "set up an avatar", "let's make an avatar"), (2) the user wants to appear in videos as themselves ("create my avatar", "I want my face in a video", "digital twin of me", "build me an avatar"), (3) building a named character presenter ("create an avatar called Cleo", "design a character named X"), (4) establishing HeyGen identity before making videos — the correct FIRST step when no avatar exists yet. Chain signal: when the user says both an identity/avatar action AND a video action in the same request ("create an avatar AND make a video", "set up identity THEN create a video", "design a presenter AND immediately record"), run heygen-avatar first, then heygen-video. Returns avatar_id + voice_id — pass directly to heygen-video to create HeyGen videos. NOT for: generating videos (use heygen-video), translating videos, or TTS-only tasks.

Read the [complete installed instructions](../../bundles/57422728288706227a0bc842b1ec4ad8ba69f7e2e9aa78cd587f59e0f7ec5eb1/skills/heygen-avatar/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $heygen-avatar for <your task and constraints>.`
- Cursor or Claude Code: `/heygen-avatar <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/heygen-avatar`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/heygen/skills/heygen-avatar`.
- Package source: `~/.codex/.tmp/plugins/plugins/heygen`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-d2ea5f85fb75`.
- Skill content SHA-256: `22d63d3f05462272e79fc71eddc889ee8ddbebff0f14fb20160cbc7be716500f`.
- Support bundle: `57422728288706227a0bc842b1ec4ad8ba69f7e2e9aa78cd587f59e0f7ec5eb1`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-d2ea5f85fb75
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
