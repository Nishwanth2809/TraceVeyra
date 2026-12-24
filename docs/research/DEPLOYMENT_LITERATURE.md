# Targeted deployment-context review

Checked 2026-12-24. One foundational work supplies a directly relevant deployment-context reference; this is not an exhaustive survey or proof of an open gap. Full structured metadata is in [papers_deployment.json](papers_deployment.json).

**DEP-01 — Gandalf (NSDI 2020).** Opened the [official proceedings entry](https://www.usenix.org/conference/nsdi20/presentation/li) and [paper](https://www.usenix.org/system/files/nsdi20-paper-li.pdf#page=2), including algorithm, evaluation and discussion. No numerical results were reproduced. It is retained despite predating 2022 because it directly studies safe rollout diagnosis rather than generic anomaly detection.

For TraceVeyra, distinguish the question “should this rollout stop?” from “which service caused this incident?” A recent change must remain a candidate explanation: include incidents unrelated to deployments, concurrent innocent deployments and delayed effects in the evaluation design. These are our proposed controls. A combined missingness/deployment study still needs comparison with newer work; this single reading cannot establish an unoccupied research gap.
