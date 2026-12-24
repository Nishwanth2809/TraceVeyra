# Prototype audit — Phase 1

Audit date: 2026-12-24. Scope: all nine original workspace files. No application source changed during this audit. Runtime checks use the existing system packages, not a freshly installed reproduction of `requirements.txt`.

## Verdict

Preserve this as a useful local teaching baseline. It demonstrates actual loopback HTTP calls, anomaly scoring, missing-evidence masks, abstention, SQLite history, replay and CSV export. It does not yet implement independent microservices, OpenTelemetry, a dependency graph, production monitoring or a validated reliability-aware RCA method.

## Executed verification

- `python -m unittest -v`: **4/4 passed**, 4.184 seconds. This executes Node HTTP simulation and Isolation Forest training. Timing remains nondeterministic.
- FastAPI TestClient with a separate temporary SQLite database: `/`, `/docs`, `/openapi.json`, `/api/history` returned 200; invalid scenario returned 422; foreign Host and Origin returned 403; unknown replay returned 404.
- POST each of Healthy, Activation, Payments and Checkout in full mode returned 200 and the expected adaptive label for this run.
- Status-only replay returned Healthy for Healthy, Inconclusive for Activation/Payments, and Checkout for Checkout. Checkout faults short-circuit downstream calls, leaving a single observed failed service; this explains why that case does not abstain.
- CSV returned 200, `text/csv`, and 13 lines for four incidents × three masks plus a header.
- The initial API script finished endpoint assertions but exited 1 while cleaning its temporary directory: Windows reported an open SQLite file handle. This is a resource-lifecycle finding, not a failed HTTP assertion. A repeat with explicit garbage collection is recorded separately below.

Observed environment for these checks: Python 3.11.9, Node 20.19.6, FastAPI 0.136.1, scikit-learn 1.8.0, httpx 0.28.1. The README recommends Python 3.12 and Node 22/24, and requirements pin FastAPI 0.141.1; therefore this is compatibility evidence for the installed environment, not proof that the declared clean setup works. No package installation was performed by this audit.

## Findings and priorities

