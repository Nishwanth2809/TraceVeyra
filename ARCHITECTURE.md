# TraceVeyra architecture

Current-code update (2026-12-24): commit d99679f adds a draft /api/ingest handler to the root FastAPI app. It stamps a backend time but stores only envelope fields in the simulator incident table. Isolated checks confirm data loss, inconsistent response/storage IDs and replay/export failures after ingestion. It is not a verified complete ingestion path and does not use the newer telemetry dataclasses. See [review](docs/testing/INGESTION_REVIEW_2026-12-24.md) and [current architecture lesson](docs/learning/DAY_01_ASSESSMENT.md). Proposed target diagrams below remain proposals. Incomplete-data provenance/quality requirements and learning gates are defined in AGENTS.md; do not connect downstream analysis to the lossy draft before reviewed repair.

Status: proposed target, following the Phase 0/1 audit. The existing prototype remains unchanged. Team: Socratic, three developers, ten weeks, local-first and ₹0 infrastructure budget.

## Existing prototype

`app.py` serves `index.html`, invokes `services.mjs` in a subprocess, stores incident JSON in SQLite, and calls `engine.py`. Three HTTP servers share one Node process and sequential scenario state. They are a useful isolated testbed, not independently deployed microservices. Custom span-like records are not OpenTelemetry signals. The engine learns one healthy self-duration feature per service with Isolation Forest and combines binary delay, log and status signals. No service dependency graph, real metrics collector, deployment analysis or learned reliability model exists.

## Proposed MVP

Use a modular FastAPI application for ingestion, service registry, incidents, diagnosis, deployments and experiment orchestration. Keep diagnosis as a pure Python package reusable by online APIs and offline experiments. Use a separate Next.js frontend. Only the demo workload needs independent services; splitting the analysis backend into microservices would increase operational work without a demonstrated benefit.

```mermaid
flowchart LR
  L[Local load generator] --> C[Checkout service]
  C --> P[Payments service]
  C --> A[Activation service]
  C & P & A -->|OTLP traces / logs / metrics| O[OpenTelemetry Collector]
  O -->|bounded normalized ingestion| API[FastAPI ingestion]
  API --> DB[(PostgreSQL)]
  API --> F[Window features and quality assessment]
  F --> D[Anomaly detection and diagnosis]
  D --> DB
  DB --> UIAPI[REST API and bounded WebSocket updates]
  UIAPI --> UI[Next.js dashboard]
  O -. optional debugging profile .-> V[Prometheus / Jaeger / Grafana]
  G[Local deployment manifests] --> API
  X[Isolated fault controller] --> C
  X --> T[(Evaluation-only ground truth)]
  T --> E[Offline evaluator]
  D --> E
```

The collector-to-backend adapter must explicitly declare supported OTLP protocols and signal types. Start with a tested OTLP/HTTP receiver and schema translation; do not claim arbitrary Collector JSON is interchangeable with OTLP. Use bounded batches, validation, explicit dropped-record counters and retry limits. Add optional external observability tools only after the minimal pipeline works and hardware capacity is measured.

## Evidence and diagnosis contract

Each observation carries project, service, event time, ingestion time, signal type, provenance and schema version. Preserve raw evidence separately from derived features. A missing observation is unknown, never a zero error rate. Estimate availability, freshness, sample sufficiency and schema validity per service, signal and time window. Clock skew and delayed arrival must be recorded; event-time windows need a lateness policy.

Build caller-to-callee graph edges from valid parent/child trace relationships. Store observation counts and coverage alongside edges: absence of an edge under missing tracing does not prove no dependency. Compute exclusive durations from child-interval unions when relationships support it, rather than subtracting all child times under concurrency. Keep a documented fallback for partial traces.

Begin with robust statistical baselines and the preserved fixed-weight prototype. Compare Isolation Forest and One-Class SVM only using held-out incidents. Reliability-weighted fusion and graph propagation are research candidates, not validated improvements. Restrict deployment context to information available before diagnosis; a recent deployment is supporting evidence rather than proof of cause. Return a ranked list, signal contributions, quality warnings, graph evidence, model version and an explicit abstention reason. Scores are not calibrated probabilities.

## Storage and boundaries

PostgreSQL holds project/service identities, normalized bounded-retention telemetry, windows, graph snapshots, incidents, diagnoses and deployment metadata. SQLAlchemy and Alembic manage access and schema evolution. Keep large research exports as versioned local files with content hashes and manifests, rather than duplicating them in the transactional database. SQLite remains part of the preserved prototype; migrate through explicit import tooling later.

Start without Redis, Kubernetes, a message broker, PyTorch or always-on MLflow. A synchronous diagnosis call is adequate for bounded MVP windows. Run longer experiments through a separate local worker CLI with persisted run states and idempotent run IDs. Reconsider a queue only after measuring task duration, cancellation needs and concurrency.

## Operational and safety requirements

Bind demo and management ports to loopback. Fault injection must accept only allowlisted scenarios and demo service identities, with duration limits, cleanup and a visible active-fault banner. Never provide arbitrary shell, URL or host targets. Fault labels live outside diagnosis inputs and feature stores. Redact authorization headers, cookies, user identifiers and payload secrets before persistence. Use request limits, retention limits, structured logs and environment configuration. Host-header checks in the prototype are not authentication. Authentication and project authorization are required before multiuser or public deployment; public deployment remains outside current authorization.

## Research safeguards

Split by incident and, where feasible, application or time before fitting preprocessing, tuning thresholds or choosing models. Fit healthy baselines only on designated training periods. Store frozen model artifacts, dataset hashes, commit, dependency versions, random seeds, missingness configuration and split manifests. Do not retrain during replay. Keep ground truth evaluator-only and reject labels or scenario names in diagnosis schemas.

Compare fixed weighting, availability renormalization, quality weighting, graph-only and full fusion with matched threshold tuning budgets. Report Top-1, Top-3, MRR, abstention, coverage and selective accuracy together; never count abstentions as successful diagnoses. Define precision/recall/F1 for a stated anomaly or root-cause labeling task. Measure latency and resource overhead separately. Test random, service-specific, stale and correlated loss at multiple severities and seeds, report uncertainty and failure cases. The Phase 2 literature review determines whether any proposed contribution is genuinely distinct.

See [diagrams](docs/architecture/DIAGRAMS.md), [technology trade-offs](TECH_STACK.md), [ten-week plan](PROJECT_PLAN.md), and [proposed decisions](docs/decisions/README.md).
