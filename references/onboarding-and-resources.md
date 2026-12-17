# Start useful, learn preferences progressively

## First use: one short intake

Look for a saved profile before the first Standard or Deep task. Check the host's memory, the project's agent instructions, and `~/.config/end-to-end/profile.md`. When nothing in the request or workspace shows the user works with code, skip this intake. Assume one paid chat plan, no paid extras, no installs and no version control, start the work, and ask about money only when a paid step comes up. Otherwise, if none covers plans and budget, the first reply restates the brief and asks these once, in plain words, as one message with a recommended default for each:

1. **Plans and tools:** which AI subscriptions, API accounts, and apps they have (and the tier, if known), and whether any of them is running low right now. This decides which models and how many helpers to use, and where bulk work goes.
2. **Money for extras:** a limit for paid things outside those plans, such as API calls, generated assets, hosting, domains, and paid libraries. The answer can be an amount, "ask me first" (the default), or "no limit".
3. **Speed and involvement:** "fastest usable version first, then improve" (the default) or "fewer, more finished steps". Ask whether they want to pick at milestones or only see the result.
4. **Standing permissions for this project:** installing free tools and packages it needs, committing on a work branch, pushing it, opening PRs and updating tracker issues, and running the project locally. The recommended default is yes to all of them. Everything else (merging, deploying, posting, publishing, paying, credentials, config changes, force-pushing and the rest of the list in [Permissions](compatibility.md#permissions)) is outside this question and waits for the user's OK.

A reply like "just go" accepts the defaults. Ask once, then keep working: read-only grounding and research continue while the answer is pending. Nothing paid, installed, or committed happens before the answer.

With the user's OK, save the answers as a short non-secret profile in the host's memory, or at `~/.config/end-to-end/profile.md`. Never store keys or passwords there. Later tasks read the profile and do not ask again. When a task would cross a saved limit, ask about that one item. Update the profile when the user changes a plan or limit. After each build with a visible design, add one line to a **Past projects** list in the same profile (only when the user agreed to a profile; otherwise skip the list): date, project, brand name and place, ground hue, display face and hero layout. Keep the latest ten. A new build reads the list before it picks names, places and a direction.

Outside this intake, start the actual request before setup questions. Detect the current host, relevant tools, project commands, existing artifacts, and known preferences. Ask a short question only when the answer changes this task. This intake is the only onboarding round, and it runs in the current workspace.

Set explanation depth and the mode (tutoring, collaboration or finished delivery) from the user's attempts and corrections; read a rough prompt as haste, not inexperience.

## Orient on a large codebase

Generate a targeted **slice explainer** for the exact area the task touches (how one subsystem works right now: entrypoints, data flow, invariants, and a diagram walkthrough when it helps) instead of loading the whole repository. Record lasting architecture findings where [durable facts live](checkpoints.md#where-durable-facts-live).

## Effort and allowance

Distinguish reasoning effort, helper count, wall time, context size, and paid spending. They are not interchangeable. A configured small/medium/large budget is a strategy preference, not a meter of remaining quota or a spending cap. Report only usage you can see and capabilities the host exposes; fixed subscription-hour estimates are guesses.

For ordinary work prefer one capable owner and existing deterministic tools (push recurring checks into zero-token static analysis, types, and linters rather than burning model tokens on prose reminders; reserve top reasoning capacity for diagnosis, architecture, and plans while delegating bounded mechanical execution where available). For large work choose useful independent lanes and a total helper/round budget as well as concurrency. Reserve effort for integration, final checks, and a resumable handoff. Delegate to close a concrete evidence or implementation gap, not to fulfill a panel quota. Reuse valid source inventories, project scripts, and same-state evidence without duplicating passes.

If preferences are unknown, use a balanced approach and get a usable slice early. When time, allowance, or paid cost would materially increase, explain the tradeoff and ask whether to deepen, narrow, or pause. Honor explicit “conserve” or “go deep” requests while keeping every safety gate and reporting skipped checks as skipped. If necessary verification cannot fit, deliver a labeled checkpoint and the remaining check, not a false completion.

Use model/capability choices the host actually exposes, respecting user/project requirements and the plans in the profile; extra capacity is a paid extra under the profile's money limit, and you say when you buy it. Onboarding writes only the profile the intake allows, with no tracking, reminders or data collection. Keep task-specific feedback scoped unless a lasting preference is explicit or well supported.

## Spend effort where it can alter the result

Choose a strategy from the task's bottleneck. Missing facts call for targeted retrieval; uncertain visual direction calls for one representative specimen; risky state logic calls for discriminating transition checks; a long mechanical transformation calls for a script. More reviewers do not cure missing raw evidence, and more prose does not cure an unresolved product decision.

Use a bounded first pass that can inform the next one. Reserve real time for integration and final checking rather than spending the whole allowance on investigation. For “conserve,” prioritize the requested outcome, reuse sound existing patterns, and name deferred optional refinements. For “go deep,” broaden actual failure/context coverage rather than repeating the same review with different labels.

Stop an avenue when it is duplicating evidence, no longer changes a decision, or needs a new permission. A useful checkpoint says what is complete, what remains, and the smallest next investment that would change confidence. A missing preferred tool or workflow narrows the method, not the task.
