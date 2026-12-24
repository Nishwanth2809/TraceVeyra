# Contributing

Read AGENTS.md, PROJECT_PLAN.md and DEVELOPMENT_PROGRESS.md first. Preserve the root lab. Agree a narrow feature and acceptance criteria before changes; assign independent owners and review changes together. Do not combine the future rewrite with unrelated prototype edits.

Use a project-local virtual environment and a supported Node runtime. The existing system environment is sufficient for the recorded audit but has global dependency conflicts. Do not change system packages to resolve project dependencies. Runtime selection and complete locks are pending.

Run `python -m unittest -v` and `node --check services.mjs` for starter changes; API checks use `python scripts/audit_api.py` and require httpx in addition to starter dependencies. Follow testing guidance in docs/testing. Record actual results, environment and failures; never treat timing-dependent demo success as research accuracy.

Never commit .env files, credentials, telemetry databases, private payloads or large datasets. Use .env.example placeholders, scrub telemetry and review dataset licenses. Use descriptive commits and small reviewable changes. Publishing and public deployment require user authorization.
