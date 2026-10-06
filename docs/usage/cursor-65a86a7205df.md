# video-interaction-mapper

This skill should be used when the user asks to analyze a UI screen recording and map interaction states into Figma. Trigger for requests such as "put video frames in Figma", "extract states from my recording", "map interactions from video to Figma", "analyze this screen recording", "create a storyboard from my video", "deconstruct this interaction in Figma", "annotate the UI states in my recording", or "pull the key moments from this video into Figma". Also trigger when the user references a video file (.mp4, .mov, .webm, .avi) together with Figma, design review, interaction analysis, prototypes, or UI states. The skill extracts key visual moments from a video, infers interaction triggers, and builds an annotated Figma Design storyboard using native Figma annotations and uploaded screenshot assets.

Read the [complete installed instructions](../../bundles/7ed0ed04249aa4465b5b8af6fabd7919ecc5beda021a804f5c564b6d553acb20/workflow-skills/video-interaction-mapper/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $video-interaction-mapper for <your task and constraints>.`
- Cursor or Claude Code: `/video-interaction-mapper <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/figma/f0493295acf5f7cbdebcbcc483c06de814420cb1/workflow-skills/video-interaction-mapper`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/figma/f0493295acf5f7cbdebcbcc483c06de814420cb1/workflow-skills/video-interaction-mapper`.
- Package source: `~/.cursor/plugins/cache/cursor-public/figma/f0493295acf5f7cbdebcbcc483c06de814420cb1`.
- Upstream repository: https://github.com/figma/mcp-server-guide.
- Stable archive entry: `cursor-65a86a7205df`.
- Skill content SHA-256: `fea69857fcd2b600930597febb9d5e06576b32fa265f3862935a94f6ba624410`.
- Support bundle: `7ed0ed04249aa4465b5b8af6fabd7919ecc5beda021a804f5c564b6d553acb20`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-65a86a7205df
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
