# Improve AIO minimum families

Use this map during catalog classification. Examples were refreshed against installed skills on 2026-09-20; the live catalog and invocation policies remain authoritative. Select every applicable invocable skill, including useful entries absent here. Names may be qualified by their plugin in the session or exposed without that prefix through the shared mirror.

| Family | Current examples |
|---|---|
| Whole-project mapping and improvement | `improve`, `codebase-design`, `domain-modeling`, `health`, `plan-eng-review` |
| Correctness and investigation | `diagnosing-bugs`, `investigate`, `gstack-openclaw-investigate`, `debug-failing-test`, `code-review`, `review`, `thermo-nuclear-review`, `compound-engineering:ce-debug`, `compound-engineering:ce-code-review` |
| Testing and QA | `tdd`, `qa`, `qa-only`, `browse`, `build-web-apps:frontend-testing-debugging`, `compound-engineering:ce-test-browser`, current browser-control, authenticated-session, platform QA, and CI-analysis skills |
| Simplification and maintainability | `thermo-nuclear-code-quality-review`, `improve`, `code-review`, `review`, `health`, `codebase-design`, `compound-engineering:ce-simplify-code`, applicable Ponytail simplification/audit/review/debt/gain skills |
| Architecture and domain | `codebase-design`, `domain-modeling`, `effect`, `plan-eng-review`, stack-specific architecture reviewers |
| Security, privacy, and reliability | `cso`, `thermo-nuclear-review`, `codex-security:security-scan`, `codex-security:deep-security-scan`, `codex-security:security-diff-scan`, and applicable threat-model, validation, attack-path, hardening, and runtime specialists |
| Security policy and patch verification | `codex-security:define-security-policy` and `codex-security:assess-patch-risk` with their required context; `codex-security:verify-fix` only when the user explicitly requests security-fix verification |
| Performance | `benchmark`, `health`, `cloudflare:web-perf`, `compound-engineering:ce-optimize`, relevant rendering, cache, database, native profiling, and observability skills |
| Product strategy and new features | `office-hours`, `gstack-openclaw-office-hours`, `plan-ceo-review`, `gstack-openclaw-ceo-review`, `design-consultation`, `research`, `spec`, `prototype`, `domain-modeling`, `compound-engineering:ce-ideate`, `compound-engineering:ce-brainstorm`, `compound-engineering:ce-strategy`, `compound-engineering:ce-plan`, `compound-engineering:ce-doc-review` |
| Frontend and UX | `frontend-aio`, `build-web-apps:frontend-app-builder`, `redesign-existing-projects`, `landing-page-design`, `better-interface`, all applicable `better-*` domains, `design-review`, `plan-design-review`, `design-shotgun`, `design-html`, taste/design-system, Figma, and interface-copy skills |
| Web framework and components | `build-web-apps:react-best-practices`, `vercel-react-best-practices`, `next-best-practices`, `nextjs`, `next-dev-loop`, `next-cache-components`, `build-web-apps:shadcn`, `ask-sonner`, `mobile-native`, `react-doctor`, `seo-aeo-best-practices`; other detected frameworks' skills |
| Native apps | `animate-expo`, Expo screen/data/module skills; `build-ios-apps:*` and `build-macos-apps:*` UI, refactoring, performance, memory, and debugging specialists; Android QA/performance, Swift, and WinUI skills |
| Data visualization and games | `build-web-data-visualization:data-visualization`, eligible chart/dashboard/diagram specialists, `game-ui-frontend`, `game-playtest`, and detected browser-game engine/asset skills |
| Visual assets and brand | `imagegen`, `imagegen-frontend-web`, `imagegen-frontend-mobile`, `brandkit`, `image-to-code`, and `hatch-pet` when the project needs its specialized artifact |
| Motion | `find-animation-opportunities`, `improve-animations`, `review-animations`, `animate`, `animate-expo`, `motion`, `animation-vocabulary`, `transitions-dev`, `transitions-polish`, `figma-implement-motion` |
| Convex | `convex-explain-app`, `convex-reviewer`, `convex-authz`, `convex-performance-audit`, `convex-test`, `convex-verify`, `convex-launch-readiness`, `convex-docs`, and applicable schema, component, migration, auth, cost, and insights skills |
| Database and API contracts | Applicable `Prisma:*` query, transaction, schema-validation, and migration references; `build-web-apps:supabase-postgres-best-practices`, other detected database skills, and API/auth/payment specialists such as `build-web-apps:stripe-best-practices` |
| PlanetScale | `planetscale-safe-orchestrator`, `planetscale-readonly-inventory`, `planetscale-query-insights-and-tags`, and applicable Postgres/Vitess safety, schema, traffic-control, and automation specialists; preserve their change gates and approval contracts |
| AI applications and integrations | `ai-sdk`, `ai-elements`, `chatgpt-apps`, `cloudflare:agents-sdk`, and integration skills for services actually used by the project |
| Documentation and DX | `devex-review`, `plan-devex-review`, `document-generate`, `document-release`, `writing-for-agents` when agent-facing project documentation is in scope |
| History and engineering workflow | `retro`, `gstack-openclaw-retro`, `autoplan`, `review`, `compound-engineering:ce-work`, and project learning review when that corpus is in scope |
| CI and developer tooling | `devex-review`, `plan-devex-review`, `circleci:circleci-config`, relevant CI failure analysis and repository toolchain skills |
| Migrations and local tooling | `next-cache-components-adoption`, `next-partial-prefetching-adoption`, `next-upgrade`, `upgrading-expo`, `migrate-to-shoehorn`, `install-anti-slop`, `biome-anti-slop`, `setup-pre-commit`, `git-guardrails-claude-code` when their target and authority match |
| Cloud and delivery safety | `cloudflare:workers-best-practices`, platform runtime/configuration skills, `landing-report`; `ship`, `land-and-deploy`, `canary`, and provider deployment skills when their required authority exists |
| Repository-specific contracts | For Citius: commercial files, Convex portal backend, workspace contracts, navigation performance, spreadsheet workflows, and unstaged review skills when relevant. For other repositories, use their local domain skills. |
| Artifacts and other stacks | Sites build/hosting/preview skills for Sites projects; document, spreadsheet, PDF, or presentation skills when those artifacts belong to the project; every other matching review, implementation, or best-practice skill |

## Applicability notes

- Apply the ledger, authority, duplicate, recursion, and worker-accounting rules in [coordinator.md](coordinator.md); this map does not override them.
- Security phase specialists need their required finding or scan context. A scope-wide audit and a diff audit answer different questions; workers must establish the relevant scope before applying them.
- Explicit-only companions such as `pick-ui-library`, some visualization specialists, and Compound Engineering's `ce-polish`, `ce-dogfood`, `ce-retune`, and `ce-test-xcode` retain their current invocation policies.
- Diagnose source/runtime availability separately from project applicability. Missing tools or credentials are evidence gaps, not proof that the project has no relevant surface.
- Source-backed `.agents/skills` mirrors can expose aliases of the same installation. Resolve their identities before duplicate classification; do not count stale cache or fixture folders as usable skills.
