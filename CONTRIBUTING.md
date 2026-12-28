# Contributing

Local commit policy: after each completed feature, fix or coherent documentation/learning milestone, run relevant checks, review the diff and commit only intended files with a descriptive conventional message. The user has authorized these local commits without repeated confirmation. Report the hash and validation; preserve unrelated changes, learner gates and existing history. Pushes/publication/deployment remain separately authorized. Never label an unfinished feature complete just to create a commit.

Read AGENTS.md, PROJECT_PLAN.md and DEVELOPMENT_PROGRESS.md first. Preserve the root lab. Agree a narrow feature and acceptance criteria before changes; assign independent owners and review changes together. Do not combine the future rewrite with unrelated prototype edits.

Use a project-local virtual environment and a supported Node runtime. The existing system environment is sufficient for the recorded audit but has global dependency conflicts. Do not change system packages to resolve project dependencies. Runtime selection and complete locks are pending.

Run `python -m unittest -v` and `node --check services.mjs` for starter changes; API checks use `python scripts/audit_api.py` and require httpx in addition to starter dependencies. Follow testing guidance in docs/testing. Record actual results, environment and failures; never treat timing-dependent demo success as research accuracy.

Never commit .env files, credentials, telemetry databases, private payloads or large datasets. Use .env.example placeholders, scrub telemetry and review dataset licenses. Use descriptive commits and small reviewable changes. Publishing and public deployment require user authorization.
