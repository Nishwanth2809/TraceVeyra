# Local operation and deployment status

No deployment artifacts, cloud resources, CI workflow or public site were created. The ₹0 strategy is local development and a reproducible Compose profile later. Cloud free-tier availability and limits must be checked when deployment is actually requested.

The original start.cmd creates .venv and installs requirements on each startup; README recommendations exceed the audited machine's Python/Node versions. A clean locked setup is still pending. Audit runs used the existing Python environment without installing anything. Avoid using the conflicted global environment for development.

Docker client and Compose are installed but the desktop-linux engine pipe was unavailable. WSL status returned access denied; no distribution or virtualization conclusion can be drawn. Restore/verify Docker Desktop and WSL before container work; do not install Kubernetes for this scope.

Uvicorn reached readiness on loopback during audit. Browser and separate HTTP requests timed out in the tool environment. In-process TestClient checks passed. Investigate local network isolation/permissions before calling the browser workflow verified. No firewall or system security settings were modified.
