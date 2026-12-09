# Visual assets: merch, print, and brand art

Use for apparel, stickers, totes, posters, packaging, brand art, and generated images meant for physical products or brand use. Web UI imagery stays in [frontend](frontend.md), and web UI redesigns use its reference gate (§4); pair with [design experiments](design-experiments.md) for reference boards.

Here the user's taste is the acceptance test. **Done** is the user picking from rendered concepts; print checks (size, DPI, transparency, ink count) come after a pick, never in place of it.

## 1. Ask the user-owned facts first

A cold start cannot discover these, and each one missed costs a full rejected round. First search past sessions, output folders, and lookbooks for designs the user already kept for this brand; designs marked kept or approved are the starting point, not examples, so open with "build on these, or start fresh?", and restate their saved method (inputs and their roles, one prompt per concept) as the plan for new work. If a found file is missing or only a placeholder, say what it can support and continue with reversible reference work while asking. Then ask the rest in one message, with a recommended default for each:

- **Brand hierarchy and marks:** which name is primary, which logo/mascot must appear, and on which pieces (default: the official logo on every piece).
- **Aesthetic lane:** two or three named examples the user likes (brands, shops, drops), and what to avoid.
- **Product set:** garment/item types and colours, and which existing designs to keep or replace.
- **Platform and target:** the print-on-demand or shop platform, the exact shop/account to write to (prefer a test shop), and whether drafts must stay private.
- **Roles:** which model or tool designs, which generates images, which reviews, if the user has preferences.

Read the platform's current upload spec and capability per product before building any pipeline or fanning out workers: which placements (front, back, sleeve, all-over), sizes and print methods each blank actually allows. Brief only placements the product supports; a design for a placement the vendor cannot print is a wasted round. If it accepts a raster at a given size, deliver that; don't build vector or print-separation steps the platform doesn't need.

## 2. Approve references before designing

Build a numbered reference board of the **same artifact class** as the deliverable (apparel product photos for apparel, sticker sheets for stickers), sourced from shops, brands and the user's saved references. Keep the class the user states; "anything that looks good" widens the brands, not the artifact class. Show the board visually and get the user's picks by number before any design work. Record approved numbers in the checkpoint.

## 3. Generate with official assets and a written method

- Use official files for brand marks (logo, mascot, wordmark); an authorized photo of the real blank or another approved reference may join them. List every input with a numbered role in the prompt.
- Write one structured prompt per concept: item, placement, approved reference numbers, required marks, palette, what to avoid.
- Render flat front/back boards per concept so the user judges the garment, not a styled scene.
- For posters and print pieces, limit the palette to 2–3 inks plus paper, with one illustrated scene, one display word group, and one information band.
- Before promising a format (transparent background, print resolution, exact size), generate one probe image and inspect it (alpha channel, pixel size). Generators often return source-size images or soft semi-transparent alpha; [compatibility](compatibility.md) covers probing a capability before committing to a route.
- Photoreal scenes that read as AI-generated get rejected as "AI slop"; prefer real or licensed photography and official art, and flag any generated scene as generated.
- Save the method (prompts, asset roles, settings) beside the outputs so a later run can reproduce what the user approved.
- **1:1 adaptations of a reference piece:** before generating, list what must carry over (effect, typeface class, placement, word count, colour count) and what must change (brand words only). Use only words from a user-approved list, and keep the brand name whole on one line. Check each output against that list side by side with the reference.

## 4. Show, pick, then produce

- **Calibrate before an unattended batch** (more than about ten pieces, overnight runs, or a worker fan-out): show the user five varied pieces and record their verdict on each in the checkpoint. Record an independent reviewer's calls on the same pieces before it sees the user's verdicts; start the batch only when at least four of five match. If they do not, give the reviewer the disagreements as examples and recalibrate on a fresh five. Without an independent reviewer, label the check as self-review and leave the batch pending. Deliver the batch as a shortlist awaiting the user's pick, with an indexed contact sheet of every candidate and verdict.
- When asked to show work, show everything produced so far, not a pre-filtered subset; the user may want a piece a reviewer rejected.
- Visual review runs in a worker that returns verdicts and contact sheets; the orchestrator opens contact sheets, not every image.
- Produce and upload only items the user named. Silence about a concept is not approval.
- **Lock approved pieces.** Once the user approves a piece, keep its file and method unchanged. When a later rule or prompt change touches the method, regenerate nothing approved; re-check each approved piece still matches what the user picked and list any that would change for the user to decide.
- Upload drafts to the named target (see the external-write invariant in [SKILL.md](../SKILL.md)), then capture the platform's own mockups for the user's final review.
