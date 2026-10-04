# speech

Use when the user asks for text-to-speech narration or voiceover, accessibility reads, audio prompts, or batch speech generation via the OpenAI Audio API; run the bundled CLI (`scripts/text_to_speech.py`) with built-in voices and require `OPENAI_API_KEY` for live calls. Custom voice creation is out of scope.

Read the [complete installed instructions](../../bundles/f7b591d335cb37105b338b6cda708af158ebab1c7abfc5c533c22552c1b56043/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $speech for <your task and constraints>.`
- Cursor or Claude Code: `/speech <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/speech`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/speech`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/speech`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-79fea51f061a`.
- Skill content SHA-256: `f7b591d335cb37105b338b6cda708af158ebab1c7abfc5c533c22552c1b56043`.
- Support bundle: `f7b591d335cb37105b338b6cda708af158ebab1c7abfc5c533c22552c1b56043`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-79fea51f061a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


