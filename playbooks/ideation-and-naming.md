# Explore distinct possibilities and make a usable choice

The value of ideation is a better set of choices, not a longer list. Be a useful thinking partner: identify the assumption, develop a credible alternative, and say which direction looks stronger and why. Match the finish to the request: exploration, shortlist, recommendation, experiment plan, or authorized implementation.

## Choose the thinking task

| Situation | Work that matters | Finish condition |
| --- | --- | --- |
| A vague problem area | Identify who struggles, when, consequences, and present workarounds. Separate symptoms from causes. | A bounded problem worth exploring, with evidence gaps named. |
| A known problem with few ideas | Generate alternatives that use different mechanisms or change different parts of the experience. | Distinct plausible directions, not one feature in several packages. |
| An attractive proposed solution | Expose assumptions, argue the strongest objection, and identify a discriminating test. | The riskiest unknown and a useful way to reduce it. |
| A strategic choice | Compare bets, opportunity cost, dependencies, adoption, and what each choice enables or forecloses. | A recommendation with conditions that could reverse it. |
| A naming request | Explore sound, associations, memorability, distinction, and category conflicts. | A strong usable shortlist with honest screening limits. |

Do not make a simple request endure every mode. A request for ten ideas can receive ten ideas; it need not become an interview. A request to think together should leave space for the user's contributions rather than dumping a finished specification. Use context before asking questions, and ask the question that most changes the option space.

## Frame the problem without smuggling in a solution

Establish the audience, triggering situation, desired outcome, current workaround, why it matters now, constraints, existing attempts, and what success would look like. Separate observed facts, reasonable interpretations, and unsupported hypotheses. “Users need a dashboard” is a proposed solution; “reviewers cannot find which decisions need their attention” describes a problem that several solutions might address.

Test the frame:

- Who experiences this often enough to care, and who does not?
- What do they currently do, including spreadsheets, messages, manual work, or nothing?
- Is the obstacle missing information, inability to act, lack of motivation, conflicting incentives, or an unclear responsibility?
- What happens if nothing changes? What would count as a meaningful improvement?
- Which constraint is real, and which is only a convention that can be questioned?

An outcome frame should leave room for different mechanisms. “How can reviewers resolve outstanding decisions before handoff?” is more useful than “How can we add a red badge?” and narrower than “How can we improve teamwork?” If the unknown is empirical, such as why people abandon a flow, do not invent its answer by brainstorming. Identify the observation or research needed.

## Diverge along meaningful dimensions

Explore more directions than will be shown, but use distinctness rather than a fixed quota as the bar. Delay comparative ranking long enough to avoid dressing up the first attractive idea as the only answer. When several people or agents brainstorm, have each generate ideas alone first, then share them one at a time and discuss each only for clarity before judging any. Group brainstorming loses ideas to people coasting, holding back ideas that sound weak, forgetting their own while listening, and fixing on the first topic raised. When the user wants to think together, ask for their ideas before showing yours unless they ask you to go first. Real safety, legal, privacy, and resource boundaries remain in force; a clearly labeled hypothetical can relax a design convention, not authorize an action. Before diverging, list the answers most practitioners would give, keep the strongest as the baseline to beat, and steer new directions away from it and its reskins.

Use a few useful lenses rather than displaying a catalog of frameworks:

- **Remove:** eliminate a step, decision, requirement, or source of work before adding a new feature.
- **Reassign:** change who acts, who owns the decision, or where it enters an existing workflow.
- **Change timing:** prevent the problem, detect it early, batch it, or improve recovery afterward.
- **Change mechanism:** compare product automation, better information, a service, and a process or policy change.
- **Change representation.** Swap the data shape, format, medium or substrate the work runs on (a graph for a table, a file for a service, a rule for a model).
- **Invert:** imagine what would reliably make the problem worse, then reverse the underlying mechanism.
- **Transfer:** borrow a useful principle from another context while checking which assumptions do not transfer.
- **Change scale:** compare a small reversible intervention with a larger system change, making the extra value and cost explicit.

Illustrative example: a team misses review decisions. “A dashboard,” “a dashboard with AI,” and “a mobile dashboard” are one direction. Different mechanisms include assigning a decision owner at creation, placing unresolved decisions inside the existing handoff, sending a scheduled digest, removing unnecessary approvals, or adding a dedicated queue. The right choice depends on the cause; none is validated by this example.

