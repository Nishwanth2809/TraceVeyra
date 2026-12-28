# Repository and ingestion review — 2026-12-24

Reviewed before continuing development, after the user reported work done with Claude. Attribution is based on the user's report; Git proves the changes, not which assistant authored them. Application code was not edited during this review. All write probes used a temporary database; the existing incidents.sqlite3 was not used or modified.

## What changed

The folder is now a local Git repository on master. The working tree was clean at the start of review. Commits: ad3a290 (initial tracked baseline, 2026-12-24 16:16 +05:30) and d99679f (bounded ingestion with trusted arrival timestamps, 16:33 +05:30). No Git remote is configured. The latter changes only app.py: 45 insertions and one deletion. It adds IngestRecord and POST /api/ingest. No new tests, migrations, learning records or documentation accompany that commit. .claude/settings.local.json and incidents.sqlite3 are ignored; local settings contents were not needed for this review.

Positive: the handler assigns ingested_at using the server clock rather than trusting a supplied timestamp. Existing loopback request restrictions remain. The original simulator, ranking engine and separate telemetry/research modules are preserved.

## Findings

| Priority | Evidence | Behavior / consequence | Repair direction, after learner exercise review |
|---|---|---|---|
| High | app.py:92 | Persisted JSON contains only project_id, service_name, event_time, ingested_at and source. A submitted log's severity/body and all metric/span fields are discarded. | Validate one explicit signal type and preserve its complete normalized payload. Reuse the existing domain constraints. |
| High | app.py:102 and app.py:104 | time_ns is called separately for the inserted ID and returned ID. In the executed case they differed; returned ID replay was 404. | Generate one stable ID and use it for storage and response. Test round-trip identity. |
| High | app.py:101, app.py:45, app.py:112, app.py:120 | Telemetry is inserted into incidents, whose replay/export require id, charges, access and spans inside evidence. Replaying the actual stored ingestion row returned 500; CSV export after ingestion returned 500. History also includes incompatible rows. | Separate telemetry storage from simulated incident records; add migration/schema and mixed-workflow regressions. Do not change or purge existing history silently. |
| High | app.py:65–80 | No signal discriminator or type-specific required fields; empty IDs and timezone-naive event time accepted. Booleans coerce to metric floats and undeclared fields are silently ignored. | Strict transport schemas, bounded strings, aware timestamps, finite numeric validation, explicit unknown-field policy and domain-model conversion. |
| Medium | app.py:84–89 | Docstring claims bounded/stale handling, but no max_age, cutoff, evidence_state, request-size bound or string-length bound is implemented. | Define actual limits, arrival-time semantics and as-of policy. Do not equate timestamp generation with full bounded ingestion. |
| Medium | app.py:69, app.py:98 | source is client-declared; the endpoint does not validate provenance or project authorization. Server stamp occurs when the handler runs, after parsing, rather than at transport receipt. | State this timestamp precisely; enforce server provenance/auth at the relevant future boundary. Keep local-only scope meanwhile. |
| Medium | tests/ and scripts/audit_api.py | Existing tests/smoke never call /api/ingest, so their success does not cover the new feature. SQLite connection-lifecycle and startup retraining issues remain inherited. | Add meaningful ingestion and mixed-history checks when implementing the reviewed repair. |

## Executed probes

FastAPI TestClient with raise_server_exceptions=False and an isolated temporary SQLite database:

| Probe | Result |
|---|---|
| Submit structured ERROR log with a caller-supplied old ingested_at | 200; server timestamp used; body/severity absent from stored JSON |
| Compare returned ID with stored ID | Different |
| Replay returned ID | 404 |
| Replay actual stored ID | 500 |
| CSV export after ingested row | 500 |
| Submit empty project/service, naive datetime, no signal-specific content | 200 |
| Submit boolean metric value and undeclared injected_root_cause field | 200; extra field ignored by input model |

The undeclared label is not proven persisted or passed to ranking; the finding is permissive input acceptance, not a demonstrated label leak. The server-time check establishes the caller timestamp was not used, not end-to-end trusted provenance. No load, browser or public-deployment check was performed.

Baseline verification still passes: python -m unittest -v, 32 tests in 4.140s; python scripts/audit_api.py, original scenario/replay/export/filter assertions passed. This smoke uses only simulator incidents and therefore does not contradict the reproduced export failure after ingestion.

## What to do next

First complete Day 1 knowledge assessment and explain the existing request-to-storage-to-ranking flow. Then design the ingestion repair as a learning task: teach discriminated schemas and table boundaries, demonstrate a tiny unrelated example, let the user write an independent validation/storage sketch and tests, review it, then integrate a small repair. Do not add OTel services, imputation or a dashboard onto a lossy ingestion boundary. No rollback or wholesale rewrite is recommended.

The consolidated development/learning roadmaps track this work under T02 (contract reasoning) and T03 (validated ingestion/persistence), with the defect review required before dependent telemetry integration. Existing code is an implemented draft, not a verified completed ingestion feature or evidence of learner mastery.
