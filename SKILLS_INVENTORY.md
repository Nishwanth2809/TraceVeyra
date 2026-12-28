# Skills and tools inventory

Framework/repository-review update (2026-12-24): documentation-writer and code-review-skill/FastAPI guidance used for consolidation and live ingestion review. Local Git now exists (master, two commits at review), with no remote configured. Existing tests still total 32 and pass, but isolated ingestion probes expose untested failures; see docs/testing/INGESTION_REVIEW_2026-12-24.md. Roadmap/review subagents were attempted but could not complete because of service availability, so this session claims no completed independent-agent review. The catalogs and historical environment tables below remain snapshots; recheck availability/access when relevant rather than assume connection. No new app connection, install, deployment or code repair performed.

Phase 2 update (2026-12-24): used test-engineer and plugin-management instructions; read api-designer guidance for the upcoming contract phase. Specialized research agents used primary-source web access, and an independent reviewer applied code-review/test guidance to the planner and spot-checked literature. Scholarly directory search again reports Consensus/Elicit/SciSpace uninstalled; no new connector was added. Created an isolated stdlib-only .venv-research, added 17 protocol tests, and retained system Python only for original app smoke checks. Existing provider catalog is a discovery snapshot, not an assertion that every connector was re-probed. No unrelated services were accessed.

Observed 2026-12-24 during Phase 0. Discovery is read-only: nothing installed, no accounts connected and no permissions changed. Tool exposure does not prove successful OAuth access or a usable subscription. Cached skill versions are not necessarily active skills.

The complete discovered file-level inventory is [SKILL_CATALOG.csv](docs/SKILL_CATALOG.csv): 246 readable SKILL.md files across local skills and plugin caches, with name, path, capability and prerequisite/status caveats. [TOOL_CATALOG.json](docs/TOOL_CATALOG.json) records every tool exposed through discovery, capabilities and provider counts. The session skill catalog is authoritative for which cached skills may be invoked; do not blindly execute other cache files. Discovery does not mean every skill's full instructions were read.

## Relevant skill selection

| Skill/category | Status and capability | Phase / intended purpose | Limitations and prerequisites |
|---|---|---|---|
| code-review-skill | Read SKILL.md and Python/FastAPI guides; used | 1,12: prototype logic, boundary and lifecycle review | Human-readable guidance, not an executed automated scanner |
| architecture-decision-records | Read; used by architecture agent | 3: alternatives and consequences in proposed docs/decisions records | User authorized initial docs; decisions remain proposed |
| plugin-management | Read; directory search executed | 0: identify missing GitHub/research integrations | Search result is not installation or account access |
| repo-scan | Read; installer pointer only; not installed or executed | Potential future large-codebase inventory | Third-party installation unnecessary for nine-file starter; direct source inspection used |
| computer-use | Read; native instructions inspected; unified CUA used for browser discovery and probes | 1,9,12: visual and workflow checks | Browser/native surfaces exposed; local browser probes timed out; no visual pass |
| api-designer, database-designer, database-migrations, postgres-patterns | Skill files available; not invoked | 3,6: typed contracts, relational schema, migrations | Read each before use; database runtime not yet provisioned |
| react-developer, ui-ux, landing-page-design, vercel:react-best-practices | Available; not invoked | 9: accessible developer-focused frontend | No Next.js project exists yet; read relevant instructions during implementation |
| browser-qa, playwright, e2e-testing, windows-desktop-e2e | Available; not invoked | 9,12: responsive and end-to-end verification | Python Playwright absent; specialized browser tool available; runtime installation may be needed |
| test-engineer, bug-investigator, security-audit, verification-loop | Available; not invoked | 6–13: focused testing, defensive review and debugging | Select to fit actual change; avoid redundant blanket checks |
| git-workflow, documentation-writer | Available; not invoked | All phases: local review and technical documentation | No Git repository in current folder; remote relation unknown |
| documents, pdf, presentations, spreadsheets | Available skill files and document/artifact tools; not invoked | 15: formal report, paper, slides and analysis tables | Read selected format skill first; use actual results; no formal artifacts produced yet |
| google-drive Docs/Sheets/Slides, Canva | Skills and connector tools exposed; access not probed | 15: collaborative academic artifacts/design | Account/file access not verified; local Markdown is sufficient now |
| Render, Vercel, Firebase, Sites | Deployment skills exposed; Render/Vercel/Sites tools exposed | 13: evaluate optional authorized hosting | Firebase runtime/CLI not checked; no hosting accessed; free hosting not guaranteed |
| Visualization and diagrams | Mermaid in Markdown used; visualize skill available, not invoked | 3,9,14: architecture and evidence plots | Plot actual measurements only; static architecture views already sufficient |
| AI/ML | Local sklearn/NumPy/pandas available; general Python and web tools | 2,7,8,11,14: baselines and experiments | No dedicated verified scholarly connector or model-validation skill needed to claim execution; research still pending |

Other discovered skills cover founder/business workflows, memory, agent tooling, media generation and other platforms. They remain cataloged but unused because they do not improve Phase 0/1. No useful unavailable skill was installed. Direct inspection, unittest/TestClient and web search are reliable alternatives for the present scope.

## Connected tool surfaces

