# android-performance

Gather and interpret Android performance evidence on an adb target using Simpleperf CPU profiles, Perfetto or Compose traces, gfxinfo frame data, dumpsys meminfo snapshots, Java heap dumps, and native allocation traces. Use when asked to profile an Android app flow, find CPU-heavy functions, diagnose jank, capture startup or frame timing evidence, compare before/after performance, explain what code is taking time, or gather memory/leak profiling artifacts.

Read the [complete installed instructions](../../bundles/e2ce31383fb6607741004793e2439d98eb55fd2fd75fde64c9fd30361c2cedf5/skills/android-performance/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $android-performance for <your task and constraints>.`
- Cursor or Claude Code: `/android-performance <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/android-performance__codex-cache__openai-curated__test-android-apps__11c74d6b`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/test-android-apps/11c74d6b/skills/android-performance`.
- Package source: `~/.codex/plugins/cache/openai-curated/test-android-apps/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-25c951c256fe`.
- Skill content SHA-256: `2af943f6e48dcbbf081aac591d1a12307f5f3867065e9382fe24c7308fc5df15`.
- Support bundle: `e2ce31383fb6607741004793e2439d98eb55fd2fd75fde64c9fd30361c2cedf5`.
- Notices: `skills/android-emulator-qa/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-25c951c256fe
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


