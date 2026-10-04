# Evidence behind the workflow

The [workflow](workflow.md) was rewritten on October 4, 2026, after reviewing the locally available Codex session files. The first draft relied too heavily on installed instructions and did not describe the user's project history well enough.

## What the review covered

The review streamed 1,808 JSONL files from Codex's local session and archived-session directories. Of these, 1,373 were identified as delegated worker files and 435 as primary-session or fork candidates. Files are not a count of independent conversations: forks, continuations, and repeated context can overlap.

After removing worker conversations, injected skill bodies, environment metadata, delegated task prompts, repeated transport content, and other material that was not a direct human request, the working set contained 1,078 distinct request texts across 157 session IDs. Their session start dates ran from May 24 through October 2, 2026. These figures describe this local review, not all sessions ever held or all cloud history.

The workflow uses direct requests and corrections to establish preferences. An installed skill establishes availability and its documented behavior. A skill mention establishes that it was requested or discussed; it does not independently prove that every step ran successfully. The document avoids reporting a skill-use leaderboard for that reason.

Cursor history was initially located, but the user narrowed this review to Codex session files. Cursor conversations are not the basis for the revised workflow. Raw histories, quoted transcripts, session IDs, private memory files, credentials, and global assistant instructions are not included in this repository.

## Patterns and examples

| Period | Evidence summarized | Where it appears in the workflow |
| --- | --- | --- |
| June | Requests to inspect existing project state, implement existing plans, include relevant skills, review combined local changes, and create continuation handoffs. | Starting state, skill selection, local work, handoffs. |
| July 5 to 9 | CRM requests invoking Wayfinder and Grill with Docs, asking for missing ticket detail, batching answers, and turning decisions into specs and tickets. Interface audits covered mobile layout, brand colors, and employee workflows. | Decisions, specs and tickets, frontend scope. |
| July 12 to 14 | Requests to create Burn and Improve AIO, corrections about incomplete specialist coverage, and conversion of review findings into local implementation work. Later frontend requests removed automatic Composer use. | Broad reviews, delegation, frontend routing. |
| July 24 to 31 | CRM notification, validation, file-sharing, and backlog work. Messaging research needed both technical planning and an explanation suitable for a travel-company director. | End-to-end behavior, audience-specific writing, backlog reconciliation. |
| August 5 to 12 | Reviews of wider commit ranges, branches and worktrees, a larger ticket dependency graph, approval of planning without implementation, then authorized work in previews. | Review scope, approval stages, release paths. |
| August 17 to 20 | Document-viewer testing exposed downloading instead of viewing despite checks. Small fixes did not warrant extra tests. Ignored lint and React Doctor findings needed scrutiny. | Meaningful verification, real interactions, supported findings. |
| August 22 to 28 | Esports analysis work framed around a real team's preparation problem, model and recall questions, local handoffs, and independent research. Requests also consolidated cross-tool skills and used local bookmarks for resources. | Project purpose, research, source coverage, reusable skills. |
| August 29 to September 3 | Product-focused Burn review, deferred extra work, Blueprint proposals and workshop planning, and repeated corrections to writing tone and audience. | Scope choices, human-facing writing, teaching. |
| September 8 to 20 | An app clone needed the app's behavior rather than its landing page. Coursework templates became reusable skills. Teaching tests needed to accept valid alternatives. Resource indexing needed actual source coverage. | Prototypes, study skills, teaching, retrieval verification. |
| September 23 to 29 | Native recorder, Blueprint chat, photo interactions, and workshop writing. Requests stressed a real redesign, platform capability, battery considerations, connected sources, useful wording, and practical learning. | Visual iteration, native work, dependencies, user workflows. |
| October 2 | Workshop prototypes used explicitly selected Cursor models, followed by a request to stop Cursor work and return to Codex. | Task-specific tool and model choices. |

## How to read the conclusions

Repeated behavior supports statements such as often starting with project state, keeping local handoffs, and asking for specs and tickets on larger work. Some examples establish a change in preference, particularly frontend routing and version-control choices. The latest explicit request controls a particular task.

The workflow is a reconstruction written in the first person for readability. It does not claim Nishit wrote each sentence. It also does not turn old project constraints into new global rules. Recommendations from an installed skill, such as applying TDD at particular seams, are not labeled personal habits without supporting requests.

For skill origins, the evidence is different. [Sources](sources.md) uses the local shared lockfile, recorded Git upstreams, and plugin metadata. Those records support where the installed copies came from, not proof of original authorship, license coverage, or every intermediate installation step.
