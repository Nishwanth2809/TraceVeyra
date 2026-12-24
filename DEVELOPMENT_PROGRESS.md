# Development progress

## 2026-12-24 — Lesson 1 and first Phase 3 telemetry contract

User requested fundamentals of logs/metrics/traces and a step-by-step next component. Added docs/learning/01-logs-metrics-traces.md and recorded the learning-first preference in AGENTS.md.

Implemented traceveyra/telemetry/models.py: immutable validated common observation fields, structured logs, scalar gauge points, completed spans, UTC-aware times and an explicit as-of evidence-state policy. No fault-label field; no inference that missing means healthy. Span event_time explicitly means completion/end time. Added a deterministic, labeled teaching-fixture CLI in traceveyra/telemetry/lesson.py. Starter application and engine remain unchanged; these models are not yet wired to ingestion or OTLP.

Verification: `python -m unittest -v` passed 32 tests in 3.210s, including 11 new telemetry checks; the 11 also passed in the stdlib-only .venv-research environment. Ran teaching CLI at default/120/1 seconds and observed fresh/stale/not_yet_ingested respectively, with absent log always missing. Independent review identified extreme timestamp UTC-conversion overflow; fixed it with a TelemetryError and regression test. Checks cover invalid data, legitimate zero gauge, timestamps, IDs, duration and explicit label-field rejection. No real telemetry or benchmark measurements produced.

Limitations: source/ingestion time are caller declarations until a trusted backend stamps them; arbitrary text can still encode labels; local span validation does not validate a graph; metrics support scalar gauges only; raw JSON/OTLP parsing, ingestion API, redaction, persistence and window completeness remain future work. Existing starter defects and browser/environment limitations remain recorded above/below.

Next teaching component: bounded ingestion validation and trusted arrival stamping, followed by independent demo/OTel instrumentation. Continue remaining research source follow-ups alongside implementation. Suggested commit after a repository exists: `feat(telemetry): add normalized records and first observability lesson`.

## 2026-12-24 — Phase 2 initial review and executable research plan

Authorization: the user requested continued implementation, testing and documentation after the audit handoff. Updated AGENTS.md to reflect that continuation; no publication, cloud deployment or account connection performed. Git status still reports this folder is not a repository. Starter app/engine/HTML/Node source and existing requirements remain unchanged.

Delivered 20 distinct literature records (16 from 2022–2026, four foundations), two RCA/robustness reviews plus a deployment-context reading, a reproducible CSV matrix, dataset/resource/license assessment, and a narrowed candidate research question. Verification depth is explicit: identities and accessible primary sections were checked, but MicroRank evaluation extraction remains incomplete; a wider recent deployment-change search and an inaccessible IEEE 5G lead remain open. ARMOR/TORAI substantially overlap the broad premise. No novelty, reproduced paper result or benchmark accuracy claimed. See docs/research/RESEARCH_GAP.md.

Implemented traceveyra.research.protocol: strict bounded JSON planning CLI; incident/group/application split checks; comparator controls and common declared tuning budget; seeds; five missingness condition types; plan identity, record and independent-group counts. It rejects unknown fields and ambiguous/nonstandard JSON. It does not read telemetry, verify group labels/hash/license rights, execute algorithms or produce scores. The committed example is a clearly labeled planning fixture with a placeholder dataset digest.

Created .venv-research with Python 3.11.9 and --without-pip for dependency-free research tooling; no system package changes or downloads. This environment does not run the starter. A locked full-app environment, supported Node runtime and browser connectivity remain pending.

Verification: `python -m unittest -v` passed 21/21 (four original lab tests plus 17 protocol tests); `node --check services.mjs` passed; `python scripts/audit_api.py` passed all prior API scenarios/replay/export/validation checks. Isolated `.venv-research/Scripts/python.exe -m unittest tests.test_protocol -v` passed 17/17, and the planning CLI returned valid_plan_only with 60 planned record evaluations (zero executed experiments). `python scripts/build_literature.py --check` validated 20 unique records with all required evidence fields; regenerated LITERATURE_MATRIX.csv. Independent reviewer verified the protocol, found an uncaught oversized-integer JSON ValueError, and confirmed its fix/regression plus 984 invalid-value checks. Reviewer spot-checked ARMOR/TORAI sources and prompted more precise archive limitations. Structural bibliography validation does not verify source truth.

Concepts and execution guide: docs/research/EXPERIMENT_PROTOCOL.md covers leakage, group-level metrics, available-evidence boundaries, missingness semantics, technology alternatives and viva prompts. API/UI and benchmark execution remain separate future work. Known starter bugs (empty evidence, model replay identity and connection cleanup) are retained in the audit and not silently marked fixed.

Next: complete targeted literature follow-ups while freezing Phase 3 normalized telemetry/quality models and ingestion contracts; then implement the smallest independent demo-to-telemetry slice. Initial Phase 2 planning deliverables are complete; the full publication survey/gap and experiments are not. Suggested local commit once a repository exists: `feat(research): validate experiment plans and establish evidence-backed literature baseline`.

## 2026-12-24 — Phase 0/1 handoff

Completed: inspected all nine starter files; inventoried skill files and exposed tools; checked runtimes and local infrastructure; reviewed architecture and ML logic; ran original tests and API smoke checks; created initial planning, architecture, research protocol and onboarding documentation. Application source remains unchanged.

Phase 0 discovery is complete with explicit access limitations: exact CPU model, WSL distribution/virtualization state and some Windows specifications could not be queried. Phase 1 code and API audit is complete; browser visual/responsive verification remains blocked by loopback connection timeouts. This is an audit handoff, not full acceptance of the application or its environment reproducibility.

Evidence: `python -m unittest -v` passed 4/4 (4.213s in coordinator run); `node --check services.mjs` passed. Independent API audit exercised four scenarios, history, replay, export, OpenAPI and 422/403/404 handling. See docs/testing/PROTOTYPE_AUDIT.md and scripts/audit_api.py. TestClient is in-process and does not prove external browser access. Uvicorn reached startup readiness, but separate HTTP and browser probes timed out; no visual pass claimed.

Environment: Python 3.11.9, Node 20.19.6, npm 10.8.2, Git 2.55.0; about 15.31 GiB RAM, 16 logical CPUs and 174.65 GiB free C: space at query time. Docker CLI/Compose installed, daemon unavailable; WSL status denied. Python 3.12, psql, gh and pytest not found. Installed packages differ from requirements pins; global `pip check` reports conflicts. No packages or accounts installed/connected. No local Git metadata found; remote relationship not established.

Critical findings: shared-mask renormalization cannot change ranking except rounding ties; empty evidence returns Healthy; replay retrains after restart; SQLite connections lack explicit closing. No real OTel, graph ranking, deployment context, independent service processes or benchmark evaluation exists.

Next: user reviews proposed architecture and ten-week scope, then Phase 2 verifies 15–20 papers, datasets/licenses and novelty; Phase 3 freezes ingestion/quality/evaluation contracts before implementation. First environment task is a project-local locked environment and supported Node version. Restore Docker only when needed; native starter tests already run.

Suggested commit after a repository exists: `docs: audit prototype and establish TraceVeyra development roadmap`. No commit or remote publication performed.