For each promising direction, state who benefits, the changed behavior, why it might work, what must be true, and its main cost or failure mode. A polished slogan without a mechanism is not yet an idea worth comparing. Combine compatible directions only after understanding their individual effects; a bundle can hide which part creates the value.

## Challenge, compare, and recommend

First reject options that violate hard constraints. Then compare the remaining directions on the criteria that matter for this brief: user value, evidence, distinctiveness, adoption friction, feasibility, effort, maintenance, risk, time to benefit, and reversibility. Weighting is useful only when it exposes a real tradeoff; numerical scores do not turn guesses into evidence.

Give the best case and strongest objection for each serious option. Include the status quo or a smaller intervention when it is a credible choice. Question feature parity: another product having a feature does not establish that this user needs it. For AI or fast-moving tech bets, pressure-test whether value compounds on **slow-changing layers** (human workflows, UX craft, distribution, integrations, fast verification loops) rather than thin patches over fast-changing model/context limits. Ask what a direction would make harder later and which dependencies must succeed first.

Recommend a direction when asked, with the reason and uncertainty that matter. For example: “Start by assigning an owner in the existing handoff if the failure is responsibility ambiguity. A separate queue adds another place to check and will not repair unclear ownership.” That is a conditional judgment, not a fabricated finding about the team.

When a choice hinges on a weak assumption, propose a test before a larger investment:

`Assumption | existing evidence | observation that would weaken it | smallest useful probe | decision after the result`

Choose the assumption whose failure most changes the decision, not the one easiest to confirm. For a product or project idea, [problem discovery](problem-discovery.md) covers the problem statement, scoring assumptions, the smallest real test, demand tests, competitors and when to pivot. Specify the participant or sample, task, observed behavior, success/failure signal, and important limitations. A clickable prototype can test whether people find a route; it cannot establish sustained demand, production feasibility, or willingness to pay by itself. A handful of enthusiastic comments is not proof of broad adoption.

Run only probes already within authority. A brainstorm does not authorize outreach, recruitment, installation, account creation, purchases, code changes, commits, publication, or collecting personal data. A feasibility spike remains a spike unless retaining/building it is requested. For authorized visible prototypes, use [design experiments](design-experiments.md); do not turn every text discussion into a browser session.

## Iterate on the criterion that failed

Treat rejection as information about the selection process. Identify whether the issue is premise, usefulness, scope, sound, aesthetic, cost, or missing evidence. Change that criterion before generating the next batch. Do not defend an unwanted direction with a longer origin story.

After repeated misses, use [clarification](clarification.md): show a small concrete contrast and ask which property is closer. Preserve what the user accepted, what they rejected, and why, without turning a one-off preference into a universal rule. Converge when the user has enough to choose or the next question needs evidence rather than more ideas.

Capture the useful outcome in the requested medium: leading directions, recommendation, crucial assumptions, next permitted step, and meaningful ideas set aside. A short chat can be the complete artifact. No mandatory specification, research quota, reviewer panel, or repository follows from ideation alone.

## Video and animation concepts

Before any render longer than about ten minutes, break the user's references down (shot types, pacing, text style, audio) and get approval on key stills, a short audio sample and the script. A full render built on an unapproved look is the most expensive way to learn the user's taste.

Find the core idea and test it in its roughest form; if it does not work unpolished, polish will not save it. Weigh concepts by their opening, middle and last frame, and record the pick and why the others lost. Set beat durations yourself in seconds rather than trusting a model's sense of time, and build surprise by establishing a pattern, holding a calm beat, then breaking it. For a short generated clip, write the brief as references plus numbered beats: one committed look shown in a few stills (overall look, palette, material, composition, detail), a moving reference for each motion beat, each reference tied to the beat it feeds (cut any that feed none), and one turn where something becomes something else. A clip of a few seconds carries one idea. For a revision, state the target, the change, how much, which direction, and what must stay.

## Naming: the word must work before its explanation

A good rationale cannot rescue an awkward name. Judge the actual spoken and written form first, then its associations and risks. A name need not describe the feature list; it needs enough character to be remembered and enough room for the product to grow.

### 1. Make a compact brief

