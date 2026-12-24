# Phase 2 verification — 2026-12-24

| Check | Actual outcome | Scope |
|---|---|---|
| python -m unittest -v | 21 tests passed, 4.105 seconds | Original lab and new planner contracts on installed Python 3.11.9 |
| node --check services.mjs | Passed | Starter syntax only |
| python scripts/audit_api.py | Passed | Isolated TestClient scenarios, replay, export, request validation/filtering; no browser claim |
| .venv-research/Scripts/python.exe -m unittest tests.test_protocol -v | 17 passed | New module works without system site packages or pip-installed dependencies |
| python -m traceveyra.research.protocol experiments/plans/planning-fixture.json | valid_plan_only; 60 planned record evaluations | Planning fixture only; no datasets/methods executed |
| python scripts/build_literature.py --check | 20 unique identities, required fields populated | Structural local record check, not automatic citation verification |
| Independent code review | Oversized-integer error reproduced, corrected and regression verified; 984 invalid-value replacements checked | Read-only reviewer checks; no unreported application edits |
| Independent literature review | ARMOR/TORAI source spot checks support qualified claims; one wording correction applied | Does not certify all publication claims or complete outstanding extractions |

The new module adds no dependencies. .venv-research was created using Python venv --without-pip and is ignored by Git. The full app still uses the pre-existing environment, has no verified clean dependency lock and retains audited bugs. No new UI exists; browser/responsive checks remain the earlier unresolved limitation. No models, research benchmark scores, held-out results, cloud deployments or Git commits were produced.

Documentation review checks required files, JSON syntax, CSV generation and relative local links. Primary literature records state publication and reading-depth limitations; deployment-change novelty and MicroRank evaluation are still open. See docs/research/RESEARCH_GAP.md before writing claims.
