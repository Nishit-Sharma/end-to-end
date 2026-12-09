# Strategy, specifications, data operations, and operational triage

Use for product discovery/office hours, PRDs and technical specs, architecture decisions, database migrations and recovery, deployment/incident operations, or inbox/meeting/backlog triage.

## 1. Product discovery, strategy, and specifications

Adapt posture to the user's actual goal: **startup/commercial** work gets rigorous demand scrutiny; **builder/learning/hackathon/OSS** work gets focused creative leverage without unnecessary business interrogation.

- **Specificity over slogans:** Push past vague personas ("everyone," "enterprises") to a concrete user, painful status quo, and reason to switch. Separate **fast-changing layers** (context windows, benchmark scores, cost/token) from **slow-changing moats** (human workflows, UX craft, distribution, integrations, fast CI/verification loops) — build durable value on the slow-changing layer rather than thin patches the next model release obsoletes. Remember **interest is not demand** (waitlists and polite praise are weaker than real usage, time, or payment). Before large spend or buildout, define the **cheapest real-world validation test** (pre-order, paid pilot, landing page with price, or thin clickable slice) with an explicit pass/fail bar written in advance.
- **Explicit scope posture on plan reviews:** State and hold the user's chosen posture — **Scope Expansion** (10× better options presented individually for opt-in), **Selective Expansion** (solid baseline + opt-in upgrades), **Hold Scope** (bulletproof the agreed scope), or **Scope Reduction** (ruthless minimum viable cut). Never silently expand or shrink scope.
- **Executable specs and PRDs:** Include: (1) concise Problem Statement, (2) 3–5 measurable Goals, (3) explicit **Non-Goals** with rationale, (4) concrete user journeys, (5) **every shadow/failure path** (empty/nil input, upstream error, stale state, concurrent action — every error named with what triggers it and what the user sees), (6) observability/metrics, and (7) written deferrals.
- **Active domain modeling and multi-session maps:** When terms conflict with code or stay overloaded ("account" vs "user" vs "tenant"), sharpen canonical definitions inline (`GLOSSARY.md`) and capture consequential technical tradeoffs in short **ADRs** (context, decision, alternatives rejected, consequences). For initiatives too large for one session, chart a **decision map** of open decision tickets and resolve blocking choices one at a time before execution.
- **Multi-lens document review:** Judge plans/specs by whether they guide correct execution, not length. Check consistency against actual repo facts and settled decisions; fix proven errors within authority and surface only consequential open choices.

## 2. Databases, safe migrations, and operational reliability

- **Query and schema discipline:** Choose keys, constraints, and composite indexes from real query access patterns. Diagnose slow queries with execution plans (`EXPLAIN ANALYZE` or equivalent), watch lock acquisition and table rewrites on live tables, and separate OLTP paths from heavy analytical scans.
- **Zero-downtime, rehearsed migrations:** Use **expand → backfill → verify → contract**: add nullable/optional fields or dual-write first, run batched resumable backfills, verify data conformance, switch readers, then tighten/drop old columns. Rehearse schema + backfill on a **snapshot-seeded preview or throwaway copy** before production.
- **Restore drills beat assumed backups:** Every backup strategy has two halves — taking the snapshot and **proving recovery**. Restore a real snapshot into a disposable environment and assert non-zero expected row counts and sample record integrity.
- **Pre-deploy checklists and rollback triggers:** Before shipping risky releases, verify green CI, reviewed diff, rehearsed migrations, feature-flag states, rollback steps, and **explicit numeric rollback triggers** (error rate, latency, failed critical flow) decided *before* deploy.
- **Incident response and runbooks:**
  - *Incident flow:* **Triage** (severity + blast radius + owner) → **Communicate** (fact-based internal/external updates, no speculation) → **Mitigate first** (rollback, flag off, shed load — restore service before deep root-causing) → **Blameless postmortem** (exact timeline, 5-whys root cause, concrete preventive actions with owners).
  - *Runbooks:* Write painfully specific commands, prerequisites, expected output, exact "if it fails" branches, verification checks, rollback steps, and escalation paths.

## 3. Triage, synthesis, and operational communications

Use for inbox sweeps, meeting notes, status/stakeholder updates, vendor reviews, contract checks, or rubric-based candidate/lead screening.

1. **Extract from primary records only:** Pull commitments, owners, deadlines, blockers, metrics, and quotes directly from the supplied emails, transcripts, trackers, or documents — never invent activity, dates, or criteria.
2. **Score strictly against stated rubrics:** Rank items using explicit criteria (impact, urgency, risk, fit) and separate observed facts from inferred priorities.
3. **Output decision-ready summaries:** Group into clear buckets (needs decision now, blocked/at risk, drafted/waiting, handled) with exact next actions and owners. When requesting review, decisions, or help from busy stakeholders, be direct: lead with the exact ask, minimal context, and concrete options. Keep outgoing messages, tickets, calendar invites, and tracker writes as drafts until explicitly authorized to send.
