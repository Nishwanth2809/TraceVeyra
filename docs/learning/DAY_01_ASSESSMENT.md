# Day 1 — establish understanding before integration

Status: awaiting the user's independent answers. Previous experience is self-reported: backend/React/React Native/Node/TypeScript and basic ML. It is not an assessed score. Existing generated code and 32 passing tests do not establish learner mastery. This begins the new guided ten-week cycle; it does not erase earlier work.

## Today's plan (about 90–120 minutes)

Spend 15 minutes tracing the architecture below, 20–30 minutes answering the diagnostic questions without AI-generated answers, 25–35 minutes on the independent exercise, then a guided review and short revision. Say which references you used and mark uncertainty. Documentation is allowed after your first attempt; we will distinguish recall from researched understanding. No grading penalty for an honest 'not sure'.

## Existing architecture, as actually implemented

```mermaid
flowchart LR
  UI[index.html: browser incident lab] -->|POST /api/run| API[app.py: FastAPI]
  API -->|Node subprocess| Demo[services.mjs: three HTTP servers in one process]
  Demo -->|custom request evidence| API
  API -->|store simulator record| DB[(SQLite incidents)]
  API -->|spans plus evidence mask| ML[engine.py: Isolation Forest and weighted signals]
  ML -->|ranking or abstention| UI
  UI -->|replay / history / CSV| API
  I[POST /api/ingest: draft] --> API
  API -. incompatible telemetry rows: review required .-> DB
```

FastAPI is the HTTP boundary: it validates incoming request models and dispatches handlers. The run handler starts the Node testbed, receives JSON evidence, saves the incident and asks Engine.rank to score it. Node's Checkout calls Payments and then Activation only after successful payment. These are loopback calls in one process, not independent deployed microservices.

The engine trains a separate Isolation Forest on healthy own-time samples for each fixed service name at startup. It combines binary delay, log and HTTP-failure signals using illustrative weights. Under a shared modality mask, renormalizing weights changes thresholds/abstention but cannot meaningfully reorder services. Scores are not calibrated probabilities. Retraining on restart means historical replay is not frozen. Empty evidence is incorrectly called Healthy in the inherited engine; this is a recorded defect, not a principle to copy.

Separate modules are already present: traceveyra/telemetry/models.py defines internal log, scalar gauge and completed-span records plus timestamp quality checks; traceveyra/research/protocol.py validates experiment declarations/split groups. Neither is wired into the draft ingestion endpoint. There is no Next.js dashboard, PostgreSQL schema, live OTel pipeline, graph RCA, imputer or benchmark runner yet.

The new /api/ingest stamps a server time but loses signal fields, returns an ID different from its stored ID and writes incompatible data into the incident table. Mixed ingest/replay/export checks fail. Read the [review](../testing/INGESTION_REVIEW_2026-12-24.md) after your first architecture explanation. The next lesson will repair the boundary through your reviewed exercise; no automatic repair is integrated today.

## Diagnostic questions — answer in your own words

1. Trace one click on Run checkout through browser, API, Node, SQLite and engine. What crosses each boundary?
2. How does a TypeScript interface differ from runtime validation of HTTP JSON? Where should malformed input be rejected?
3. Payments returns 503 and Checkout returns 502. Why might both be abnormal but only one be the initiating failure? Why might Activation have no record?
4. A log occurred at 12:00:00, arrived at 12:02:00, and a diagnosis ran at 12:01:00. May that diagnosis use it? Explain event time, ingestion time and cutoff.
5. Distinguish a genuine numeric zero, an absent metric, a stale metric and an imputed metric. How should their provenance differ?
6. What do you currently understand by MCAR, MAR and MNAR? Explain any uncertainty rather than memorizing definitions. Can the observed values alone always identify the mechanism?
7. If you replace missing latency with the mean, how could you erase an anomaly? What changes when gaps occur during overload?
8. Why must training and test sets be separated by independent incident groups? Why fit imputation/scaling on training data only?
9. What are the jobs of the request schema, database schema and diagnosis engine? Why should one table not mix incompatible record shapes without a design for it?
10. What would justify trusting a root-cause ranking? Distinguish explanation, causal proof, uncertainty and abstention. Why can 32 passing tests coexist with a broken endpoint?

## Independent exercise A01 — do not edit production code

Using plain Python, write a small function in your own scratch file or paste your solution in chat:

```python
def classify_observation(value, event_time, ingested_at, cutoff, max_age):
    """Return missing, not_yet_ingested, clock_skew, stale or fresh."""
```

Inputs: value is a numeric measurement or None; timestamps are timezone-aware datetime values; max_age is a nonnegative timedelta. Reject booleans/nonfinite/non-numeric nonmissing values, naive timestamps and invalid age. Value=0 is valid. Normalize/compare times consistently. If value is None, return missing after validating the timestamp/policy inputs. For a supplied value, exclude records arriving after cutoff; then flag event_time later than arrival/cutoff; then assess age. Age equal to max_age is fresh. Do not impute values or infer service health. This is a diagnostic exercise outside the existing module; the exact integration design will be reviewed later.

Write your own tests for zero, None, a late record, a stale record, a freshness boundary, a skewed clock and one invalid value. Explain one additional edge case you chose. This is practice with independently stated requirements, not permission to copy models.py and call it independently learned. If the task feels too hard, provide pseudocode and tell us where you got stuck.

## Evaluation and next step

The mentor reviews conceptual correctness, code behavior/tests and your explanation separately. Per dimension: 0 = not attempted, 1 = substantial help needed, 2 = independent on the main case but edge gaps, 3 = independent with justified edge handling. Score each of architecture, Python/runtime validation, telemetry/time, incomplete-data reasoning and evaluation discipline only after reviewing the submitted evidence. No score is currently assigned.

For the next major ingestion feature, first reach at least 2 on its relevant prerequisites and resolve critical misconceptions (missing=zero, future-data leakage, schema validation equals health). This is a teaching rubric, not an institutional grade or proof of overall expertise. Revise the exercise after feedback, then demonstrate one small variation unaided. The other subjects remain scheduled even if Day 1 starts from fundamentals.

Reply with your numbered answers, A01 code/tests and confidence notes. Only after your submission and review do we choose the next guided integration step. Exact faculty rubric and weekly availability are still awaiting your input; do not invent them.