All named providers below expose tools in this session; account authorization remains unverified unless an action result is explicitly recorded. We did not enumerate unrelated private emails, files or organizations just to test connection status.

| Provider/tool | Capability | Phase / purpose | Verified status / prerequisites |
|---|---|---|---|
| Terminal, apply_patch, filesystem | Read source, run tools, author local docs | All | Executed in authorized workspace; restricted filesystem/network context |
| Collaboration | Independent agents with exclusive ownership | 1,3 | Architecture and audit agents used; outputs inspected |
| Web search | Public sources, docs and research discovery | 0,2 | Queries executed; no completed 15–20-paper survey |
| Unified computer use | Browser/native state, screenshots, input | 1,9,12 | Brave and in-app browser visible; local URL probes timed out |
| Node REPL / artifact session / document control | Persistent JS and structured artifact/document work | 14–15 | Exposed; not invoked, document sessions not selected |
| Plugin management | Directory and connection/permission management | 0 | Search executed; GitHub and scholarly options found but uninstalled |
| Linear / Slack | Planning, issues / team context and communication | All | Exposed; not probed; no messages or tasks sent |
| Google Drive / ChatGPT Space / Canva | Files, Docs/Sheets/Slides, pages and design | 2,15 | Exposed; not probed; no cloud artifacts written |
| Render / Vercel / Sites / Base44 | Hosting resources and app construction | 13 | Exposed; not invoked; public deployment requires authorization |
| Gmail / Google Calendar / Automations | Mail, scheduling and reminders | Optional project coordination | Exposed; unrelated to audit and not invoked |
| Sound / Runway / Higgsfield / HeyGen / video understanding | Audio, image/video generation and inspection | Optional future presentation media | Exposed; not relevant to Phase 0/1; no media generated |
| Pets / Internshala / safety tools / goals / clock | Companion, job search, safety, goals and time utilities | No current project need except time metadata | Exposed; no project operations executed |
| GitHub connector | Repo/PR/issues/CI | 13 | Directory reports not installed; no GitHub tool namespace exposed; gh absent. Local Git and public web browsing are current alternatives |
| Scholarly connectors | Undermind, Consensus, Elicit, SciSpace directory options | 2 | Search reports not installed; web/official paper sources are current alternative. No need to connect to finish audit |

MCP-style tool namespaces are recorded in TOOL_CATALOG.json. Provider labels do not establish an independently discovered server process topology. No generic resource-list calls were used to inspect app connectors.

## Local development tools and specifications

| Item | Observed status | Intended use / action |
|---|---|---|
| Windows | Python reports Windows 10.0.26300; registry DisplayVersion 26H2, build 26300, legacy ProductName Windows 10 Home | User describes Windows 11; legacy names do not independently verify edition. CIM OS query denied |
| CPU | 16 logical CPUs via os.cpu_count; model/physical cores unverified | CPU baselines practical; no GPU requirement asserted |
| RAM / disk | 16,441,667,584 bytes physical RAM (~15.31 GiB) via Windows memory API; C: ~174.65 GiB free at audit | Use minimal local profile; benchmark before running all optional stores |
| Python / launcher | 3.11.9; py -0p lists only 3.11; README requests 3.12 | Audit passed on 3.11; choose supported project version and lock in isolated venv |
| Node / npm | 20.19.6 / 10.8.2 | Starter runs; Node 20 is EOL per [official release table](https://nodejs.org/en/about/previous-releases), checked 2026-12-24; select supported LTS before new implementation |
| Git | 2.55.0.windows.2 | Executable works; git status says not a repository; no init/commit performed |
| Docker / Compose | 29.9.3 / v5.7.1; desktop-linux engine pipe unavailable | CLI presence does not establish runnable containers |
| WSL | Executable found; status access denied | Distribution, version and virtualization remain unverified |
| uv / pnpm | uv 0.13.6; pnpm fallback shim found, not executed | Optional package management; shim does not prove usable package manager |
| Database tools | sqlite3 3.54.1; Python sqlite3 used; psql absent | PostgreSQL server not checked/provisioned; Docker or official local tooling later |
| Editor / GitHub CLI | VS Code found; gh not found | Local editor ready; GitHub integration optional |
| Installed Python libraries | FastAPI 0.136.1, Uvicorn 0.46.0, sklearn 1.8.0, httpx 0.28.1, NumPy 1.26.4, pandas 2.3.3, SQLAlchemy 2.0.49 | FastAPI/Uvicorn differ from requirements; no claim clean pins reproduced |
| Tests | unittest available; pytest and Python Playwright absent | Existing tests and TestClient pass; install project-scoped test dependencies only when needed |
| Global environment health | pip check reports conflicts including protobuf/OTel, OpenCV/NumPy and unrelated multimedia/ML packages | Do not repair global packages as a project task; isolate environment first |
| Project frameworks | Root lab only; no package.json, Next.js frontend, migrations or Compose files | Proposed stack is not currently installed project infrastructure |

## Next environment work

Select and record supported Python/Node versions, create project-local environment and complete lockfiles, reproduce startup/tests, and resolve local browser access. Verify Docker/WSL only before container work. No system-wide upgrade or account connection was performed as part of discovery.
