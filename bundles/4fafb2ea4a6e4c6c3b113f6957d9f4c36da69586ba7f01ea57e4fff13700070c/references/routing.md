# Frontend skill routing

Consult sections relevant to the task. These examples were checked against installed skills on 2026-09-20; the current catalog, readable skill files, and invocation policies take precedence. Resolve names with the namespace exposed by the session; mirrored installations may expose an unqualified name. A broken link or cached installation alone does not establish availability.

Use every skill whose contribution would help, including overlapping perspectives. The tables are neither a required bundle nor a limit on selection. Combine their guidance into a coherent result anchored in the user's brief.

## Task routes

| Signal | Useful skills |
|---|---|
| New web interface, substantial feature, or requested redesign | `build-web-apps:frontend-app-builder`, `design-html` for standalone HTML, and relevant design/engineering skills |
| Build or optimize a conversion-focused landing page or marketing surface | `landing-page-design` |
| Redesign an existing interface while preserving product behavior | `redesign-existing-projects` |
| Generate several distinct interface directions | `design-shotgun` |
| Turn a screenshot or supplied image into working UI | `image-to-code` |
| Explore working component variants | `prototype` |
| Implement supplied Figma designs or motion | `figma-design-to-code`, `figma-implement-design`, `figma-implement-motion` |
| Author reusable Figma plugins or procedural shader fills/effects | `figma-generative-plugins`, `figma-shaders` for the matching requested artifact and connected tools |
| Charts, dashboards, maps, timelines, or interactive diagrams | `build-web-data-visualization:data-visualization` |
| Browser-game HUDs, menus, and overlays | `game-ui-frontend`, `game-playtest` |
| Build an animation from scratch | `animate` |
| Audit the whole interface across accessibility, layout, writing, typography, color, and polish | `better-interface` |
| Audit visual design or review frontend code without implementation | `design-review` or `code-review` |
| Diagnose a frontend failure | `diagnosing-bugs`, `investigate`, `build-web-apps:frontend-testing-debugging`, `compound-engineering:ce-debug` |
| Improve an existing interface without a wholesale redesign | `make-interfaces-feel-better` or `better-ui` |
| Build or refactor native UI | Use the native-platform routes below |
| Create, repair, or package a Codex animated pet | `hatch-pet` |

Use the app builder for new visual direction or requested redesign. Existing-product fixes can proceed directly with the relevant specialists; a supplied design remains the fidelity anchor. Artifact tools such as conversational visualization or Sites apply when they match the requested deliverable and are available.

## Visual direction and product design

Combine taste and design skills when their perspectives help; there is no one-style-skill quota. Reconcile their recommendations with the chosen design direction and supplied anchors.

| Need | Specialist |
|---|---|
| Broad high-quality visual and interaction judgment | `gpt-taste` |
| Refined, art-directed composition | `high-end-visual-design` |
| Strong anti-generic frontend constraints | `design-taste-frontend` |
| Semantic design-system reasoning | `stitch-design-taste` |
| Practical interface polish and hierarchy | `make-interfaces-feel-better` or `better-ui` |
| Minimal editorial direction | `minimalist-ui` |
| Industrial brutalist direction | `industrial-brutalist-ui` |
| Apple-native design character | `apple-design` |
| Emil-style design engineering | `emil-design-eng` |
| Product-aware design discovery | `design-consultation` or `office-hours` |
| Evidence-backed external design or platform research | `research` |
| Conversion strategy, page structure, and CTA hierarchy | `landing-page-design` |
| Grounded product ideas and scope exploration | `compound-engineering:ce-ideate`, `compound-engineering:ce-brainstorm` |

A named visual style constrains the result; other useful skills can contribute without replacing that direction.

## Interface-system specialists

| Need | Specialist |
|---|---|
| Accessibility and inclusive interaction | `better-accessibility` |
| Layout, grouping, density, and responsive structure | `better-layout` |
| Typography hierarchy, measure, rhythm, and font use | `better-typography` |
| Color systems, contrast, palettes, and OKLCH | `better-colors` or `oklch-skill` |
| UX writing, labels, empty states, and interface copy | `better-writing` |
| Brand identity and reusable brand system | `brandkit` |
| One consolidated review across every `better-*` interface domain | `better-interface` |
| Phone browser behavior, touch, viewport, safe-area, and input polish | `mobile-native` |
| Sonner toast behavior and presentation | `ask-sonner` |
| Existing shadcn components and design-system integration | `build-web-apps:shadcn` |
| Figma component mappings and project design rules | `figma-code-connect-components`, `figma-create-design-system-rules` when that workflow is requested |

