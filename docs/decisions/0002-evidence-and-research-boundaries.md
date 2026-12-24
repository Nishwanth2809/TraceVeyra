# ADR-0002: Versioned evidence and isolated evaluation labels

Date: 2026-12-24. Status: proposed. Deciders: pending team review.

## Context

Prototype replay uses the current startup-trained model. Global modality masking changes a shared normalization factor and therefore cannot alter service ordering. Research claims require fair baselines, reproducible model state and incomplete observability beyond global masks.

## Decision

Recommend immutable incident evidence manifests, frozen model versions, explicit per-service/per-signal quality and evaluator-only fault labels. Treat reliability-weighted graph fusion as an unvalidated candidate. Tune thresholds on validation incidents and freeze them before held-out evaluation.

## Alternatives considered

- Recompute replay with the latest model: useful for exploratory comparison, but unsuitable as the sole reproducible replay mode; offer only as an explicitly named comparison later.
- Feed scenario metadata into diagnosis: convenient debugging, but leaks the answer and invalidates evaluation; keep it in evaluator artifacts.
- Compare one fixed threshold across rescaled methods: simple, but may confuse threshold calibration with localization benefit; tune each baseline with the same validation budget.

## Consequences

Results can be traced to exact evidence, models and configurations, and abstention remains measurable. Artifact manifests and split enforcement add engineering work. Label separation must include schemas, joins, logs and exported features, not merely function signatures. Dataset licensing and literature review remain prerequisites for publication claims.
