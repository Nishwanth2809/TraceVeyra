# Current API

The current local-only API is unversioned; `/api/v1` is proposed for the future backend. FastAPI exposes `/docs` and `/openapi.json`. Start with `python app.py` using an environment containing the starter dependencies and Node on PATH.

| Method/path | Behavior |
|---|---|
| GET / | Serves the one existing incident-lab HTML page |
| POST /api/run | Runs a new disposable simulation and stores evidence; body has scenario Healthy/Checkout/Payments/Activation and mode full/nolog/status |
| GET /api/history | Last 20 stored request IDs |
| GET /api/replay/{key}?mode=full | Reanalyzes evidence using the current startup model; not a frozen historical prediction |
| GET /api/export.csv | Reanalyzes all stored incidents in three modes, including evaluation-only injected labels |

Validation returns 422, unavailable replay 404, concurrent run 409 and disallowed Host/Origin 403. These filters are local restrictions, not project authorization. Simulator timeouts and subprocess failures lack structured API translation. No ingestion, real monitoring, accounts or deployment endpoints exist.
