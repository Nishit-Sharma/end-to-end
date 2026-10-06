# Where the installed skills came from

The collection tables below describe the October 4, 2026 snapshot. The October 6 refresh also discovers local marketplace checkouts and the primary Codex runtime marketplace; see the [refresh report](resync-2026-10-06.md). Check the current inventory for changed sources, revisions, and names.

These records identify the sources of the installed local copies. They come from local installation metadata, not a search for similarly named projects. A link describes the recorded source; the bundle digest in the [inventory](../inventory.json) identifies the copy actually archived.

## Shared lockfile sources

The shared skill lockfile records 80 skill names from 14 GitHub repositories. These are the recorded names, including entries that may also appear in another tool or plugin.

| Recorded source | Skill names |
| --- | --- |
| [Jakubantalik/transitions.dev](https://github.com/Jakubantalik/transitions.dev) | `transitions-dev`, `transitions-polish` |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | `brandkit`, `design-taste-frontend`, `full-output-enforcement`, `gpt-taste`, `high-end-visual-design`, `image-to-code`, `imagegen-frontend-mobile`, `imagegen-frontend-web`, `industrial-brutalist-ui`, `minimalist-ui`, `redesign-existing-projects`, `stitch-design-taste` |
| [avdlee/swiftui-agent-skill](https://github.com/avdlee/swiftui-agent-skill) | `swiftui-expert-skill` |
| [dmmulroy/anti-slop](https://github.com/dmmulroy/anti-slop) | `install-anti-slop` |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | `animate`, `animate-expo`, `animation-vocabulary`, `apple-design`, `ask-sonner`, `emil-design-eng`, `find-animation-opportunities`, `improve-animations`, `mobile-native`, `pick-ui-library`, `prototype`, `review-animations`, `write-swift` |
| [jakubkrehel/make-interfaces-feel-better](https://github.com/jakubkrehel/make-interfaces-feel-better) | `make-interfaces-feel-better` |
| [jakubkrehel/oklch-skill](https://github.com/jakubkrehel/oklch-skill) | `oklch-skill` |
| [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `better-accessibility`, `better-colors`, `better-interface`, `better-layout`, `better-typography`, `better-ui`, `better-writing`, `interface-review` |
| [kitlangton/skills](https://github.com/kitlangton/skills) | `effect` |
| [mattpocock/skills](https://github.com/mattpocock/skills) | `ask-matt`, `claude-handoff`, `code-review`, `codebase-design`, `diagnosing-bugs`, `domain-modeling`, `git-guardrails-claude-code`, `grill-me`, `grill-with-docs`, `grilling`, `handoff`, `implement`, `implement-spec`, `improve-codebase-architecture`, `loop-me`, `migrate-to-shoehorn`, `pr`, `research`, `retro`, `scaffold-exercises`, `setup-matt-pocock-skills`, `setup-pre-commit`, `setup-ts-deep-modules`, `tdd`, `teach`, `to-questionnaire`, `to-spec`, `to-tickets`, `triage`, `wait-what`, `wayfinder`, `wizard`, `writing-beats`, `writing-for-agents`, `writing-fragments`, `writing-shape` |
| [norbertbodziony/biome-anti-slop](https://github.com/norbertbodziony/biome-anti-slop) | `biome-anti-slop` |
| [shadcn/improve](https://github.com/shadcn/improve) | `improve` |
| [twostraws/swiftui-agent-skill](https://github.com/twostraws/swiftui-agent-skill) | `swiftui-pro` |
| [vercel/next.js](https://github.com/vercel/next.js) | `next-partial-prefetching-adoption` |

## Git and plugin metadata sources

The following groups use upstream URLs recorded for the installed packages. Pstack uses its installed plugin manifest's repository and homepage fields. Names may repeat across revisions or tools; the table groups names without erasing those versions from the archive.

| Recorded source | Skill names |
| --- | --- |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `ponytail`, `ponytail-audit`, `ponytail-debt`, `ponytail-gain`, `ponytail-help`, `ponytail-review` |
| [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin) | `ce-babysit-pr`, `ce-bakeoff`, `ce-brainstorm`, `ce-code-review`, `ce-commit`, `ce-commit-push-pr`, `ce-compound`, `ce-compound-refresh`, `ce-debug`, `ce-doc-review`, `ce-dogfood`, `ce-explain`, `ce-handoff`, `ce-ideate`, `ce-noslop`, `ce-optimize`, `ce-plan`, `ce-polish`, `ce-pov`, `ce-product-pulse`, `ce-promote`, `ce-proof`, `ce-prototype`, `ce-resolve-pr-feedback`, `ce-retune`, `ce-riffrec-feedback-analysis`, `ce-setup`, `ce-simplify-code`, `ce-skill-work`, `ce-strategy`, `ce-sweep`, `ce-test-browser`, `ce-test-xcode`, `ce-work`, `ce-worktree`, `lfg`, `wtf` |
| [cloudflare/skills](https://github.com/cloudflare/skills) | `agents-sdk`, `basin`, `cloudflare`, `cloudflare-email-service`, `cloudflare-one`, `cloudflare-one-migrations`, `durable-objects`, `k2`, `nextjs-on-cloudflare`, `sandbox-migrate-to-next`, `sandbox-next`, `sandbox-stable`, `turnstile-spin`, `web-perf`, `workers-best-practices`, `wrangler` |
| [context-dot-dev/cursor-plugin](https://github.com/context-dot-dev/cursor-plugin) | `connect-context-dev`, `context-batches`, `context-brand`, `context-crawl`, `context-dev`, `context-extract`, `context-monitor`, `context-parse`, `context-scrape`, `context-search`, `logolink` |
| [cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack) | `Make Bot UI`, `Poteto Mode`, `architect`, `arena`, `automate-me`, `benchmark-checklist`, `blast-radius`, `bro`, `correct`, `create-verification-skill`, `figure-it-out`, `how`, `interrogate`, `maintain-verification-skill`, `no-comments`, `principle-attack-the-premise`, `principle-boundary-discipline`, `principle-build-the-lever`, `principle-encode-lessons-in-structure`, `principle-exhaust-the-design-space`, `principle-experience-first`, `principle-explain-the-number`, `principle-fix-root-causes`, `principle-foundational-thinking`, `principle-guard-the-context-window`, `principle-laziness-protocol`, `principle-make-operations-idempotent`, `principle-migrate-callers-then-delete-legacy-apis`, `principle-minimize-reader-load`, `principle-model-the-domain`, `principle-never-block-on-the-human`, `principle-outcome-oriented-execution`, `principle-prove-it-works`, `principle-redesign-from-first-principles`, `principle-separate-before-serializing-shared-state`, `principle-sequence-verifiable-units`, `principle-subtract-before-you-add`, `principle-test-behavior-not-implementation`, `principle-type-system-discipline`, `recall`, `reflect`, `reproduce-and-fix-issues`, `setup-benny`, `setup-pstack`, `show-me-your-work`, `swarm`, `tdd`, `teach`, `technical-writing`, `triage-issue-reports`, `typescript-best-practices`, `unslop`, `why` |
| [figma/mcp-server-guide](https://github.com/figma/mcp-server-guide) | `figma-code-connect`, `figma-create-new-file`, `figma-design-to-code`, `figma-generate-design`, `figma-generate-diagram`, `figma-generate-library`, `figma-generative-plugins`, `figma-implement-motion`, `figma-shaders`, `figma-swiftui`, `figma-use`, `figma-use-figjam`, `figma-use-motion`, `figma-use-slides`, `generate-project-plan`, `video-interaction-mapper` |
| [fullstorydev/subtext](https://github.com/fullstorydev/subtext) | `sightmap-authoring`, `sightmap-browser`, `subtext-privacy`, `subtext-review`, `subtext-session`, `subtext-setup-plugin`, `subtext-shared`, `subtext-sightmap`, `subtext-telemetry`, `subtext-using-subtext` |
| [garrytan/gstack](https://github.com/garrytan/gstack) | `autoplan`, `benchmark`, `benchmark-models`, `browse`, `canary`, `careful`, `claude`, `codex`, `context-restore`, `context-save`, `cso`, `design-consultation`, `design-html`, `design-review`, `design-shotgun`, `devex-review`, `diagram`, `document-generate`, `document-release`, `freeze`, `gstack`, `gstack-openclaw-ceo-review`, `gstack-openclaw-investigate`, `gstack-openclaw-office-hours`, `gstack-openclaw-retro`, `gstack-upgrade`, `guard`, `hackernews-frontpage`, `health`, `investigate`, `ios-clean`, `ios-design-review`, `ios-fix`, `ios-qa`, `ios-sync`, `land-and-deploy`, `landing-report`, `learn`, `make-pdf`, `office-hours`, `open-gstack-browser`, `pair-agent`, `plan-ceo-review`, `plan-design-review`, `plan-devex-review`, `plan-eng-review`, `plan-tune`, `qa`, `qa-only`, `retro`, `review`, `scrape`, `setup-browser-cookies`, `setup-deploy`, `setup-gbrain`, `ship`, `skillify`, `spec`, `sync-gbrain`, `unfreeze` |
| [get-convex/convex-agent-plugins](https://github.com/get-convex/convex-agent-plugins) | `auth-setup`, `components-guide`, `convex-helpers-guide`, `convex-quickstart`, `function-creator`, `migration-helper`, `schema-builder` |
| [makenotion/cursor-notion-plugin](https://github.com/makenotion/cursor-notion-plugin) | `create-database-row`, `create-page`, `create-task`, `database-query`, `find`, `knowledge-capture`, `meeting-intelligence`, `research-documentation`, `search`, `spec-to-implementation`, `tasks-build`, `tasks-explain-diff`, `tasks-plan`, `tasks-setup` |
| [obra/superpowers](https://github.com/obra/superpowers) | `brainstorming`, `dispatching-parallel-agents`, `executing-plans`, `finishing-a-development-branch`, `receiving-code-review`, `requesting-code-review`, `subagent-driven-development`, `systematic-debugging`, `test-driven-development`, `using-git-worktrees`, `using-superpowers`, `verification-before-completion`, `writing-plans`, `writing-skills` |
| [prisma/cursor-plugin](https://github.com/prisma/cursor-plugin) | `prisma-composer`, `prisma-orm` |
| [resend/resend-skills](https://github.com/resend/resend-skills) | `agent-email-inbox`, `email-best-practices`, `react-email`, `resend`, `resend-cli` |
| [sanity-io/agent-toolkit](https://github.com/sanity-io/agent-toolkit) | `content-experimentation-best-practices`, `content-modeling-best-practices`, `sanity-best-practices`, `seo-aeo-best-practices` |
| [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | `shadcn` |
| [vercel/vercel-plugin](https://github.com/vercel/vercel-plugin) | `access-protected-vercel-deployment`, `ai-gateway`, `ai-sdk`, `auth`, `benchmark-agents`, `benchmark-e2e`, `benchmark-sandbox`, `benchmark-testing`, `bootstrap`, `build-agents`, `cdn-caching`, `chat-sdk`, `deployments-cicd`, `env-vars`, `eve`, `knowledge-update`, `marketplace`, `microfrontends`, `next-best-practices`, `next-cache-components`, `next-forge`, `next-upgrade`, `nextjs`, `plugin-audit`, `react-best-practices`, `release`, `routing-middleware`, `runtime-cache`, `shadcn`, `turbopack`, `vercel-agent`, `vercel-cli`, `vercel-connect`, `vercel-firewall`, `vercel-functions`, `vercel-plugin-eval`, `vercel-react-best-practices`, `vercel-sandbox`, `vercel-services`, `vercel-storage`, `verification`, `workflow` |

## Marketplace checkout provenance

The exporter now retains Git upstreams recorded at the containing marketplace checkout, even when a plugin package sits below that Git root. Relative package sources must be registered by a local marketplace manifest. Ancestor license notices stay with each exported package. Vercel checkout skills are traced to [vercel/vercel-plugin](https://github.com/vercel/vercel-plugin). Cursor also has locally registered packages from [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official); the available Code Review and Code Simplifier packages contain no `SKILL.md`, so they do not create skill entries. Remote-only manifest entries are not downloaded by the exporter or counted as installed skills.

The primary Codex runtime marketplace is recorded by its actual local package paths. No public upstream URL is inferred when Git metadata is absent. Marketplace checkout entries describe available copies, not enablement.

## Local customization and uncertain origins

The Codex sessions contain requests to create Burn and Improve AIO in July, customize Frontend AIO, and turn existing study-guide and cheatsheet templates into reusable skills in September. This establishes commissioning or customization, not authorship of every bundled instruction or reference. Those workflows combine methods from other skills.

Some packages came from the installed OpenAI Codex marketplaces or the tools' own system skills. Their package locations and versions are recorded in the inventory. A marketplace namespace by itself does not establish a public source repository or redistribution license.

Motion and the standalone local Unslop copy have no confirmed installation origin in the metadata used for this export. Pstack includes an Unslop skill, but its archived skill digest differs from the standalone copy. The shared lockfile records Next Partial Prefetching Adoption under Next.js; that does not automatically establish the source of every differently named cache adoption skill. Other unmatched copies remain traceable to their installed local source without an invented upstream link.

## Check a particular copy

Use the [catalog](catalog.md) or run `python3 tools/skills.py list --name SKILL_NAME` from the repository root. The linked usage page shows the installed source, containing package, recorded upstream when available, notices, dependencies, and archived skill instructions. The inventory also records resolved symlink targets and content digests.

A plugin may have supplied several skills and bundled support files. A later local edit can make its installed content differ from upstream. Reuse the verified archive when you need this snapshot; use the normal app or upstream installation flow when you deliberately want an update. The manual exporter refreshes from installed local copies. It does not download the latest version from these links.

Keep the notices with their packages. No single license applies to the collection. An absent notice is not permission to redistribute. See [RIGHTS.md](../RIGHTS.md).
