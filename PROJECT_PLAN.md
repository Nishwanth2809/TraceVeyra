# TraceVeyra ten-week plan

> Current planning authority: [AGENTS.md](AGENTS.md), [DEVELOPMENT_ROADMAP.md](DEVELOPMENT_ROADMAP.md) and [LEARNING_ROADMAP.md](LEARNING_ROADMAP.md). The paired roadmaps supersede the earlier schedule below. Start with [Day 1 assessment](docs/learning/DAY_01_ASSESSMENT.md); major integration waits for the user's independent exercise and review. The new ingestion draft is reviewed in [repository findings](docs/testing/INGESTION_REVIEW_2026-12-24.md) and must be repaired before downstream integration. The sections below retain prior scope/rationale and historical scheduling, not a competing active ten-week calendar.

Status: Phase 0/1 audit handed off; Phase 2 initial 20-paper review and experiment-plan validator delivered. A wider recent deployment-change search and some primary evaluation extraction remain open. Product implementation has not started; the research planner is an isolated incremental module. Academic title: *An Explainable AI Framework for Reliability-Aware Multimodal Telemetry Fusion and Root Cause Localization in Microservice Architectures Under Incomplete Observability*. Team Socratic: three developers. This plan treats publication acceptance as an external outcome, never a promised deliverable.

Current next tasks: finish the targeted source-verification items in docs/research/RESEARCH_GAP.md and define Phase 3 label-free telemetry, quality and as-of timestamp contracts. The current planner validates declarations; it does not run experiments. Keep closest-prior-art comparisons with ARMOR/TORAI in scope and make no novelty claim before that comparison. See DEVELOPMENT_PROGRESS.md for actual checks and remaining environment limitations.

Phase 3 learning increment: common telemetry/log/gauge/completed-span Python contracts and a record-level as-of/freshness policy are implemented with 11 tests and a runnable teaching example. Next is a bounded ingestion boundary with trusted arrival timestamps. Full OTLP interoperability, graph/window-quality contracts and persistence are not complete. Lessons live in docs/learning, beginning with 01-logs-metrics-traces.md.

## Scope and staffing

Member A owns telemetry/backend/data contracts; B owns diagnosis/research/evaluation; C owns frontend/demo experience. Rotate code review and pair on integration. Each week reserves roughly one working day for integration, documentation and defects. All three should be able to explain the end-to-end flow in a viva. Replace role labels with team names when known.

| Priority | Deliverables |
|---|---|
| Essential | Preserved starter; independent three-service demo; OTel collection; quality-aware normalization; service graph; reproducible anomaly and RCA baselines; ranked evidence with abstention; overview, graph, explorer and investigation workflow; isolated fault controls; replay with frozen model; experiment export; tests, local Compose and report |
| Advanced, time-boxed | Deployment manifests and regression comparison; research UI; additional database/network/resource faults; service-specific and correlated loss; optional observability backends; light/dark polish; full twelve-page information architecture |
| Future work | Arbitrary application SDK, enterprise authentication/billing, Kubernetes, automated rollback, deep models, multi-tenant hosted SaaS, production fault injection |

Basic deployment-context experiments remain essential to test the stated research question; automated Git provider integration is advanced. Missingness and staleness experiments are essential even if their controls initially use a CLI rather than a research UI.

## Weekly delivery gates

