---
name: end-to-end
description: "Turns a rough or rambling request into a five-part brief, picks the matching procedure, and carries it to a checked finish: an answer, draft, study material, analysis, design, security review, or working change or PR. Keeps plan-only, read-only, prototype and draft requests at that scope."
---

# End to end

Turn the request into a five-part brief, load the matching reference procedure, and own the outcome through checks or a named blocker.

**Invariants for every route:**
- **Scope and authority:** on repository work (a project that already has a remote the user set up; a folder you created for them is not one), once any pending intake is answered, commit each verified step on a work branch (never the default branch), push it, open the PR ready for review (a draft when the repo uses drafts), and create, update or close tracker issues, unless the user says otherwise for the task or it is plan-only or read-only. Everything past that (merge, deploy, a message or chat post, publish, buy, install, read credentials, change config) waits for the user's OK, asked with a recommended default. The full list, standing grants and carry-over rules are in [permissions](references/compatibility.md#permissions). Workers carry only the authority their brief quotes.
- **Evidence only:** report only execution, sources, tests, reviews and outcomes that actually happened. Loading a guide is not running it, and running a check is not acceptance.
- **Name the target of every external write:** before writing to an outside service (shop, account, workspace, database, channel, deployment), state the exact account, shop or environment in your plan and in every worker brief, preferring a test target. A worker that finds itself in a different target stops and reports. Ask when no target is known.

## 1. Resolve the five-part brief

Inspect the request, supplied material, prior feedback, repo or project instructions, and the actual working state. Fill these fields from evidence before asking questions:

1. **Goal:** the result and who it is for.
2. **Done:** the deliverable and scope, stated as a pass/fail check (for example, retrying sends one notification and normal delivery still works).
3. **Proof:** the observation that supports that finish at this task's scale.
4. **What you already know:** source material, examples, symptoms, attempts, existing work, and preferences, with facts kept apart from assumptions. Before building, check the resources the user named or connected (drives, docs, bookmarks, brand assets, earlier projects); they count as supplied.
5. **Constraints:** effort, environment, quality, privacy, preserved behavior, exclusions, and action authority.

The brief is done when each field holds evidence or one named question, and Done reads as a pass/fail check.

