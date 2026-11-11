# Usage-accounting bugs

Treat screenshot totals and tracker summaries as unverified claims until their semantics are checked. Verify the year, timezone, inclusive boundaries, account/project/client scope, raw units, and formatting before comparing them. Read the source schema and fixtures; a large number might represent cumulative snapshots, overlapping feeds, or another unit.

Trace actual local ingestion to aggregation and display, including whether each authorized client source is discovered. Separate per-event deltas from cumulative counters; detect resets, duplicates, overlapping sources, and stable identity/provenance. Make replay/reimport idempotent. Use authorized local/redacted evidence; credentials and account APIs require their own authority.

Acceptance should cover a known fixture with literal expected totals, date boundaries/timezones, duplicate replay, cumulative-to-delta handling, overlapping-source policy, and unchanged prior clients. Preserve existing valid data. A fixture repair does not prove historical account reconciliation or desktop ingestion until those real paths are exercised.

If recovered JSON lacks model/cache fields, represent the missing breakdown as unknown. Preserve provenance and available totals; do not infer historical model mix, cache usage, or cost from current pricing. Report which totals are measured, derived under stated rules, or still unreconciled. Only change a displayed historical total after the source semantics and reconciliation justify it.
