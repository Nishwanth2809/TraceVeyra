# ADR-0001: Local modular backend and independently instrumented demo

Date: 2026-12-24. Status: proposed. Deciders: pending team review.

## Context

Three developers have ten weeks and a ₹0 budget. The starter proves a narrow request-and-ranking loop but uses one shared Node process, custom telemetry and restart-time model training. The research task needs realistic evidence collection without creating a large operational platform.

## Decision

Recommend a local-first modular FastAPI backend, PostgreSQL, a Next.js frontend and three independent Node demo services. Add OpenTelemetry and a minimal Collector pipeline. Keep the starter intact until the replacement path has acceptance evidence. Use optional Compose profiles for heavier debugging tools.

## Alternatives considered

- Split analysis into multiple microservices: independently scalable, but introduces queues, contracts, deployment and failure recovery before throughput warrants them.
- Keep the single-process demo and SQLite forever: fastest setup, but cannot support the intended instrumentation and independent failure study convincingly.
- Start with Kubernetes or cloud hosting: deployment realism, but adds hardware, account and budget uncertainty without improving the initial research comparison.

## Consequences

The analysis code remains easy to test and reuse offline. Independent demo processes permit realistic context propagation and isolated faults. PostgreSQL and Collector add setup work; native fallback and clear resource profiles are needed. Public deployment and account connections remain separate authorized actions.
