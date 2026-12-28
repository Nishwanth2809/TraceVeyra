# TraceVeyra academic lab 0.1

Current working framework: [AGENTS.md](AGENTS.md), paired [development](DEVELOPMENT_ROADMAP.md) / [learning](LEARNING_ROADMAP.md) roadmaps, and [Day 1 assessment](docs/learning/DAY_01_ASSESSMENT.md). The user-exercise/review gate precedes major feature integration. A local Git repository now exists; the new ingestion draft has [confirmed defects](docs/testing/INGESTION_REVIEW_2026-12-24.md) despite the 32-test baseline passing. Do not treat ingestion as verified or build on its stored rows before reviewed repair.

Learning path: start with [logs, metrics and traces](docs/learning/01-logs-metrics-traces.md), then run `python -m traceveyra.telemetry.lesson`. This labeled fixture demonstrates the new internal contracts and evidence timing policy; collected-telemetry ingestion is the next component. The current integrated suite passes 32 tests.

> Current progress (2026-12-24): the starter below is preserved. A separate [experiment-plan validator](docs/research/EXPERIMENT_PROTOCOL.md) and [20-paper initial literature register](docs/research/README.md) are now available. The combined test suite passes 21 tests and the starter API smoke passes. Clean full-app environment reproduction and browser/responsive checks remain unverified. No benchmark experiments or public deployment have occurred. See [progress](DEVELOPMENT_PROGRESS.md), [roadmap](PROJECT_PLAN.md), [architecture](ARCHITECTURE.md), [tools inventory](SKILLS_INVENTORY.md) and [prototype audit](docs/testing/PROTOTYPE_AUDIT.md).

Research planning tool (Python standard library only; does not run the lab or experiments):

```powershell
python -m traceveyra.research.protocol experiments/plans/planning-fixture.json
python -m unittest tests.test_protocol -v
python scripts/build_literature.py --check
```

Use Python 3.12 and Node.js 22 or 24. On Windows extract the folder and run start.cmd. First setup needs internet to install Python packages. When startup completes open http://127.0.0.1:8000 (API docs at /docs). Stop with Ctrl+C.

Manual Windows PowerShell setup

    py -3.12 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe -m unittest -v
    .\.venv\Scripts\python.exe app.py

On Linux or macOS create the environment using python3.12 -m venv .venv and run the same Python commands using .venv/bin/python.

## First experiment

Run No fault and then Activation timeout. Expect one simulated charge, no access and Activation as a likely suspect. Switch to Hide logs and HTTP status only. Replay uses the selected stored request. Only Run checkout creates a new incident. A status-only tie should return Inconclusive. CSV export re-evaluates each stored request in all three modes using the current model. Restarting retrains the model. Delete incidents.sqlite3 with the server stopped to clear history.

## Scope and limitations

Three HTTP endpoints share one temporary Node process per trial. Requests run sequentially. Payment and access are counters, no external systems or genuine payments. Custom timings and event logs substitute for OpenTelemetry in this first version. No Git correlation, automated recovery, or production monitoring. Local use only.

Isolation Forest learns normal own-time for each service. A delay requires both an outlier and more than twice the median. Fixed score = 0.45 delay + 0.35 local error log + 0.20 failed status. Adaptive score divides by available weight. Below 0.70 or with less than 0.10 separation the method abstains. These are illustrative thresholds. With a global mask, normalization can change abstention but cannot change the ordering. This is a baseline, not evidence of research novelty. Timing tests may vary under CPU load.

## Next milestones

1. Validate the UI and API on Windows. Pin a model snapshot and save run metadata before comparing results.
2. Replace manual instrumentation with OpenTelemetry and independent services. Model per-service outages and stale data.
3. Evaluate on held-out incidents, including RCAEval RE2-OB. Compare accuracy, abstention rate and latency with fixed weighting using separately tuned thresholds. Never feed fault labels to ranking.