`pick-ui-library` is a user-invoked companion for choosing a dependency for components, charts, drag and drop, virtualization, state, styling, or motion. Use it only when the user explicitly invokes it; Frontend AIO must not auto-select it.

## Motion and interaction

| Need | Specialist |
|---|---|
| Build an animation and decide whether it should move at all | `animate` |
| React Native/Expo gestures, transitions, and haptics | `animate-expo` |
| React-rendered video and motion compositions | `remotion-best-practices` |
| CSS transitions or refinement against motion tokens | `transitions-dev`, `transitions-polish` |
| Implement Motion-library springs, layout animation, exits, or gestures | `motion` |
| Find worthwhile motion opportunities | `find-animation-opportunities` |
| Improve an existing animation system | `improve-animations` |
| Review animation quality and reduced motion | `review-animations` |
| Identify the right animation concept or terminology | `animation-vocabulary` |
| Improve micro-interactions and interface feel | `make-interfaces-feel-better` |

## Framework and engineering

| Need | Specialist |
|---|---|
| TypeScript architecture and explicit error handling | `effect` when its adoption threshold is met |
| React and Next.js rendering, data flow, and performance | `build-web-apps:react-best-practices`, `vercel-react-best-practices`, `next-best-practices`, `nextjs` |
| Next.js runtime inspection and existing cache behavior | `next-dev-loop`, `next-cache-components` |
| Adopt Next.js Cache Components | `next-cache-components-adoption` |
| Adopt Next.js Partial Prefetching | `next-partial-prefetching-adoption` |
| Requested Next.js upgrade | `next-upgrade` |
| Install or migrate anti-slop linting | `install-anti-slop` for Oxlint, `biome-anti-slop` for Biome |
| Test-drive a frontend behavior | `tdd` |
| React health checks using repository-pinned tooling | `react-doctor` |
| Simplify or review frontend structure | `compound-engineering:ce-simplify-code`, `codebase-design`, `thermo-nuclear-code-quality-review`, available Ponytail review/audit skills |
| AI chat components or streamed responses | `ai-elements`, `ai-sdk` |
| ChatGPT widget applications | `chatgpt-apps` |
| React email templates | `react-email` |
| Search metadata and structured content | `seo-aeo-best-practices` |
| ASP.NET, WinUI, or Wix interface work | `aspnet-core`, `winui-app`, `wix-design-system`, `wix-app` for the matching platform |
| UI work reaching backend contracts | Applicable `convex-*`, `Prisma:*`, `build-web-apps:supabase-postgres-best-practices`, or `build-web-apps:stripe-best-practices` skills |
| Current framework/library documentation | `context7-plugin:context7-mcp` when the connected tool is available |

Use repository-native framework patterns by default. Adoption skills are migrations, not generic quality reviewers; select them only when the requested change is specifically about that capability.

When executing an already authorized plan through `compound-engineering:ce-work`, use its `mode:return-to-caller` integration to keep implementation and verification under the calling task's authority.

## Native platforms

