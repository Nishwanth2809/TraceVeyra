# Missing observability, trustworthy fusion and evaluation

Checked 2026-12-24. Nine distinct works are recorded in [papers_robustness.json](papers_robustness.json), including author lists, venue/status, methods, datasets, metrics, limitations, relevance and verification depth. Seven are dated 2022–2026; the two earlier works establish foundational fusion and selective-prediction concepts. This is a scoped initial review, not an exhaustive systematic review or a reproduction of paper results.

## Verified reading register

| ID / paper | Source and contribution to this review |
|---|---|
| ROB-01 — ARMOR (2026) | [Author v3](https://arxiv.org/abs/2603.25538v3), [full text](https://arxiv.org/html/2603.25538v3). Direct microservice prior art for missing-aware fusion, graph dependencies and diagnosis. ASE acceptance is author-reported; publisher record was not accessed. |
| ROB-02 — Are Multimodal Transformers Robust to Missing Modality? (2022) | [CVPR paper](https://openaccess.thecvf.com/content/CVPR2022/papers/Ma_Are_Multimodal_Transformers_Robust_to_Missing_Modality_CVPR_2022_paper.pdf#page=1). Missing-input benchmark and fusion selection; vision-language, not RCA. |
| ROB-03 — Multimodal Prompting With Missing Modalities for Visual Recognition (2023) | [CVPR paper](https://openaccess.thecvf.com/content/CVPR2023/papers/Lee_Multimodal_Prompting_With_Missing_Modalities_for_Visual_Recognition_CVPR_2023_paper.pdf#page=1). Incomplete training/inference inputs; vision-language, not RCA. |
| ROB-04 — Missing Modality Robustness in Semi-Supervised Multi-Modal Semantic Segmentation (2024) | [WACV paper](https://openaccess.thecvf.com/content/WACV2024/papers/Maheshwari_Missing_Modality_Robustness_in_Semi-Supervised_Multi-Modal_Semantic_Segmentation_WACV_2024_paper.pdf#page=1). Masked-modality training and held-out validation; RGB-depth, not RCA. |
| ROB-05 — Conformal Risk Control (2024) | [ICLR proceedings](https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html). Formal risk calibration under assumptions; not an RCA guarantee. |
| ROB-06 — Towards a Rigorous Evaluation of Time-Series Anomaly Detection (2022) | [AAAI paper](https://cdn.aaai.org/ojs/20680/20680-13-24693-1-2-20220628.pdf#page=1). Point-adjustment and baseline pitfalls; detection differs from localization. |
| ROB-07 — Anomaly Detection in Time Series: A Comprehensive Evaluation (2022) | [PVLDB paper](https://vldb.org/pvldb/vol15/p1779-wenig.pdf), [author artifact](https://timeeval.github.io/evaluation-paper/). Opened primary methods, metrics and experiment setup; no reproduction. |
| ROB-08 — Trusted Multi-View Classification (2021) | [Author paper](https://arxiv.org/abs/2102.02051). Quality-sensitive evidential fusion already has established foundations; not a microservice experiment. |
| ROB-09 — SelectiveNet (2019) | [ICML proceedings](https://proceedings.mlr.press/v97/geifman19a.html). Evaluates prediction with rejection through risk and coverage; foundational, not RCA. |

## Consequences for TraceVeyra

ARMOR substantially overlaps the broad project premise. We must not describe missing-aware multimodal microservice RCA or graph-assisted missing-modality fusion as a new invention. Its v3 also evaluates finer missingness, so a claim that prior work only masks entire modalities would be inaccurate. Its authors require historical archives structurally complete enough for reconstruction and identify persistent modality absence beyond training dropout, plus controlled-testbed external validity, as limitations. Those are leads for investigation, not proof that TraceVeyra has solved a gap. [ARMOR v3, discussion](https://arxiv.org/html/2603.25538v3)

A defensible candidate study is whether a transparent, CPU-oriented quality model can support useful localization and abstention under operationally structured loss, stale arrivals and deployment confounding. It needs matched baselines, frozen incident splits and an explicit comparison with the closest prior art. The separate [Gandalf reading](DEPLOYMENT_LITERATURE.md) anchors deployment context; a wider recent search is still needed before a novelty claim. This is our proposed study design, not a paper finding.

The general multimodal papers provide design cautions; their image/text/RGB-depth results are not evidence of telemetry generalization. Risk control additionally requires checking its mathematical/data assumptions. Merely renormalizing available weights does not inherit conformal guarantees. Detection F1, incident-level Top-K ranking and selective accuracy must remain separate evaluation tasks.

## Unresolved primary-source lead — excluded from verified count

“Modality-Agnostic Root Cause Analysis with Optimal Transport for 5G Core Network,” attributed by secondary indexes to N. Fukuda, H. Nozue and K. Tayama, GLOBECOM 2025, DOI candidate `10.1109/GLOBECOM59602.2025.11431736`, is a potentially important related work. The [IEEE landing page](https://ieeexplore.ieee.org/document/11431736) returned a robot-verification wall and DOI retrieval failed in this session. [Secondary discovery record](https://eurekamag.com/research/105/717/105717824.php) describes metrics/logs/packets and incomplete-observability evaluation. Author identities, venue metadata, full method, metrics and limits require accessible primary verification. Do not count it as a fully verified paper or claim it has been excluded by comparison.

## Verification boundaries

Primary metadata and accessible paper sections were opened rather than relying only on search snippets. Some direct CVF HTML/unfragmented-PDF requests failed, but indexed CVF PDFs with page fragments were accessible. OpenReview and AAAI landing pages presented access checks; author PDFs or official CDN PDFs supplied the recorded evidence. No access check was bypassed, datasets downloaded, paper code run or experimental result reproduced. The JSON differentiates author-reported limitations from reviewer inferences.
