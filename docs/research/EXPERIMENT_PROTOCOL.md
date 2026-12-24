# Experiment protocol v1 — plan validation implemented

The executable contract is `traceveyra/research/protocol.py`. It validates an offline JSON plan, detects declared split overlap and prints an identity/size summary. It does not run a model, read a dataset, verify license rights, generate missingness or produce accuracy measurements. The original lab is independent and unchanged.

## Run the implemented tool

```powershell
python -m traceveyra.research.protocol experiments/plans/planning-fixture.json
python -m unittest tests.test_protocol -v
```

A dependency-free isolated environment was created using `python -m venv .venv-research --without-pip`. Substitute `.\.venv-research\Scripts\python.exe` for `python` to use it. It intentionally contains no FastAPI/sklearn packages and cannot run the starter. No new packages or system runtimes were installed.

The example is a planning fixture: three illustrative records, a placeholder zero dataset hash and a pending license review. Success returns `valid_plan_only`, 60 planned record evaluations and warnings. Those 60 are one test record × four comparator names × three seeds × five conditions, not 60 completed experiments. Method names declare a comparison plan; their implementations are pending.

Exit codes: 0 valid plan; 2 unreadable/invalid plan or command usage. Error output excludes JSON contents and tracebacks. Input is UTF-8 JSON capped at 2 MiB; duplicate keys, nonstandard NaN/Infinity, deeply nested invalid input, unknown fields and invalid types are rejected. No URLs, paths, imports or commands from the plan are executed.

## Contract and leakage checks

All top-level fields are required: schema_version (integer 1), experiment_id, dataset, split_policy, splits, methods, seeds, missingness and tuning_budget_per_method. The committed example shows every exact nested field. Unknown fields are rejected rather than silently ignored.

Dataset identity includes name, version, manifest_sha256, kind (fixture/benchmark) and license_review (pending/reviewed). Hash syntax is checked; the dataset and claimed review status are not independently verified. The plan digest is SHA-256 of UTF-8 JSON with sorted object keys, compact separators and non-finite values disabled. It identifies serialized configuration, not code/environment identity. Array order and integer/float representation remain significant. Later runners must also record source revision or source-content manifest, runtime/dependency versions, data/split hashes and model artifacts.

Each split record contains only incident_id, group_id and application_id. IDs must be globally consistent and use bounded identifier syntax; path and URL syntax is rejected. `incident_group` permits applications in multiple partitions but forbids a shared failure episode group across them. `application` additionally requires disjoint applications. Repeated windows from one episode may coexist in the same partition with different incident IDs and the same group ID. Empty partitions and repeated incident IDs are rejected. Temporal splitting is deliberately unsupported in v1; it needs verified timestamps and an explicit chronological boundary contract.

These checks cannot discover mislabeled groups, hidden label encodings such as answer-bearing service names, overlapping raw time windows, duplicated evidence with different IDs, or preprocessing fitted on holdout data. Independent dataset preparation and review remain mandatory. No diagnosis engine may receive labels, scenario targets, answer-bearing paths, injection-only timestamps or evaluator metadata. Genuine operational deployment metadata may enter only if it was available before diagnosis.

Comparators must include fixed and availability_normalized controls. Other allowed planned names are statistical, isolation_forest, quality_weighted, graph and quality_graph_deployment. Every comparator shares one declared tuning budget; the future runner must enforce equal validation-only tuning effort and record actual attempts. The validator cannot prove fair experiments merely from that number. Seeds are unique unsigned 32-bit integers.

## Missingness semantics for the future runner

The validator enforces fields and constraints below; no masking implementation exists yet. Add deterministic generator tests against these semantics before claiming robustness experiments.

| Condition | Intended unit and effect | Validated constraint |
|---|---|---|
| none | Return an unchanged evidence view | fraction=0, no modalities/services, stale_after_seconds=0 |
| random | Independently remove records in selected modalities with probability fraction; preserve all other modalities | Positive fraction up to 1, supported modalities, no service targets |
| service_specific | Remove records with probability fraction only in selected services/modalities | At least one service target |
| stale | For a seeded fraction of records in selected modalities, delay availability by stale_after_seconds relative to the recorded ingestion time; diagnostics must respect the as-of cutoff | Positive integer delay; no targeted services in v1 |
| correlated_outage | Select one shared contiguous interval covering fraction of the diagnostic time window and hide selected modalities for all target services during it | At least two target services; positive fraction; zero stale delay |

The field `stale_after_seconds` denotes the delay to apply, not a learned freshness threshold. The future runner must preserve original event/ingestion times and record transformed availability in a separate view. It must log effective realized missingness, since probabilistic removal can differ from its requested fraction. Never replace missing data with a normal zero. Unknown target services must be rejected against the dataset registry by the runner; the planner only validates identifier syntax. Use paired evidence and identical missingness draws across comparators. Derived seeds must use stable explicit derivation, not process-randomized Python hash().

## Evaluation specification — implementation pending

Freeze the protocol and split manifest before final evaluation. Split before preprocessing; fit transforms and normal baselines only on training evidence. Use validation for thresholds and model choices. Test remains untouched until configuration freeze. Treat baseline incident timestamps as either known externally or detector-estimated, state which, and never silently use injected fault metadata as detector input.

Use service-level ground truth and deduplicate service candidates before scoring. Top-1/Top-3 equal the fraction of fault incidents with the labeled service in the first 1/3 candidates. Reciprocal rank is 1/rank of the first correct service, zero if absent; MRR averages it. Abstention counts as unsuccessful for unconditional ranking metrics. Coverage is answered incidents / all evaluated fault incidents; abstention is its complement. Selective Top-1 accuracy uses answered incidents only and is undefined, not perfect, at zero coverage. Fix the policy for multi-root incidents before evaluation; v1 planning does not implement it.

If multiple records share a failure group, aggregate to one group-level outcome under a declared rule; report counts and group-level bootstrap intervals. Do not treat masked variants or adjacent windows as independent failures. The validator reports split_group_counts separately from split_sizes and planned_record_evaluations for this reason.

Precision/recall/F1 refer to a separately defined binary anomaly-detection task with healthy negatives, not automatically the same as root-cause ranking. Report p50/p95 diagnosis latency, cold/warm distinction, throughput, CPU/RAM overhead and the measurement hardware. Show performance versus missingness severity and coverage; include failures and negative results. Do not claim conformal guarantees under dependent incident windows without checking their assumptions.

## Mechanism, choices and learning

The validator uses only the Python standard library so research planning can run without changing the prototype environment. It validates shape first, then business constraints, then cross-record leakage rules. `_object` rejects unknown fields, the split loop enforces group ownership, and loss-condition branches prevent contradictory configurations. A future Pydantic model could supply generated JSON Schema and API integration, but would add a dependency now; an external JSON Schema alone would still need the group-overlap checks.

Tests protect real research failures: duplicated episodes, hidden extra fields, unfair missing controls, malformed CLI input and misleading completion claims. An independent review reproduced an uncaught oversized-integer parser error; the fixed CLI returns a safe failure and a regression test covers it. The reviewer also prompted separate group counts and explicit missingness semantics.

Industry use: reproducible incident triage comparisons and safe experiment configuration review before expensive benchmark execution. Viva prompts: Why split before scaling? Why can different incident IDs still leak? Why does abstention need coverage? Why does a valid hash not prove a dataset was actually used? Why does schema validity not establish research novelty?
