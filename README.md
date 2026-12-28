# TraceVeyra

Local incident-diagnosis prototype with a FastAPI backend, an isolated Node.js checkout simulation and an Isolation Forest baseline. The interface supports simulated faults, evidence masks, incident history, replay and CSV export. No real payments are made.

## Run locally

Install Python and Node.js and make sure both are on PATH. The starter recommends Python 3.12 and Node.js 22 or 24; the existing test baseline was also exercised on Python 3.11.9 and Node.js 20.19.6. Use a supported Node LTS for a new environment.

On Windows, run `start.cmd`, or use PowerShell from the repository root:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Open http://127.0.0.1:8000 and API documentation at http://127.0.0.1:8000/docs. Stop with Ctrl+C. The application creates a local ignored `incidents.sqlite3` database. It does not currently load environment variables from a .env file.

On Linux/macOS, create an environment with `python3.12 -m venv .venv`, install the same requirements with `.venv/bin/python -m pip install -r requirements.txt`, then run `.venv/bin/python app.py`. A clean installation of every pinned dependency has not yet been independently verified.

## Use the incident lab

Run No fault, then an Activation timeout. All payments/access are simulated. Change the evidence mode to hide logs or use HTTP status only. Replay reanalyzes stored evidence; CSV export evaluates stored simulator incidents in three modes. The current model retrains on startup, so replay across restarts is not a frozen historical decision.

## Tests and executable examples

```powershell
python -m unittest -v
node --check services.mjs
python -m traceveyra.telemetry.lesson
python -m traceveyra.research.protocol experiments/plans/planning-fixture.json
```

The telemetry lesson prints clearly labeled fixtures. The research CLI validates a plan only; it does not run models or benchmarks. The API smoke script, `python scripts/audit_api.py`, additionally requires httpx (the tested environment used httpx 0.28.1). It creates a separate temporary database.

## Current limitations

Three simulated HTTP services share one disposable Node process per trial. Instrumentation is custom, not a live OpenTelemetry pipeline. Scores express weighted evidence, not calibrated probabilities. Availability-only renormalization cannot meaningfully change service ordering under a common mask. No production monitoring, authentication or automatic recovery is implemented. Keep this application local-only.

POST /api/ingest is an incomplete draft: it discards signal payload fields, returns an ID different from the stored ID and places telemetry into the simulator incident table. After such ingestion, replay/export can fail. Avoid this endpoint until corrected. The existing 32-test baseline and original API smoke do not cover that mixed workflow. An empty evidence list is also incorrectly labeled Healthy by the inherited ranking engine.

Runtime requirements are direct pins rather than a full transitive lock. Timing-based tests may vary under load. No benchmark accuracy or research novelty is claimed.