| Week | Phases / objective | Parallel ownership | Exit evidence |
|---|---|---|---|
| 1 | 0–3: environment, audit, literature and architecture | A environment/contracts; B verified paper matrix; C UI inventory and workflow sketches | Reproducible starter audit; 15–20 verified relevant papers where available; evidence-based gap statement; reviewed schema and MVP scope |
| 2 | 4–6: independent demo and first ingestion slice | A Collector/ingestion; B feature schema and split strategy; C independent demo services and frontend shell | A real request yields persisted correlated telemetry visible through an API; no fault labels in analysis inputs |
| 3 | 5–7: telemetry quality, baselines and graph | A normalization/retention; B statistical/Isolation Forest baselines; C overview/explorer/graph | Window quality fields and graph coverage visible; healthy and fault fixture integration checks |
| 4 | 8–9: end-to-end diagnosis MVP | A incidents/replay API; B fixed/availability baselines and abstention; C investigation and isolated controls | Inject fault, collect evidence, rank suspects, inspect explanation, replay with fixed model; insufficiency case works |
| 5 | 8,10: candidate contribution and deployment context | A local deployment manifest ingestion; B quality fusion/graph variants; C deployment timeline and accessibility | Small predeclared pilot compares candidates without test-set tuning; deployment evidence joins by service/time |
| 6 | 11,14: reproducible experiment harness | A worker CLI/artifacts; B missingness generator, baselines and leakage checks; C research view and CSV export | Frozen configurations, split manifests and seeded runs reproduce an experiment; all four loss patterns supported |
| 7 | 12–13: reliability and local deployment | A Compose/CI; B robustness and overhead measurement; C responsive browser checks | Clean environment startup; API/UI flow tests; no unlabeled fixtures; desktop/tablet/mobile critical flows checked |
| 8 | 14: held-out evaluation | A operational fixes; B frozen benchmark execution and uncertainty; C plots and report integration | Baselines/ablations, coverage versus accuracy, latency and resource reports; negative results retained |
| 9 | 15: academic deliverables | A architecture/API/deployment chapters; B paper methods/results/threats; C report/presentation/demo | Traceable citations and figures; complete draft, SRS, reproducibility appendix and viva preparation |
| 10 | 12,15: buffer, review and handoff | All: independent rerun, defects, demo rehearsal and authorship review | Tagged local release candidate, verified report, recovery procedure and submission-ready draft; public actions require user authorization |

If week 2 cannot deliver collected telemetry, defer visual polish and advanced pages. If week 4 has no stable MVP, stop adding models until the pipeline is reliable. If week 6 pilot does not support the hypothesis, report that finding and revise scope transparently rather than inventing novelty. Literature review continues through paper drafting.

## Phase acceptance and learning

| Phase | Build / rationale | How to verify and learning prompt |
|---|---|---|
| 0–1 | Verified environment and faithful prototype audit | Run original tests and API/UI checks; explain simulation versus real instrumentation and why scores are not probabilities |
| 2 | Literature matrix, datasets, grounded research gap | Verify source metadata and licenses; explain why a new combination is not automatically novel |
| 3 | Contracts, normalized schema and architecture | Review diagrams and missing-data examples; explain modular monolith versus microservices |
| 4–5 | Independent demo and OTel SDK/Collector | Follow one trace across services; explain context propagation, spans, metric aggregation and collection loss |
| 6 | Ingestion, migrations and incident API | Contract, boundary and transaction tests; explain event time, ingestion time and late data |
| 7 | Time-window features and CPU anomaly baselines | Held-out incident evaluation; explain contamination, scaling and unsupervised anomaly scores |
| 8 | Fusion, graph ranking and abstention | Ablations and incomplete-evidence cases; explain propagation versus root cause and uncertainty versus evidence absence |
| 9 | Evidence-based investigation UI | Keyboard and responsive browser checks; explain query cache, server state and accessible graph alternatives |
| 10 | Deployment context | Matched before/after windows and confounding examples; explain correlation versus causation |
| 11 | Experiment harness and optional UI | Rerun from immutable manifest; explain leakage, seed control and artifact provenance |
| 12–13 | Tests, overhead measurement and Compose/CI | Clean startup and measured load; explain backpressure, resource budgets and CI reproducibility |
| 14 | Frozen held-out experiments | Recompute metrics and uncertainty from raw outputs; explain selective accuracy and abstention trade-offs |
| 15 | Report, paper, presentation and viva | Cross-check every claim against evidence; explain limitations and external validity |

During each phase document important code paths, chosen technologies and alternatives, executed checks, industry use cases and a small set of viva questions. Detailed teaching notes belong alongside the implementation when real code exists; this plan does not claim those lessons or deliverables are complete.

## Definition of done

A feature is complete only when it works through its advertised interface, relevant checks pass, evidence and limitations are documented, and the progress log records actual outcomes. Research results require frozen splits, artifact provenance and reproducible calculations. No production-readiness, novelty or accuracy claim follows from a successful three-service demo.
