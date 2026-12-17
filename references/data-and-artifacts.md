# Quantitative analysis, data visualization, and formatted deliverables

Use for financial or quantitative modeling, metrics/experiment analysis, charts and technical diagrams, and formatted document artifacts (PDFs, decks, spreadsheets, reports).

## 1. Quantitative models, metrics, and experiments

- **Formula-driven models:** In spreadsheets or computational models, separate an explicit **Assumptions / Drivers** input section from calculated schedules and outputs. Drive every derived total, ratio, and projection from live formulas (never hardcoded calculated numbers). Verify totals reconcile across tabs/statements and flag any one-time items that distort historical baselines.
- **Scenarios and sensitivity:** For forecasts, valuations, or business decisions, anchor to the current observed baseline, define explicit **Base / Bull / Bear** cases (each tied to named operational drivers, not arbitrary percentages), and include a sensitivity table over the two highest-leverage assumptions.
- **Metrics reviews:** Organize around a **North Star → L1 health indicators → L2 diagnostic drivers** hierarchy. Report current value, prior period, delta, rate of change, target, and anomalies in a scannable scorecard. Check cohort/segment splits before attributing an aggregate move to one cause.
- **Experiments and A/B tests:** Pre-specify the primary metric, guardrails, minimum detectable effect, and sample size/duration. Do not call early winners from peeking at underpowered p-values; report effect size, confidence/credible intervals, sample sizes, and known confounds alongside statistical significance.

## 2. Data visualization and technical diagrams

Write the **insight title as a testable claim** before sketching.

- **Chart selection and visual honesty:** Choose the simplest encoding that makes the primary comparison easiest to read (position on a common scale beats angles, areas, and 3D). Label units, periods, baselines, and sample sizes (`n = ...`). Use honest axes (zero baseline for bar charts; explicit break or delta framing when zooming continuous lines).
- **Show uncertainty and variability:** When a decision depends on spread, estimation, sampling, or missingness, encode distributions, intervals, or error bands explicitly rather than hiding variation behind averages or smoothed curves.
- **Accessibility and self-explanation:** The main comparison must read without a wall of explanatory prose or hover-only tooltips. Pair color with direct labels, shape, pattern, or line style; verify contrast; provide a concise text takeaway or underlying table for screen readers and static exports.
- **Technical and architecture diagrams (UML, C4, ERD, state, sequence, flow):** Enforce **one primary question and one abstraction level per diagram**. Use formal UML only when notation precision or interchange matters; otherwise prefer C4, ERD, sequence, state-machine, or clean flowcharts. Minimize edge crossings and overlapping labels, verify legibility on both desktop and narrow widths, test rendered output rather than trusting source syntax alone, and verify statecharts/architecture diagrams against the actual code or formal spec so diagrams stay truthful rather than decorative.
- **Visual walkthroughs:** for non-trivial architecture or UX changes, prefer concrete visual evidence (an architecture or flow diagram showing what changed, plus an end-to-end screen recording or rendered walkthrough) over a text-only summary.

## 3. Formatted deliverables (PDFs, decks, reports, spreadsheets)

Build meaningful charts and diagrams as durable, high-resolution assets first, then compose them into the deliverable so the document reads as a sequence of **claims supported by figures**, not a raw screenshot dump.

- **Structure for executive scanning:** Lead with a crisp top-line summary and decision/takeaway, followed by scannable tables/figures, explicit methodology/assumptions, and open risks or gaps. Cite material external numbers with primary sources and dates.
- **Visual and mechanical QA:** Verify the rendered output of every generated PDF, presentation, Word document, or workbook before delivering it:
  - **PDFs / slides / docs:** render pages/slides to images (for example via `pdftoppm` or browser print preview) and inspect for overflow, orphan headings, clipped charts/tables, awkward page breaks, and broken fonts.
  - **Spreadsheets:** verify formulas evaluate cleanly with zero `#REF!`, `#DIV/0!`, `#VALUE!`, or `#NAME?` errors, consistent number/currency precision, and readable column widths.
- **Fixing the user's own file:** save the result as a new copy beside the original, list each changed cell or section and what was wrong in plain words, and ask before replacing the original. When formulas cannot be recalculated here, say so and name what to check when the user opens it.