| Priority | Evidence | Finding and consequence | Recommended next action |
|---|---|---|---|
| Research critical | `engine.py:28–30`, README scope | Adaptive scores divide fixed scores by a constant shared by every service under each global mask. Apart from rounding ties, ranking cannot change; only threshold and margin decisions change. | Retain as a normalization baseline. Introduce measured per-service/per-modality quality and tune each comparator fairly on validation incidents. Do not claim ranking improvement or novelty from this prototype. |
| Research critical | `engine.py:38–41` | Any set of observed spans with no 5xx is called Healthy, even if logs/delay are anomalous. An empty span list also becomes Healthy. Missing telemetry is not distinguished from no failure. | Add explicit evidence sufficiency and completeness contracts; cover empty input, absent services, stale observations and anomalous-success cases. |
| High | `app.py:24`, `services.mjs:15` | Models retrain from 33 post-warmup healthy requests on every startup; random delays and scheduler effects are unseeded. No model/config/artifact identifiers are saved. | Freeze training data/model artifacts and save version, seeds, environment and mask configuration for every research run. |
| High | `app.py:73`, `app.py:83` | Replay/export use the current model, so restarting can change the diagnosis of unchanged evidence. | Store original diagnosis and artifact IDs; explicitly distinguish original replay from deliberate reanalysis. |
| High | `app.py:22`, `app.py:56`, `app.py:64`, `app.py:69`, `app.py:80` | SQLite connection context managers control transactions but do not explicitly close connections. Temporary DB cleanup hit WinError 32 in an executed API check. | Use explicit closing or a managed database session lifecycle before expanding persistence. |
| High | `services.mjs:8`, `services.mjs:29–38` | Three servers share one process/global mutable request state. Each experiment creates then destroys them. There is no isolation, persistent traffic, discovery, concurrent workload or real resource/network fault. | Keep this harness; build independent long-lived demo processes in a later phase. Do not add concurrent traffic to the shared-state harness. |
| High | `services.mjs:45–48` | Own time is parent elapsed time minus child elapsed times, relying on sequential calls and the parent being the last span. This is unsuitable for parallel/overlapping spans and includes network/transport overhead in the remainder. | Use parent/child span IDs and interval-union accounting where required; preserve raw timestamps. |
| Medium | `engine.py:5`, `engine.py:11`, `engine.py:19` | Fixed service names, no unknown-service handling, no missing/empty training validation, and no schema validation at the engine boundary. | Define typed normalized telemetry with explicit unavailable values and bounded fields. |
| Medium | `engine.py:23`, `engine.py:28`, `engine.py:40` | Binary one-feature detector, fixed 2× median gate and manually chosen 0.70/0.10 thresholds. No temporal modeling, learned reliability, graph propagation, calibration or deployment context. | Compare simple statistical baselines first; choose thresholds only on validation data. Scores are not probabilities, as the UI correctly states. |
| Medium | `app.py:16–18`, `app.py:24` | Subprocess failure/timeout is not translated into a useful API error; startup training blocks the event loop. A failure prevents readiness. | Add startup readiness, structured logging, bounded error translation and a separate training lifecycle. |
| Medium | `app.py:12`, `app.py:52` | The lock only coordinates one Python process. Multiworker deployment can run simultaneous trials and contend for SQLite. | Keep single-worker local mode; revisit concurrency and queueing before scaling. |
| Medium | `app.py:79–84` | Export contains prediction labels and injected scenario but lacks timestamps, scores, model identity, quality masks and latency. | Add an evaluation record schema and separate ground-truth access from diagnostic inputs. |
| Medium | `requirements.txt`, `start.cmd` | Three direct pins are not a full dependency lock; startup installs packages every time and can fall back to an unspecified Python version. No Node engine declaration. | Create a reproducible locked environment only after selecting the supported runtime. |
| Medium | `test_lab.py:1–27` | Four tests cover happy demo cases, one mask and one abstention case. They do not assess generalization or research accuracy. | Add meaningful schema, evidence sufficiency, replay determinism and API tests as those contracts are implemented. |
| Deployment boundary | `app.py:29–36`, `app.py:89` | Loopback binding and Host/Origin filtering are useful local protections, not authentication. No accounts, authorization, TLS or tenant boundaries. | Keep local-only. Design authentication and project isolation before any authorized public deployment. |

## Existing strengths

- Fault target metadata stays in the simulation harness; `Engine.rank` receives spans and a mask rather than injected labels. `app.py` stores labels for export. This is a good starting separation, but future experiment orchestration must preserve it.
- SQL lookups use parameter binding. Subprocess execution uses an argument list, not a shell. UI rendering uses `textContent` rather than HTML insertion.
- Simulation endpoints bind to loopback and use ephemeral ports. No real payments or external application fault injection occur.
- Request models constrain scenarios and masks, the server exposes OpenAPI, and concurrent local experiments receive 409.
- The UI explicitly labels charges as mock, explains own time, and says scores are evidence rather than probabilities.

## Unimplemented or unverified

No held-out benchmark, accuracy claim, performance/load evaluation, fault-isolation generalization, real telemetry collection, accessibility assessment or browser visual result is established by these checks. There is one implemented HTML page, not the twelve planned product pages. The parent audit may record separate browser results. The literature survey and novelty assessment belong to Phase 2; no citations or experimental results are invented here.

## Phase 1 acceptance and learning

Phase 1 establishes what exists and its constraints; it does not certify production readiness. Preserve the baseline, record current behavior, then agree the architecture before implementation.

Useful viva questions: Why does normalization under a shared mask preserve ordering? Why is a score not a calibrated probability? How does absent evidence differ from a healthy service? Why must incidents, rather than adjacent telemetry rows, define evaluation splits? Why does a SQLite transaction context manager differ from a connection lifecycle manager?

Repeat result: API run/replay/export with explicit garbage collection before temporary-directory cleanup completed successfully (exit 0). This confirms deferred SQLite connection disposal as the initial cleanup trigger; application connection lifecycle still needs explicit management.
