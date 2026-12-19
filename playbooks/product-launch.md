# Product launch: the package, the video, the day

Use when the user wants to launch, announce, or ship something publicly: a new product, a feature drop, a model or version release, an open-source repo. Pair with [video and audio](video-and-audio.md) for making the film, [writing](writing.md) for post and page copy, [frontend](frontend.md) for the landing page, and [product readiness](product-readiness.md) for proving the thing works before anything claims it does.

**Done** is a launch package the user has seen and approved as drafts: the video and its cuts, the post copy, the page people land on, and a short launch-day plan. Nothing goes public until the user says go, and every external write names its exact account first (the external-write invariant in [SKILL.md](../SKILL.md)).

## 1. Pin the facts before making anything

Collect these in one message, filling in what the repo, site, or earlier conversation already answers and asking only for the rest:

- **What it is:** one sentence on what it does and who it's for, plus the one thing that's new if this is an update.
- **The defining moment:** the single interaction or result that makes someone get it. Every asset is built around it.
- **Availability:** where and when people can get it (platforms, regions, waitlist or open), the price, and the plan limits.
- **Limits:** what doesn't work yet ("Windows soon", "beta", "invite only"). These get stated, not hidden.
- **The one action:** what a viewer should do next (download, sign up, join the waitlist, star the repo), and the exact link that does it.
- **Audience and channel:** who it's for and where those people already are. Check the channel from evidence (where similar launches got traction, what the user's existing audience uses), not from habit.

Then check the product. Run the defining moment end to end on the real build ([product readiness](product-readiness.md)). A launch asset never shows a flow that doesn't work. If it's only partly working, the assets show only the working part, or the launch waits.

## 2. The launch package

Build these as drafts, in this order, so later pieces reuse earlier ones:

1. **The post.** It opens with a clear "Introducing X" (or "X now does Y") line, then gives the specifics: what's new, price, availability, platforms, and the link. The post carries the facts; the video carries the feeling. On social platforms the post is the video's real home, so it has to stand on its own.
2. **The landing or feature page.** One link that takes people straight to the new thing (an install link, an "open in app" link, a pre-filled demo). State availability, pricing, and the limits from §1, and add a waitlist if access is gated.
3. **The longer write-up**, when there's more to say: a blog post, changelog, docs, or release notes with the plan limits, pricing table, and any benchmarks. Benchmarks go here, not in the video.
4. **The video**, a 16:9 master plus the cuts the channels need (§3). A vertical cut is extra work: re-compose it, don't just crop the master.
5. **Stills:** a scroll-stopping first frame used as the thumbnail, and two or three screenshots or short loops for replies and the page.
6. **The day plan** (§5).

## 3. Launch video craft

These patterns come from strong recent software launch films. Treat them as defaults to check against the user's references, not rules.

**Pick the format first.**

| Format | Typical length | Editing |
|---|---|---|
| Feature drop | about 20–25 s | one idea, a few beats |
| Brand or model film | 20–60 s | about one cut a second, faster at peaks |
| New-product walkthrough | 85–100 s | few cuts; one continuous demo with camera moves |

Shorter is easier to watch to the end. Only go past 90 s when the walkthrough really needs it.

**Explainer for a new concept.** When the audience doesn't yet know the problem exists (a pitch, a class or competition demo, a crowdfunding page), lead with the problem, not the product. Show the pain in the first 10 to 20 seconds, then who has it and why, the prototype solving it, the value, and a clear ask (try it, back it, vote, sign up). Under a minute keeps the most viewers; past one minute, more than half leave before the end. Use only music, footage and logos you have the rights to.

**Write for muted autoplay.** Social feeds autoplay without sound, so on-screen text and the visible product carry the story. Strong launch films often have no narrator at all. Default to on-screen text with music; add a voice only when the user wants one, and then still caption it.

**Show the defining moment in the first second or two.** Open on the name, the new icon landing, or the one interaction. The first frame doubles as the thumbnail, so it should already be worth stopping on. Don't open with a slow logo build.

**One specific task per scene, then its result.** Type a real, concrete prompt or action on screen ("Is NVIDIA undervalued?", a pencil sketch), then show what the product makes of it. Generic demo input ("Hello world") reads as filler.

**Real UI, made readable.** Capture the actual product, then enlarge or rebuild the relevant part on a clean background and move the camera between pieces. A full-screen raw recording is unreadable on a phone. Never generate or fake product UI, and never show a feature that doesn't ship.

**Keep it moving.** In a fast film something should change about every second. In a walkthrough, motion comes from camera moves and the UI responding, not from cuts.

**Structure that works:**
- short benefit cards as chapter titles ("Works in any app", "Picks up where you left off")
- one deep demo, then a quick montage of breadth
- a bridge from what people already know ("already writes your notes; now it types for you")
- real user posts or press as footage, only if they're real and the user has the right to use them
- an optional physical anchor shot (the device on a desk, a hand sketching)

**End** on the tagline and logo. For a product people don't know yet, add an availability line or the URL on screen.

**Avoid:**
- a talking head or voiceover explaining what the UI should show
- bullet-list feature slides
- benchmark charts in the video
- several products in one film
- availability you can't back up

**"Make it like X's launch."** Borrow the structure, pacing, type treatment, and camera language. Don't copy their marks, music, footage, voice, or anything that could pass as that company's own release. Study the reference first: pull frames at each cut into a contact sheet, note the runtime, count the cuts, and check whether there's any speech, then write down what to borrow as rules rather than shots, each with how to make it, how to check it, and what stays free to change. Check the finished cut against every rule. [Video and audio](video-and-audio.md) covers the tools.

## 4. Make it in rounds the user can steer

1. **Concepts.** Write two or three one-paragraph concepts (format, hook, the task shown, the ending). Let the user pick one, or blend.
2. **Shot list.** Lay out a table of time, on-screen text, footage source (real capture, rebuilt UI, generated mood shot), and audio. Get one yes.
3. **Rough cut.** Render a low-resolution full-length version with placeholder music. Look at frames from every cut yourself before showing it, and compare them side by side with the references.
4. **Final**, plus the cuts each channel needs, run through the checks in [video and audio](video-and-audio.md) §5.

Save the method beside the outputs (concept, shot list, prompts, tool versions, voice and music sources) so a later fix re-renders the same film instead of a new one.

## 5. Launch day

- **When:** pick the time from where the audience is. Coordinate the post, page, and write-up so every link already works when the post goes live. Click every link in the drafts first.
- **Who posts:** by default the user posts from their own account. An agent posts only with an explicit go, naming the account.
- **Replies:** a few ready answers for the likely questions (price, platforms, "when Windows?"), plus the stills and loops from §2.
- **What to watch:** two or three numbers tied to the one action (link clicks, sign-ups or installs, waitlist joins), checked the next day. Report them plainly, and don't promise view counts.

If the user wants ongoing reach rather than a single moment, hand off to the discoverability point in [open-ended builds](open-ended-builds.md) §4 and the platform's own docs.

To check whether AI assistants recommend the product, collect 20 to 25 questions buyers actually ask (from sales calls, support tickets and forums), grouped by persona, budget and question type (best X, X vs Y, alternatives, price). Run them on several assistants, in their consumer apps as well as the API, and record mentions, citations and actual recommendations separately, with position against each competitor. Keep branded questions out of that score, but check their answers for wrong prices or features and trace each wrong claim to the page it came from. Save every cited URL to see which sources shape the answers, fix the gaps costing customers first, and rerun the same set after shipping. Put the message on the pages assistants already cite before writing new ones, and treat a markdown copy of key pages as an experiment to run, not a rule.
