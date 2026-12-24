# Technology choices

These are recommendations, not installed-dependency claims. See SKILLS_INVENTORY.md for verified environment status. Select supported versions and generate lockfiles during implementation; do not infer compatibility from the prototype pins alone.

| Layer | Proposed choice | Why | Alternative / cost |
|---|---|---|---|
| Product frontend | Next.js, TypeScript, Tailwind, accessible shadcn/ui components | Fits team React experience; dashboard and landing page in one app | Vite React is simpler if server rendering adds no value; keep one frontend |
| Graph and charts | React Flow; ECharts | Interactive service graphs and time series | Introduce only on pages that need them; watch bundle size and keyboard accessibility |
| Server state | TanStack Query | Cache and refetch API data consistently | Plain fetch for initial narrow slice |
| Backend | FastAPI, Python, Pydantic | Typed API contracts and direct access to ML ecosystem | Node API would add a second analysis boundary |
| Database | PostgreSQL, SQLAlchemy, Alembic | Relational incident/evidence provenance and migrations | Keep SQLite for preserved starter; avoid dual-database application behavior |
| Demo | Independent Node.js / TypeScript services | Existing team experience and realistic cross-process tracing | Keep original shared-process simulator as reference only |
| Telemetry | OpenTelemetry SDKs and Collector | Standard instrumentation and configurable signal routing | Validate each SDK signal path; no assumption all signals work identically |
| Debugging backends | Prometheus, Jaeger, Grafana, optional Compose profile | Inspect collected evidence independently | Not mandatory for smallest local footprint; avoid duplicated long retention |
| ML | NumPy, pandas, scikit-learn, NetworkX | Strong CPU baselines and explicit graph algorithms | PyTorch only after a measured need and data sufficiency |
| Experiments | Versioned YAML/JSON configuration, manifests, CSV/JSON artifacts | Low operating cost and reproducibility | MLflow later if run volume justifies another service |
| Local deployment | Docker Compose after native smoke test | Repeatable independent services and database | Native processes if Docker/WSL unavailable; document parity limits |
| CI | GitHub Actions when repository is connected | Lint, unit/integration tests and build checks | Local commands first; no public repository or deployment without authorization |
| Testing | unittest for preserved starter; pytest, Vitest, Playwright for new modules | Verify algorithms, contracts and user workflows | Avoid duplicate tests that merely repeat implementation |

Do not add Redis, Kubernetes, Kafka, service meshes or paid cloud services to the MVP. The ₹0 plan assumes existing local hardware and free software, not guaranteed free always-on cloud hosting. Hardware discovery determines which optional profiles can run together. GPU acceleration is unnecessary for the initial baseline models.

Dependency policy: separate runtime and test dependencies, lock transitive versions, record interpreter/runtime versions, scan dependencies through established tooling, and verify licenses before redistributing datasets or code. Existing `requirements.txt` is a set of direct pins, not a complete reproducible environment lock.