| Need | Useful skills |
|---|---|
| Expo Router screens and components | `building-native-ui`, `expo-ui-swift-ui`, `expo-ui-jetpack-compose` |
| Expo data flow, web/native sharing, or native modules | `native-data-fetching`, `use-dom`, `expo-module` |
| Expo local run workflow or requested SDK/styling changes | `expo-dev-client`, `codex-expo-run-actions`, `upgrading-expo`, `expo-tailwind-setup` |
| iOS SwiftUI composition, state, and view structure | `build-ios-apps:swiftui-ui-patterns`, `build-ios-apps:swiftui-view-refactor`, `write-swift` |
| iOS Liquid Glass | `build-ios-apps:swiftui-liquid-glass` |
| iOS runtime performance, tracing, or memory leaks | `build-ios-apps:swiftui-performance-audit`, `build-ios-apps:ios-ettrace-performance`, `build-ios-apps:ios-memgraph-leaks` |
| iOS debugging or live simulator preview | `build-ios-apps:ios-debugger-agent`, `build-ios-apps:ios-simulator-browser` |
| macOS windows, scenes, and AppKit integration | `build-macos-apps:swiftui-patterns`, `build-macos-apps:window-management`, `build-macos-apps:appkit-interop`, `build-macos-apps:view-refactor` |
| macOS Liquid Glass, builds, and tests | `build-macos-apps:liquid-glass`, `build-macos-apps:build-run-debug`, `build-macos-apps:swiftpm-macos`, `build-macos-apps:test-triage` |
| Android device/emulator checks and profiling | `android-emulator-qa`, `android-performance` |

Choose the platform-specific behavior alongside design guidance such as `apple-design`. Signing, store distribution, and deployment follow the user's requested delivery scope.

## Repository-specific routes

For the Citius project, add the matching installed skill: `citius-portal-workspace-contracts` for shared view/action regressions, `citius-portal-navigation-performance` for slow navigation, `citius-commercial-files` for working files and downloads, `citius-portal-spreadsheet-workflows` for workbook flows, and `citius-convex-portal-backend` when the UI change reaches Convex. Other projects use their own local contracts and skills.

## Image-assisted frontend work

| Need | Specialist |
|---|---|
| Generate or edit a general-purpose raster asset | `imagegen` |
| Generate imagery specifically for web UI | `imagegen-frontend-web` |
| Generate imagery specifically for mobile UI | `imagegen-frontend-mobile` |
| Convert supplied visual references to code | `image-to-code` |

When generated images help the task, combine the selected design skills with `imagegen-frontend-web` or `imagegen-frontend-mobile` for interface direction, then use `imagegen` to generate or edit the image. A bounded asset edit can use `imagegen` directly.

## Artifact delivery and deployment

| Need | Specialist |
|---|---|
| Build a website as a Sites artifact | `sites:sites-building` |
| Publish a Sites artifact | `sites:sites-hosting`, always after `sites:sites-building` |
| Recover a failed managed Sites preview | `sites:sites-preview-troubleshooting`, only for its managed-linux execution profile |
| Configure or perform an explicitly requested deployment | `setup-deploy` or `land-and-deploy` according to readiness |
| Provider-specific delivery | `vercel-deploy`, `cloudflare-deploy`, or `expo-deployment` for the chosen target |
| Monitor an already deployed frontend for regressions | `canary` |

Use the authority already granted for publishing, deployment, or monitoring. Local frontend work by itself does not grant those actions.

## Verification and review

| Need | Specialist |
|---|---|
| Interactive web QA with fixes authorized | `qa` |
| Read-only web QA report | `qa-only` |
| Browser inspection or debugging | `browse`, `agent-browser`, `playwright`, `playwright-interactive`, or a currently available browser-control skill, matching the user's browser and session |
| Targeted rendered frontend checks | `build-web-apps:frontend-testing-debugging`, `compound-engineering:ce-test-browser`, `agent-browser-verify` |
| Import an existing signed-in browser session for authenticated QA | `setup-browser-cookies` |
| Inspect a protected Vercel preview | `access-protected-vercel-deployment` |
| Inspect a native desktop app | The current computer-use skill and runtime, if available |
| Visual design audit after implementation | `design-review` |
| Consolidated cross-discipline interface audit | `better-interface` |
| Animation QA | `review-animations` |
| iOS visual audit | `ios-design-review` |
| iOS device QA or bug fixing | `ios-qa` or `ios-fix` according to authority |
| Performance regression evidence and web profiling | `benchmark`, `cloudflare:web-perf`, `compound-engineering:ce-optimize` |
| Post-deploy canary evidence | `canary` |

Explicit-only companions such as `pick-ui-library`, `compound-engineering:ce-polish`, `compound-engineering:ce-dogfood`, and some visualization specialists retain their invocation restrictions. Verify each current policy before selection. Reuse relevant verification evidence across skills when it covers the same state and revision; additional methods should answer an unresolved question or check a changed surface.
