# Audit verification

Phase 2 verification: `python -m unittest -v` now passes 21 tests (four preserved lab tests plus 17 protocol tests). Research-only checks pass in `.venv-research` without installed packages. `python scripts/audit_api.py` and Node syntax checks still pass. The new planner tests cover grouped split leakage, application boundaries, strict fields/types, contradictory loss settings, required controls, duplicate/nonstandard JSON and safe handling of oversized integers/deep nesting. See [Phase 2 verification](PHASE2_VERIFICATION.md) for scope and [experiment protocol](../research/EXPERIMENT_PROTOCOL.md) for execution/limitations. Historical audit detail follows.

Executed on 2026-12-24 using the installed Python 3.11.9 and Node 20.19.6 environment:

```powershell
python -m unittest -v
node --check services.mjs
python scripts/audit_api.py
```

The original suite passed four tests; Node syntax validation passed. The API smoke audit passed and its detailed output is in API_SMOKE_OUTPUT.txt. It creates an isolated temporary SQLite database, restores app.DB and performs explicit garbage collection to release the prototype's deferred connection handles on Windows. Do not execute concurrent code that shares that in-process app while using this script. httpx is installed in the audit environment but is not declared by requirements.txt; a future clean test environment must declare and lock it.

The timing-based scenarios are nondeterministic. These checks establish observed behavior, not held-out accuracy or repeatability under every load. See PROTOTYPE_AUDIT.md for limitations and bugs. Global pip check failed with conflicts; no attempt was made to alter the user's system packages.

Uvicorn reached startup readiness on 127.0.0.1:8000. In-app and Brave browser navigation and a separate urllib request timed out. Therefore visual layout, keyboard operation, accessibility and desktop/tablet/mobile checks were not completed. No new UI pages were implemented. The audit server was stopped after inspection; its startup-created, ignored incidents.sqlite3 is left intact.

Before accepting future UI work, inspect every implemented page at desktop, tablet and mobile sizes, exercise the critical incident workflow, verify clear fixture labels and record real screenshots/results. Before claiming reproducibility, rerun in a locked isolated environment. Before claiming research gains, run the incident-split evaluation and missingness protocol in docs/research.
