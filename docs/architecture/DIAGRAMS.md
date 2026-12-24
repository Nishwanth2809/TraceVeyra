# Proposed design diagrams

These diagrams describe the target design, not implemented functionality. Read ARCHITECTURE.md for current prototype boundaries.

## Relational model

```mermaid
erDiagram
  PROJECT ||--o{ SERVICE : contains
  SERVICE ||--o{ TELEMETRY_RECORD : emits
  SERVICE ||--o{ FEATURE_WINDOW : summarizes
  PROJECT ||--o{ GRAPH_SNAPSHOT : observes
  GRAPH_SNAPSHOT ||--o{ GRAPH_EDGE : contains
  SERVICE ||--o{ GRAPH_EDGE : caller_or_callee
  PROJECT ||--o{ INCIDENT : tracks
  INCIDENT ||--o{ DIAGNOSIS : receives
  MODEL_VERSION ||--o{ DIAGNOSIS : produces
  DIAGNOSIS ||--o{ CANDIDATE : ranks
  SERVICE ||--o{ CANDIDATE : identifies
  PROJECT ||--o{ DEPLOYMENT : records
  DEPLOYMENT ||--o{ DEPLOYMENT_SERVICE : changes
  SERVICE ||--o{ DEPLOYMENT_SERVICE : affected
  DATASET_VERSION ||--o{ EXPERIMENT_RUN : evaluates
  MODEL_VERSION ||--o{ EXPERIMENT_RUN : uses
  EXPERIMENT_RUN ||--o{ EVALUATION_RESULT : produces
  PROJECT { uuid id PK }
  SERVICE { uuid id PK
    uuid project_id FK
    string namespace
    string name }
  TELEMETRY_RECORD { uuid id PK
    uuid service_id FK
    datetime event_time
    datetime ingestion_time
    string signal_type
    string provenance
    json payload }
  FEATURE_WINDOW { uuid id PK
    uuid service_id FK
    datetime start_time
    datetime end_time
    json features
    json quality }
  GRAPH_SNAPSHOT { uuid id PK
    uuid project_id FK
    datetime observed_at
    json coverage }
  GRAPH_EDGE { uuid snapshot_id FK
    uuid caller_id FK
    uuid callee_id FK
    int observations }
  INCIDENT { uuid id PK
    uuid project_id FK
    datetime detected_at
    string status }
  DIAGNOSIS { uuid id PK
    uuid incident_id FK
    uuid model_version_id FK
    string evidence_manifest_hash
    string abstention_reason }
  MODEL_VERSION { uuid id PK
    string artifact_hash
    string training_manifest_hash }
  CANDIDATE { uuid diagnosis_id FK
    uuid service_id FK
    int rank
    float score
    json evidence_references }
  DEPLOYMENT { uuid id PK
    uuid project_id FK
    datetime deployed_at
    string commit_sha }
  DEPLOYMENT_SERVICE { uuid deployment_id FK
    uuid service_id FK }
  DATASET_VERSION { uuid id PK
    string manifest_hash
    string split_manifest_hash }
  EXPERIMENT_RUN { uuid id PK
    uuid dataset_version_id FK
    uuid model_version_id FK
    string config_hash
    string status }
  EVALUATION_RESULT { uuid experiment_run_id FK
    string incident_key
    json predictions
    json metrics }
```

Add uniqueness on `(project_id, namespace, name)`, indexes on `(service_id, event_time)`, composite uniqueness for snapshot edges and diagnosis ranks, and bounded telemetry retention. Enforce caller/callee project consistency. Ground-truth labels are held in an evaluator-only artifact or separately permissioned store, absent from the online schema and diagnosis joins.

## Diagnosis sequence

```mermaid
sequenceDiagram
  actor Developer
  participant Demo
  participant Collector
  participant API
  participant Store
  participant Diagnosis
  Developer->>Demo: Run allowlisted local scenario
  Demo->>Collector: OTel observations without fault labels
  Collector->>API: Bounded validated telemetry batch
  API->>Store: Persist evidence and provenance
  API->>Diagnosis: Evidence window + quality + graph + deployment context
  Diagnosis->>Diagnosis: Score anomalies, rank, assess sufficiency
  Diagnosis->>Store: Persist versioned result and evidence references
  Developer->>API: Open investigation
  API->>Developer: Candidates, reasons, gaps or abstention
```

## Data flow and trust boundary

```mermaid
flowchart TD
  R[Raw telemetry] --> V[Validate, redact, normalize]
  V --> E[(Evidence store)]
  E --> W[Event-time windows and quality]
  W --> A[Anomaly features]
  E --> G[Observed dependency graph]
  M[Deployment manifests] --> D[Diagnosis input]
  A --> D
  G --> D
  D --> O[Ranked evidence and abstention]
  O --> Eval[Offline evaluator]
  Truth[Isolated fault labels] --> Eval
  Eval --> Report[Metrics and experiment artifacts]
```

## Use cases

```mermaid
flowchart LR
  Dev[Developer] --> Connect[Configure local application]
  Dev --> Observe[Explore health and telemetry]
  Dev --> Investigate[Investigate ranked causes and evidence gaps]
  Dev --> Replay[Replay frozen incident diagnosis]
  Dev --> Simulate[Run allowlisted isolated fault]
  Researcher[Researcher] --> Configure[Choose dataset, split and missingness]
  Researcher --> Run[Execute and compare experiments]
  Researcher --> Export[Export reproducible results]
```
