# transcribe

Transcribe audio files to text with optional diarization and known-speaker hints. Use when a user asks to transcribe speech from audio/video, extract text from recordings, or label speakers in interviews or meetings.

Read the [complete installed instructions](../../bundles/e2c5176fc3e4183dcb88b5f7e0e657604cf528086aa84fffbd0d32ce3ca2dd51/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $transcribe for <your task and constraints>.`
- Cursor or Claude Code: `/transcribe <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/transcribe`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/transcribe`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/transcribe`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-d7e86dc9a96c`.
- Skill content SHA-256: `e2c5176fc3e4183dcb88b5f7e0e657604cf528086aa84fffbd0d32ce3ca2dd51`.
- Support bundle: `e2c5176fc3e4183dcb88b5f7e0e657604cf528086aa84fffbd0d32ce3ca2dd51`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-d7e86dc9a96c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


