# Usage-accounting bugs

Treat screenshot totals and tracker summaries as unverified claims until their semantics are checked. Verify the year, timezone, inclusive boundaries, account/project/client scope, raw units, and formatting before comparing them. Read the source schema and fixtures; a large number might represent cumulative snapshots, overlapping feeds, or another unit.

Trace actual local ingestion to aggregation and display, including whether each client source is discovered. Separate per-event deltas from cumulative counters; detect resets, duplicates, overlapping sources, and stable identity/provenance. Make replay/reimport idempotent. Use local/redacted evidence; credentials and account APIs follow [Permissions](compatibility.md#permissions).

Acceptance should cover a known fixture with literal expected totals, date boundaries/timezones, duplicate replay, cumulative-to-delta handling, overlapping-source policy, and unchanged prior clients. Preserve existing valid data. A fixture repair does not prove historical account reconciliation or desktop ingestion until those real paths are exercised.

If recovered JSON lacks model/cache fields, represent the missing breakdown as unknown. Preserve provenance and available totals, and leave historical model mix, cache usage and cost unknown rather than inferring them from current pricing. Report which totals are measured, derived under stated rules, or still unreconciled. Only change a displayed historical total after the source semantics and reconciliation justify it.

## A concrete reconciliation fixture

If one source emits cumulative token counts of 120, 170, and 200 within the same counter epoch, its contributions are 120, 50, and 30, totaling 200; summing the snapshots produces the wrong 490. Replaying the same event IDs must still total 200. If the counter resets to 10, use an explicit epoch/session boundary or the source's documented reset rule; a decrease alone can also indicate out-of-order delivery, so a negative delta is not by itself a new session.

Keep identity separate from amount: two legitimate events can have the same count, and the same event can arrive through two clients. Define deduplication using stable upstream identity/provenance, or state the unavoidable ambiguity. Test late arrivals and event ordering against the aggregation rule.

For “today,” construct the requested local day's start and next day's start, convert each boundary to the storage time zone, and use a half-open interval. Daylight-saving changes can make a local day shorter or longer than 24 hours. Test a timestamp just before each boundary, exactly at it, and just after it. Distinguish event time from ingestion time. Cost derived from usage requires the applicable historical rate and units; a current price multiplied by a guessed model mix is not a reconciled historical charge.