**Visual and taste-led work:** for an existing product, site, brand or merch line, or after a visual rejection, record the user's kept work and their numbered picks from a same-kind board before a full build, batch generation or worker dispatch. References the user supplied are that board. A greenfield concept goes to a draft built from three to five real references gathered first, never from generic defaults. A host's or publishing tool's design guide sets technical rules only; its preset palettes, fonts and layout cards are never a direction or a board option. A request to polish an accepted direction, or a plain "make it look better" about work from this conversation, improves it directly with no new board or assessment and shows before and after. Before visible work is published or shown, a reviewer who did not build it checks full-size renders against the brief and the references; the agent that built it never passes it on its own look. Either way the user's pick is the acceptance test, and shown work is reported as awaiting their review ([visual acceptance gate](references/frontend.md#visual-acceptance-gate)).

Two-way reversible choices swing freely; ask only on consequential, hard-to-reverse or authority-gated choices, with a workable default and its tradeoff. For ambiguity, pushback recovery or reframing, read [clarification](references/clarification.md). For host and tool limits read [capability adaptation](references/compatibility.md). On first use, or when plans and budget are unknown, run the one-message intake in [onboarding and resources](references/onboarding-and-resources.md), which a user who does not work with code skips. When resuming long work, revalidate [checkpoints](references/checkpoints.md).

## 2. Choose the depth, then load references

Pick depth by risk, blast radius and reversibility, not diff size:

- **Light:** an ordinary explanation, short edit, naming pass, or narrow reversible fix. Read the real material, complete the edit, verify the affected surface. No plan doc, ledger or fresh reviewer needed. Load a reference only when a specific rule in it applies.
- **Standard:** a bounded feature or bug, substantial research or analysis, a spec, guide or small flow. Load the matching references, run focused acceptance and regression checks, render-check formatted artifacts, and checkpoint if multi-step.
- **Deep:** security, trust, auth or payment boundaries, data-loss or migration risk, concurrency and state races, multi-system delivery, broad redesign, or an explicitly exhaustive audit. Add threat and dependency mapping, independent review, integrated real-surface proof, and coverage limits recorded in the checkpoint's Evidence rows.

A one-line auth change can be Deep; a large harmless formatting pass can be Light. Escalate when evidence reveals risk. For Standard and Deep work, keep a compact requirement-to-evidence map using the [status words](references/checkpoints.md#status-glossary).

**Load rule (Standard and Deep):** before the first code edit, artifact write or worker dispatch, open each matching reference below with your file-reading tool, one read per file, in full, and follow it as written. Reload [frontend](references/frontend.md) in full before writing each visual brief, and [visual assets](references/visual-assets.md) before each image batch, since direction work drifts from them fastest. Record which references and depth you loaded in your notes; say it in one short line only to a user who works with code.

**After a compaction or continuation summary:** before the next edit or dispatch, re-read the checkpoint and brief, reload SKILL.md and the active reference files in full (one file per read, never the whole folder, never a shallow head), and reload any deferred tool schemas you will call. Line 1 of your checkpoint's Workflow Pin lists those files. On multi-turn Standard or Deep work, keep that two-line pin at the top of the checkpoint ([format](references/checkpoints.md)). Workers never inherit this skill, so every brief starts with the role-card line from [delegation](references/delegation.md#brief-workers-with-role-cards).

| Leading word: when the task involves | Read before acting |
|---|---|
| **Research or decision:** answers, deep research, citation checks, POVs | [routes](references/routes.md#research-or-decision) |
| **Coursework:** an assignment or graded submission | [routes](references/routes.md#coursework-or-assignment) |
| **Small edit:** a targeted edit or plain re-pitch | [routes](references/routes.md#small-targeted-edit-or-plain-re-pitch) |
| **Ramble build:** building from a rough idea with no stack or method given ("just make it") | [open-ended builds](references/open-ended-builds.md), plus the route for the actual work |
| **Writing:** prose, voice, technical docs, UI copy, agent instructions | [writing](references/writing.md) |
| **Prompting:** writing or deepening a prompt or brief for another model, including after "too shallow" criticism | [prompt patterns](references/prompts.md) |
| **Teaching:** explaining, tutoring, study guides, exam cheat sheets | [learning](references/learning.md), plus [frontend](references/frontend.md) when the output is an interactive page or app |
| **Naming and ideas:** brainstorming, comparing directions, product or brand names | [ideation and naming](references/ideation-and-naming.md) |
| **Idea validation:** whether an idea is worth building, finding a project, testing demand, competitor maps, pivots | [problem discovery](references/problem-discovery.md) |
| **Spec:** PRDs, specs, ADRs, plan reviews, strategy | [strategy and ops](references/strategy-and-ops.md#specs-plans-and-strategy) |
| **Data ops:** database migrations and backups, deploys, incidents | [strategy and ops](references/strategy-and-ops.md#databases-deploys-and-incidents) |
| **Triage:** inbox, meetings, status updates, issue triage, bug intake | [strategy and ops](references/strategy-and-ops.md#triage-synthesis-and-communications) |
| **Analysis artifacts:** financial or quantitative models, metrics and A/B tests, data viz, architecture diagrams, PDFs, decks, spreadsheets | [data and artifacts](references/data-and-artifacts.md) |
| **Security:** threat models, security diff or code audits, vulnerability validation, untrusted inputs, hardening | [security](references/security.md) |
| **Images and print:** any generated or processed image (app and theme art, wallpapers, illustrations, posters, brand art), apparel, stickers, packaging | [visual assets](references/visual-assets.md), plus [frontend](references/frontend.md) when the image sits in an interface |
| **Launch:** announcing a product, feature, release or repo (launch film, post, launch day) | [product launch](references/product-launch.md), plus [video and audio](references/video-and-audio.md) for the film |
| **Video and sound:** demos, social cuts, clips, voiceover, music, sound effects, captions | [video and audio](references/video-and-audio.md) |
| **UI:** any visible interface, layout, design, redesign or theme | [frontend](references/frontend.md) |
| **Public page:** a marketing, landing, company or product page | [public pages](references/public-pages.md), with [frontend](references/frontend.md) |
| **Design alternatives:** unresolved options, reference boards, stress-testing a component | [design experiments](references/design-experiments.md) |
| **Motion:** transitions, gestures, interactive feedback | [motion and interactions](references/motion-and-interactions.md) |
| **Code change:** feature, bug, refactor, CLI or mobile harness, bounded invariant | [engineering](references/engineering.md), plus [frontend](references/frontend.md) for visible behavior |
| **Performance:** latency, CI speed, cache layers, model-serving hillclimbing | [optimization](references/optimization.md) |
| **State:** tangled flags, async races, formal models, shared mutable state, cross-file co-change | [state and boundaries](references/state-and-boundaries.md) |
| **Integration:** a working product or integration journey end to end (auth, providers, devices, real services) | [product readiness](references/product-readiness.md) |
| **Stale build:** doubt that the served or installed build matches the source | [runtime preflight](references/runtime-preflight.md) |
| **Test quality:** weak tests, hollow green suites, behavior maps, reusable verification harnesses | [verification methods](references/verification-methods.md) |
| **Improvement portfolio:** "improve this", broad or exhaustive audits, improvement portfolios | [improvement](references/improvement.md) |
| **PR:** PR review, splitting, feedback triage, CI and merge readiness | [PR readiness](references/pr-readiness.md); landing, stacks and inherited PRs at [land, stack and inherit](references/pr-readiness.md#land-stack-and-inherit-prs) |
| **Delegation:** parallel workers, competing bake-offs or independent reviewers (read before the first handoff) | [delegation](references/delegation.md) |
| **Long run:** unattended or multi-hour runs, handoff documents, rebuilding context from earlier sessions | [long runs and handoffs](references/long-runs-and-handoffs.md) |
| **Retro:** a requested session retrospective, durable learnings, or skill and workflow tuning | [retrospective](references/retrospective.md) |

## 3. Produce and check

Make concrete decisions; "clean typography", "clear prose" or "good tests" are not decisions. Strong defaults are starting judgments that yield to user anchors, existing systems and scope; state task-specific exceptions clearly.

Deliver the smallest useful checkable slice. Match proof to the deliverable: verified primary sources for research, voice and accuracy for prose, formula and render inspection for models, PDFs and decks, and actual runtime behavior for working software. For runtime work, record source or build identity, the exact command, the raw result and limits, and verify the served build matches your edit. A fixture, compile pass or delegate report proves only its boundary. Review the integrated final state, labeling self-review where independence matters.

After repeated rejected assumptions or a major misunderstanding, stop expensive iteration, show the corrected brief plus one concrete specimen, and align before continuing. After two failed technical attempts sharing a premise, test that premise before another patch. Count review rounds per work package and follow the [round limits](references/delegation.md#review-round-limits).

This step is done when every Done and Proof row in the map is verified, blocked or n/a.

## 4. Deliver or hand off

Return the actual outcome or artifact, the checks that matter, and open limitations. Keep small replies small. Write to the user in plain words. Keep file names, depth labels, status words and internal terms (brief, route, board, specimen, worker, gate) out of replies unless the user works with code, and call a board a few numbered options to pick from. Never ask the user to run a command, install something or edit a file; do it yourself, or give the steps as clicks. Open a multi-step or delegated work report with what failed or was skipped, what stays unverified, and any change made outside the ask (config, CI, other files); a check whose errors were hidden, or that ended in `|| true`, is not evidence. Answer a status question ("is it fixed?") with yes, no or not yet first, then what is left; answer a repeated ask with where things stand. Run any check you can run instead of handing it to the user, and mark each claim observed, inferred or a guess. Update [checkpoints](references/checkpoints.md) in place at meaningful boundaries for multi-stage work. Failed, stale, unavailable or unrun required checks remain open. Preserve evidence before cleaning up, and clean up only resources this task owns.
