# Research question after the initial literature review

Status: candidate study, not an established novel method or publication claim. The initial register includes 20 distinct works with primary-source identities and explicit reading-depth notes. It deliberately includes indirect missing-modality/evaluation foundations; these do not become microservice-RCA evidence merely by appearing in the same bibliography. MicroRank evaluation extraction and a broader recent deployment-change search remain open.

## Prior art changes our claim

| Proposed element | Existing evidence | Consequence |
|---|---|---|
| Multimodal telemetry and service topology | DiagFusion and Eadro | Established design pattern, not novelty |
| Interpretable diagnosis | Nezha | Explainability alone is insufficient |
| Missing-modality fusion | ARMOR v3, including fine-grained missingness | Missing-aware fusion plus graph ranking is overlapping prior art |
| Service trace blind spots | TORAI | Service-specific trace loss is already directly evaluated |
| Anomaly-onset uncertainty | BARO | Timing robustness alone is established |
| Deployment fault attribution and rollout safety | Gandalf | Spatial/temporal correlation of changes and failures is established; rollout policy differs from service ranking |
| Rejection and uncertainty-sensitive fusion | SelectiveNet, Trusted Multi-View Classification and risk-control literature | Abstention and quality-sensitive fusion are established concepts; domain adaptation needs evidence |

The linked records provide source URLs, method/dataset/metric extraction, publication status and reviewer caveats: [RCA review](LITERATURE_RCA.md), [robustness review](LITERATURE_ROBUSTNESS.md), [deployment reading](DEPLOYMENT_LITERATURE.md), [complete CSV matrix](LITERATURE_MATRIX.csv). No result from those papers has been reproduced in TraceVeyra.

DiagFusion's deployment information describes structure. Our proposed deployment context means release/change history available before diagnosis; these concepts must not be conflated. Gandalf supplies a verified direct deployment-safety foundation, but a single reading cannot establish that release context is an open research gap.

## Candidate falsifiable study

Under controlled service-specific and correlated evidence loss and stale arrival, does a transparent per-service/per-modality quality model improve unconditional service localization or the accuracy–coverage trade-off over fixed weights and availability-only normalization, at comparable CPU cost and with the same validation budget?

Then test whether graph and deployment-change context add independent benefit, including cases where tracing removes graph edges or a recent unrelated deployment is a confounder. Quality, graph, deployment and abstention must be separate ablations. A combination that improves a handpicked demo but not held-out incidents is not a supported contribution.

Availability, freshness, sample sufficiency and validity should be observable without root-cause labels. Missingness flags from a synthetic masking tool may define the evaluator's condition, but the diagnosis must infer usable quality only from information legitimately exposed at the as-of time. Do not feed a hidden injected mask that a real operator would not possess.

This study could produce useful negative findings or a reproducible lightweight benchmark even if no new algorithm is justified. Architecture and academic title describe a goal; they are not evidence that a research contribution has already been achieved.

## Gates still open

1. Retrieve and extract MicroRank's original evaluation sections; record exact tasks and metrics.
2. Extend the targeted Gandalf reading to recent deployment regression/change-aware RCA papers before claiming novelty. Verify the unresolved 5G missing-modality lead if lawful primary access becomes available.
3. Pin data/code releases, finish license/archive review and prepare blinded incidents with documented group/time boundaries.
4. Specify the quality estimator and abstention policy before fitting; compare against closest feasible prior art, including ARMOR/TORAI, while reporting inability to reproduce a comparator rather than substituting favorable numbers.
5. Enforce a real runner's validation-only tuning, paired missingness draws and group-level uncertainty estimates. The current planner checks declarations only.

The next implementation task is Phase 3's label-free telemetry/quality contract and as-of timestamp semantics, alongside the remaining targeted source verification. No benchmark download, new RCA algorithm or result is required to accept the current planning tool.
