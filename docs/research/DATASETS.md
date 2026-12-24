# Dataset assessment — 2026-12-24

No benchmark telemetry has been downloaded, transformed or evaluated. Sizes and compatibility below are source-reported, not measured locally. Pin the exact release/revision, inspect licenses at the chosen distribution, verify content hashes and create blinded case IDs before importing any data.

| Candidate | Fit and constraints | Decision |
|---|---|---|
| TraceVeyra isolated demo | Existing generated loopback evidence is small and understandable but shares one process; it lacks genuine OTel collection and independent fault behavior | Use for engineering smoke checks only; replace with independent services before research data collection |
| RCAEval RE2-OB / RE2-TT | Repository lists metrics/logs/traces and service labels; RE2-SS lacks traces. Raw case paths reveal the answer; use a blinded view | Preferred first external pilot after subset/license review and an adapter; do not assume every suite is trimodal |
| RCAEval RE1 | Metrics-only; useful for metric baseline comparisons, not a test of three-modality fusion | Optional baseline track with explicit unavailable modalities |
| RCAEval RE3 | Code-fault cases; useful later for scope beyond resource faults | Secondary track after first adapter and protocol pass |
| OpenRCA | Heterogeneous enterprise RCA tasks include component/reason/time rather than uniform service ranking; full baseline recommends 32 GB RAM and 80 GB disk, above this machine's RAM | Optional carefully mapped subset; no LLM/API spending required or planned |

RCAEval's maintainer describes its own code/datasets as MIT and documents different licenses for included implementations, including some with no license. Treat bundled baseline code individually. The dataset card also marks MIT. [Repository licensing and suite descriptions](https://github.com/phamquiluan/RCAEval#licensing), [dataset card](https://huggingface.co/datasets/phamquiluan/RCAEval).

The OpenRCA repository has an MIT code license, while the conference paper reports CC BY-NC 4.0 for source telemetry. Record code and data terms separately; do not assume commercial reuse from a repository badge. Check original archive notices before redistribution or startup use. [Code license](https://github.com/microsoft/OpenRCA/blob/main/LICENSE), [paper ethics statement](https://proceedings.iclr.cc/paper_files/paper/2025/file/d29b8d53678015079e1d245c023e49d2-Paper-Conference.pdf).

The full RCAEval environment recommends Ubuntu, multiple cores and 16 GB RAM. Avoid installing all baseline stacks into the app environment. Begin with a bounded subset and separate comparator environments only when needed. [RCAEval setup](https://github.com/phamquiluan/RCAEval#prerequisites). OpenRCA's full baseline resource recommendation is stated in its [quick start](https://github.com/microsoft/OpenRCA#-quick-start).

Import gate: identify archive version and original license; define service mapping; separate evaluator labels/answer-bearing paths and injection timestamps; inspect actual modality coverage and event/ingestion timestamps; determine groups for repeated faults and overlapping windows; freeze splits; hash data and manifests; run schema checks on a small sample; estimate disk/RAM before downloading larger suites. A pending review is recorded rather than treated as passed. Naturally missing modalities remain distinct from artificial masking. The current plan validator performs none of these data checks.
