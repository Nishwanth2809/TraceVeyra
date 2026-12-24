# Research workspace — initial Phase 2 baseline

The initial review now records 20 distinct papers: 16 from 2022–2026 and four justified foundations. Verification depth and access limitations are recorded per entry. This is a targeted review, not an exhaustive systematic survey or reproduced benchmark.

- [RCA literature](LITERATURE_RCA.md) and [robustness/evaluation literature](LITERATURE_ROBUSTNESS.md)
- [Deployment-context reading](DEPLOYMENT_LITERATURE.md)
- [Complete literature matrix](LITERATURE_MATRIX.csv), generated from papers_rca.json, papers_robustness.json and papers_deployment.json using `python scripts/build_literature.py`
- [Prior-art challenge and open questions](RESEARCH_GAP.md)
- [Dataset, resource and licensing assessment](DATASETS.md)
- [Implemented planning CLI and evaluation specification](EXPERIMENT_PROTOCOL.md)

Closest prior art substantially overlaps our original broad premise. The question below remains a hypothesis; broader recent deployment-change verification, incomplete primary extractions, data adapters and actual experiments remain pending.

Research question: can reliability-aware telemetry fusion, deployment context and service dependency graphs improve root-cause localization under incomplete observability? This is a hypothesis, not an established novel contribution.

The initial audit identified these entry points, now assessed in the linked review:

- [RCAEval repository](https://github.com/phamquiluan/RCAEval): candidate benchmark and comparator implementations; inspect the selected release, licenses, modalities and answer-bearing case paths before use.
- [Microsoft OpenRCA project](https://microsoft.github.io/OpenRCA/): candidate additional evaluation resource; assess fit and resource cost rather than assuming equivalence to service-ranking datasets.
- [OpenTelemetry Collector architecture](https://opentelemetry.io/docs/collector/architecture/): implementation reference for receiver/processor/exporter pipelines, not evidence of research novelty.

Sources checked 2026-12-24. No datasets downloaded and no benchmark results produced. DiagFusion, MicroRank, BARO, multisource/graph RCA, missing-modality studies and Gandalf deployment-safety research are in the register; MicroRank evaluation extraction, newer deployment-regression work and an inaccessible 5G RCA lead remain follow-ups.

The initial 15–20-paper target is met at the identity/register level. Each record includes title, authors, year, venue/status, DOI/verified URL, method, dataset, metrics or explicit extraction limitations, relevance and verification depth. Complete outstanding primary extractions before presenting a fully verified publication survey. Preprints/author-reported acceptance remain distinguishable from accessed publisher records. A repository README alone does not verify all paper claims.

Before experiments freeze incident/application/time splits, preprocessing and threshold tuning budgets. Compare statistical, Isolation Forest, One-Class SVM where appropriate, fixed-weight, availability-normalized, quality-aware, graph and deployment ablations. Test random loss, per-service loss, staleness and correlated outages using recorded seeds/severities. Hide labels and answer-bearing paths from analysis.

Report Top-1, Top-3, MRR, defined precision/recall/F1, diagnosis latency, resource overhead, abstention and coverage. Include uncertainty and negative outcomes. Evaluate selective accuracy together with unconditional performance so abstention cannot inflate claims. Replay uses frozen data/model/config artifacts. Protocol and dataset licensing review precede any claims or publication draft.
