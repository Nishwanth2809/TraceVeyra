# Current API

The current local-only API is unversioned; `/api/v1` is proposed for the future backend. FastAPI exposes `/docs` and `/openapi.json`. Start with `python app.py` using an environment containing the starter dependencies and Node on PATH.

| Method/path | Behavior |
|---|---|
| GET / | Serves the one existing incident-lab HTML page |
| POST /api/run | Runs a new disposable simulation and stores evidence; body has scenario Healthy/Checkout/Payments/Activation and mode full/nolog/status |
| POST /api/ingest | Draft added in d99679f: stamps server time, but discards signal fields, returns inconsistent ID and mixes incompatible telemetry rows into incidents; review required |
| GET /api/history | Last 20 stored request IDs |
| GET /api/replay/{key}?mode=full | Reanalyzes evidence using the current startup model; not a frozen historical prediction |
| GET /api/export.csv | Reanalyzes all stored incidents in three modes, including evaluation-only injected labels |

Original API validation returns 422, unavailable replay 404, concurrent run 409 and disallowed Host/Origin 403. These filters are local restrictions, not project authorization. Simulator timeouts and subprocess failures lack structured API translation. A draft ingestion endpoint now exists, with confirmed correctness/validation defects: after ingestion, replay of the actual stored telemetry row and CSV export returned 500 in isolated checks. The returned ingestion ID did not match the stored ID. No verified real monitoring, accounts or deployment endpoints exist. See [ingestion review](../testing/INGESTION_REVIEW_2026-12-24.md); successful original smoke checks do not cover this route.
