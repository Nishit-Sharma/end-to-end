# Write for the person and the purpose

Good writing makes a specific reader understand, decide, feel, or act — editorial quality comes from choosing what belongs and how it lands, not smoothing every sentence. Read supplied material and existing drafts before touching structure or voice.

## Establish the writing contract

Confirm audience, relationship, central point, medium, facts, target length, and intervention scope (light edit vs structural rewrite vs new draft vs collaborative shaping). Never turn a grammar fix into an argument or voice rewrite.

For substantial pieces, anchor on one sentence: *"This reader should leave understanding ___, because ___."* Identify the supporting evidence and desired action (or recognition for essays). Deliver the actual text — a plan is not a draft.

## Extract an authentic voice, not a personality label

Use authorized samples matching the target audience and medium (keep personal writing, institutional copy, transcripts, and aspirational examples distinct — never average people or registers). Analyze six dimensions (silently for routine tasks; explicitly for requested voice guides):

| Dimension | Inspect | Actionable output |
|---|---|---|
| Tone & stance | Peer vs instructor, warmth, certainty, humor, self-disclosure | Name relationship & confidence (not "authentic/professional") |
| Diction | Plain/technical terms, contractions, concrete nouns, slang | Keep characteristic vocabulary; flag borrowed-sounding words |
| Syntax | Openers, clause order, deliberate fragments, questions, parallels | Capture recurring moves without forcing one template |
| Rhythm | Sentence/paragraph length contrast, pauses, explanation density | Match emphasis pattern, not an arbitrary word quota |
| Formatting | Dashes, parentheses, lists, headings, whitespace, emoji | Match intentional channel habits |
| Transitions | How the writer opens, introduces evidence, contrasts, closes | Record structural moves without parroting catchphrases |

- Distill to concrete, evidence-linked observations ("uses contractions; states the objection before answering," not "bold and engaging"). Separate explicit preferences from inferred habits; thin samples justify cautious matching, not an invented profile.
- **Requested reusable voice guides only:** also audit conspicuous absences (punctuation, openers, tones consistently absent despite opportunity) and record them as confidence-labeled inferred avoid rules scoped to that register (separate from explicit user bans; retain contrary examples). Test the guide on a fresh topic scoring both positive signatures and avoid rules, compare against a real sample, and refine mismatches without promising indistinguishability or fabricating user tests.
- **Zero invented life details:** never fabricate personal anecdotes, feelings, metrics, or credentials for authenticity. Use real supplied details, clearly labeled illustrative examples, or visible placeholders when facts are missing.

## Build the argument before polishing sentences

Choose an entry point that raises the right reader question (a finding for memos, an incident for essays, a useful outcome for tutorials — not a mandatory intro/three-points/recap).

1. **Ground prerequisites first:** define a concept before leaning on it (plain prose can still hide unintroduced ideas).
2. **One job per paragraph:** establish a problem, mechanism, evidence, objection, or shift — merge or cut duplicates.
3. **Causal transitions:** each block answers the question raised by the previous one ("Furthermore" cannot bridge a logic gap). *Example:* instead of *"Retries duplicate orders. Idempotency solves this,"* explain that timeouts hide server state, introduce request keys to recognize retries, then cover implementation and limits.
4. **Keep the opening's promise:** if drafting discovers a better argument, revise the opening; stop when the argument lands.

Pick structure by task (prose for argument, bullets for parallel choices, numbers for sequence, tables for repeated comparable fields, diagrams for non-linear relationships). Quote when exact wording matters; paraphrase when the idea matters. In collaborative shaping, offer 2–3 distinct openings and re-read shared drafts before each write to preserve user edits.

## Apply four editorial passes (in order)

