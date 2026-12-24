# Academic deliverables register

Team: Socratic. Degree: B.Tech CSE (AI & ML). Full academic title is in PROJECT_PLAN.md. Deliverables below are planned and must not be presented as completed research.

| Deliverable | Current evidence / next step |
|---|---|
| SRS | Initial scope below; expand and review acceptance criteria in Phase 3 |
| Architecture, ER, data-flow, sequence/use-case views | Proposed diagrams in docs/architecture/DIAGRAMS.md; validate against implementation later |
| Module descriptions | Ten modules in user brief; implementation boundaries in ARCHITECTURE.md |
| API and deployment documentation | Current API/local limitations documented; future backend pending |
| Literature review and research methodology | Initial 20-paper matrix and planning protocol delivered; targeted extraction/gap verification and experiments pending |
| Experiment reports | Not run; no accuracy or novelty claim |
| Academic report, paper and slides | Pending actual implementation/evaluation; use document/presentation skills when authored |

Initial SRS: the MVP shall ingest bounded correlated demo telemetry, preserve raw provenance and missingness, construct a trace-derived graph with coverage, rank probable services with evidence and abstention, store model/config identity for replay, and expose an investigation workflow. Fault injection shall target only isolated demo services; labels shall be evaluator-only. Actual telemetry and clearly labeled fixtures must be distinguishable. Nonfunctional criteria include local startup, typed/validated APIs, retention controls, secret redaction, accessible critical workflows, repeatable tests and reproducible incident-level evaluation. Measurable capacity and latency targets must be selected after a baseline measurement, not invented now.

Phase 0/1 learning: a span records an operation's duration and context; the starter uses custom records rather than OTel. Isolation Forest separates sparse feature regions with randomized trees; here it sees only healthy service own-time, and a binary outlier flag is gated by twice the median. Handwritten evidence weights are explanatory contributions, not probabilities or causal proof. A missing service's evidence cannot establish health. Industry analogues are incident triage, SRE diagnosis and deployment regression investigation.

Viva prompts: explain root cause versus propagated symptoms; derive why shared-mask normalization preserves ordering; distinguish missingness from zero; explain incident-level leakage and fair threshold tuning; justify a modular backend and separate demo processes; explain abstention and calibration; explain why startup retraining breaks historical replay.
