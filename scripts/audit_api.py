"""Local prototype API audit; never writes the application's incident database."""
from __future__ import annotations

import gc
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient
import app


def main() -> None:
    original_db = app.DB
    try:
        with tempfile.TemporaryDirectory(prefix="traceveyra-api-audit-") as temporary:
            app.DB = Path(temporary) / "audit.sqlite3"
            try:
                with TestClient(app.app) as client:
                    for path in ("/", "/docs", "/openapi.json", "/api/history"):
                        assert client.get(path).status_code == 200, path
                    assert client.get("/api/history").json() == []
                    print("PASS home, OpenAPI, docs, empty history")

                    assert client.post("/api/run", json={"scenario": "invalid"}).status_code == 422
                    assert client.post("/api/run", json={"scenario": "Healthy", "mode": "invalid"}).status_code == 422
                    assert client.get("/", headers={"host": "example.com"}).status_code == 403
                    assert client.post("/api/run", headers={"origin": "https://example.com"}, json={"scenario": "Healthy"}).status_code == 403
                    assert client.get("/api/replay/missing?mode=full").status_code == 404
                    print("PASS invalid scenario/mode, Host/Origin rejection, unknown replay")

                    ids = []
                    for scenario in ("Healthy", "Activation", "Payments", "Checkout"):
                        response = client.post("/api/run", json={"scenario": scenario, "mode": "full"})
                        assert response.status_code == 200, (scenario, response.text)
                        record = response.json()
                        assert record["adaptive"] == scenario, (scenario, record)
                        ids.append(record["id"])
                        full = client.get(f"/api/replay/{record['id']}?mode=full")
                        assert full.status_code == 200
                        assert full.json() == record
                        status = client.get(f"/api/replay/{record['id']}?mode=status")
                        assert status.status_code == 200
                        expected = scenario if scenario in ("Healthy", "Checkout") else "Inconclusive"
                        assert status.json()["adaptive"] == expected
                        assert all(row["log"] is None and row["ms"] is None for row in status.json()["ranking"])
                        no_logs = client.get(f"/api/replay/{record['id']}?mode=nolog")
                        assert no_logs.status_code == 200
                        assert all(row["log"] is None for row in no_logs.json()["ranking"])
                        print(f"PASS {scenario}: full diagnosis, identical replay, status={expected}, log masking")

                    assert client.get("/api/history").json() == list(reversed(ids))
                    exported = client.get("/api/export.csv")
                    assert exported.status_code == 200
                    assert exported.headers["content-type"].startswith("text/csv")
                    assert len(exported.text.splitlines()) == 13
                    assert exported.text.splitlines()[0] == "id,injected,mode,adaptive,fixed"
                    print("PASS history ordering and CSV export (12 rows + header)")
            finally:
                # Prototype SQLite transaction contexts do not explicitly close
                # connections. Collect unreachable handles before Windows cleanup.
                gc.collect()
        print("PASS isolated temporary database cleanup")
    finally:
        app.DB = original_db
    print("API smoke audit passed; no production-readiness or accuracy claim.")


if __name__ == "__main__":
    main()