1. **Substance & fidelity:** tie claims to concrete actors, mechanisms, consequences, and identifiable sources. Replace empty generic copy (*"empowers teams to collaborate seamlessly"*) with verified specifics (*"reviewers comment on the same draft and see unresolved decisions"*), or ask for missing facts. Preserve uncertainty (*"logs suggest"* ≠ *"caused"*).
2. **Structure & weight:** lead with the point; cut throat-clearing, heading restatements, empty intensifiers, redundant synonyms, forced three-part lists, and hollow contrasts (*"not merely X, but Y"* without substance). Prefer actor + verb over nominalizations (*"The reviewer must finish"* over *"Completion is required"*), without compressing so hard the reader must decode fragments. Ask of each sentence whether it states the finding or stages its arrival, and rewrite the staged kind: reveals (*"It is not X. It is Y."*), verdict-shaped or coy headers, aphoristic paragraph closers, straw-man knockdowns (*"the obvious reading is wrong"*), drum-roll fragment runs, abstractions cast as actors (*"the table shows it"*), and adverbs or absolute negatives (*plainly*, *nothing*) standing in for evidence. Keep a metaphor that is the clearest available description.
3. **Voice, tone & rhythm:** review cadence aloud/silently; fix backtracking, unclear pronouns, and monotonous beats. Vary sentence length to fit thought; lower cleverness around loss, money, danger, and errors without manufacturing apologies or flattening intentional low-stakes humor.
4. **Surface & consistency:** verify names, dates, numbers, terminology, links, headings, grammar, and formatting. Apply **Orwell's six clarity defaults** — avoid worn metaphors, pick a short word over a long one, cut any word you can cut, prefer active over passive, use everyday English over jargon, and break any rule rather than write something barbarous — and scrub generic AI-slop filler phrases. Default to plain words, sentence-case headings, and restrained emphasis unless style differs (defaults, not universal bans on dashes, passive voice, or technical terms). Never rely on AI-detector scores or inject deliberate errors to "sound human."

## Technical documentation: choose the reader's job

Keep Diátaxis purposes distinct (clearly labeled if a short README combines them):
- **Tutorial (learning):** concrete end result, prerequisites, dependable steps, visible checkpoints; defer deep theory.
- **How-to (achieving a result):** preconditions, ordered steps, decision branches, warnings *before* guarded actions, completion check.
- **Reference (exact facts):** mirror product structure and real symbols; state defaults, accepted values, units, side effects, errors, and versions.
- **Explanation (understanding why):** problem, causal model, alternatives, tradeoffs, and evidence-backed recommendation.

Use real paths, commands, and UI labels; put conditions before actions; keep modifiers ("only") next to their target; repeat nouns over ambiguous "it"; verify runnable examples and mark untested steps.

## Interface copy: specify what happens

Inventory existing strings, terminology, and locales first; verify actual code behavior (*"Remove member"* ≠ *"Delete account"*). Use [frontend](frontend.md) for rendered/accessibility checks.

| Surface | Default | Verify before shipping |
|---|---|---|
| Action | Verb + object when ambiguous ("Save draft") | Matches exact side effects? Accessible name on icon-only controls? |
| Link | Specific destination/purpose | Distinguishable out of context (no repeated "Learn more")? |
| Input | Persistent label + realistic format example | Requirements visible before error; example matches validation? |
| Setting | Enabled state ("Send read receipts") | On/off maps cleanly with no double negatives? |
| Error | What failed + what's safe + known next step | Cause/recovery verified (never guess "network" or promise retry works)? |
| Empty state | Why empty + relevant next action | Separates first-use, zero-matches, and real error? |
| Progress/result | True state + affected object | Pending ≠ saved; partial results show counts + retry path (e.g., `"6 of 8 uploaded. Retry 2 failed"` only if true)? |
| Destructive confirm | Object + consequence + reversibility + specific labels | Exposes real data loss, multi-user effects, and actual undo support? |

Prefer undo over confirmation walls for frequent recoverable actions (only promise undo when implemented). Localize whole messages with placeholders, locale-aware plurals, and locale date/currency/number formatting; test long strings and narrow layouts; label unseen CMS/server strings unverified.

## Agent instructions: make the next action unambiguous

- Write executable procedures, not lists of virtues: put the common path first and route specialized detail behind pointers naming **subject + trigger condition**.
- Keep one authoritative home per rule (reference elsewhere); preserve non-obvious reasons and gotchas without duplicating cheaply discoverable commands.
- Replace vague gates ("verify thoroughly") with observable completion criteria, missing-prerequisite recovery, and explicit permission boundaries. Put mechanical invariants in deterministic checks; keep examples for judgment calls.
- Test instructions on normal use, ambiguity, missing tools, partial completion, and tempting overreach; trim repetition, never the discriminating mechanism.

## Delivery gate

Diff final text against sources for lost caveats, inflated certainty, invented promises, or altered facts; check voice, coverage, format, links, and rendered pages (disclosing unrendered/unvisited limits). A doc revised right after a change should describe the thing as it is now (history goes in the changelog or commit); have a reader who never saw the old version, such as a fresh subagent, check that no step leans on it. Deliver the draft/file cleanly without sending or publishing unless authorized.