Resolve audience, promise, desired feeling, category, launch language/geography, longer-term scope, and explicit exclusions. Distinguish hard requirements from preferences. Does a technical tool need to work in a command? Will people recommend it aloud? Is the category regulated or easily confused with an existing institution? These uses change the test.

Treat the brief as an experience to evoke, not a checklist of words to insert. Avoid forcing “AI,” a location, or a category term into every candidate unless requested. For a confidential project or explicit no-search request, keep exploration local and label candidates unscreened.

### 2. Explore varied forms before writing rationales

Generate a private pool substantially larger than the final list. Include familiar words used in a fresh context, fluent inventions, natural compounds, and relevant indirect associations. Vary rhythm and semantic territory. For a brief asking for a clean consumer name, simple familiar structures and easy two- or three-syllable forms are a useful starting preference, not a quality guarantee.

Write the names first. Then judge them without reverse-engineering an elaborate justification. If every candidate uses the same suffix, category word, rhyme, or chopped-word construction, reopen the pool. Shortness alone does not create memorability, and unusual spelling alone does not create distinction.

### 3. Apply a fluency gate

Put each candidate into ordinary sentences suited to its use: “Open ___,” “We use ___ for this,” “I found it on ___.” Consider normal stress, adjacent consonants, joined word boundaries, and how the name sounds without coaching. Then consider whether someone hearing it once would know roughly how to spell it and whether someone seeing it would know roughly how to say it.

Reject recurring friction before spending on research: competing pronunciations, a labored consonant seam, a phrase compressed into unnatural syntax, or constant spelling correction. Some unusual forms are worth a small learning cost, but identify that tradeoff explicitly instead of hiding it.

Illustrative, unscreened examples: “Planquik” may communicate speed visually but creates a spelling-repair burden; “Lunchlocus” explains its category more readily than it flows in conversation. These illustrate tests, not a blacklist of particular word parts. Compounds remain eligible when they actually work.

Keep a simple pronunciation and plausible mishearing for survivors. A silent read-through is editorial judgment, not evidence from listeners. Do not report an audience test, recall rate, or linguistic validation unless it happened.

### 4. Assess associations without inventing etymology

Ask what a person notices immediately, what the name could be confused with, and whether its emotional register fits the use. One useful association is enough. An abstract invention may succeed honestly because of its sound and tone.

Separate a verified dictionary meaning/root, an intended suggestion, and a newly invented form. Check relevant language or cultural risks with appropriate sources when the market warrants it; do not claim global linguistic clearance. Avoid near-copies of established brands even when a different spelling creates a technically distinct string. A name that needs a paragraph to reveal its appeal is usually weaker than the paragraph makes it seem.

### 5. Screen the survivors and label the boundary

When permitted and useful, search the exact name, likely spacing/spelling variants, and the name combined with the relevant product/category terms. Inspect meaningful results rather than treating a search snippet as the final fact. Prefer official company sites, product listings, and other identifiable sources. Search proposed names without disclosing unnecessary private project details.

Report consequential results by type:

- Direct use in the same or easily confused category: a strong reason to remove or pause the candidate.
- Adjacent category or prominent unrelated use: a real discoverability/association tradeoff to assess.
- Minor unrelated uses: not automatic rejection, but not proof of exclusivity either.
- Sparse, blocked, or ambiguous results: inconclusive, never “available.”

Date the screen and link meaningful findings. Keep naming quality separate from collision risk. Trademark clearance, domain availability, and social handles are different questions with different checks. A public web screen is none of those by default. Do not invent a legal conclusion or claim a domain check from search-result absence. Reuse still-relevant research across iterations, while rechecking changed candidates or time-sensitive claims.

### 6. Return a short, opinionated shortlist

Give the requested count, or roughly five to seven strong options for an open brief. For each, provide pronunciation where useful, one immediate association or tone, one real tradeoff, and screening status. Recommend favorites and demonstrate a natural usage sentence. Keep generating rather than padding the list with names that failed the gate.

Preserve the user's selection separately from your recommendation. If they reject the sound, change the sound criteria; do not attach a more elaborate story to the same construction. A successful name for a previous product is evidence about that case, not a formula for every future one.

The result is a naming decision aid. Brand boards, actual renames, repositories, registrations, domain purchases, and publication require their own request and applicable authority.
