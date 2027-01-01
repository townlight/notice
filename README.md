Townlight Notice, in the Townlight for Windows public beta, helps town staff manage hearing, legal and bid notices with deadlines, channels and proof of publication. [A Fork Commons project](https://forkcommons.org/townlight.html#shipping-now).

## Windows 1.13.0.3 current release

Townlight for Windows 1.13.0.3 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

Townlight for Windows 1.13.0.3 is a feature update. It adds the Request pile and draft answers to Townlight Records on Windows: a clerk can bring in public records requests from email files, lists, or a read-only mailbox, count due dates under the Colorado and Massachusetts records laws, and draft, approve, and send answers one request at a time. It adds released-before copies, a requester's private page for requests sent from the town website, and optional local-AI help to find repeat requests (off until an administrator turns it on). Townlight Safety 0.1.1 is included as an unpublished `inspections-preview` candidate: it stores approved public information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. The city website gets fixes for Parks, 311, email preferences, meeting captions, and public records requests. Security fixes stop the Resident/Public walk-up screen from showing other people's records requests and clear staff data when switching to Resident/Public. Townlight Core is 1.3.0.dev4, Townlight Records 1.8.3, Townlight Meetings 1.0.9, and Townlight Code 1.0.11. No module version changed from 1.13.0.2.

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight Windows 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

For an existing city, make and verify a backup, close Townlight, run the signed Windows 1.13.0.3 MSI, then reopen Townlight under the same Windows account and existing profile. Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data.

## Earlier releases

### Windows 1.9.1.1 historical Station recorder release

Windows 1.9.1.1 improved the clerk workflows for Records, Meetings, and Code, added Open Hall icons, and fixed the ten-second Station preview.

[Release and downloads](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.9.1.1) · [Acceptance and limits](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.1.1/ACCEPTANCE-Windows-1.9.1.1.md).

### Windows 1.7.0.1 historical acceptance

The [Windows 1.7.0.1 acceptance](https://github.com/townlight/townlight/releases/download/townlight-beta-1-windows-1.7.0.1/ACCEPTANCE-Windows-1.7.0.1.md) recorded the installed backup and restore checks and archive readback checks and covered the installed staff workflow.

Townlight for Windows 1.13.0.3 (signed public beta)

Windows 1.8.1.1 added shared meeting imports for 31 source families, with 34 supported source/format pairs. Installed Windows Sandbox checks exercised preview, save and durable readback using public captures and fixtures, plus the documented Townlight handoffs. These checks do not establish automatic discovery on every live portal or a complete retest of every module.

- <a href="https://townlight.github.io/manuals/notice.html#townlight-notice-user-manual" id="toc-townlight-notice-user-manual">Townlight Notice User Manual</a>
  - <a href="https://townlight.github.io/manuals/notice.html#windows-staff-workflow-0.3.0" id="toc-windows-staff-workflow-0.3.0">Windows staff workflow — 0.3.0</a>
  - <a href="https://townlight.github.io/manuals/notice.html#standalone-package-boundary" id="toc-standalone-package-boundary">Standalone package boundary</a>
  - <a href="https://townlight.github.io/manuals/notice.html#for-non-technical-users" id="toc-for-non-technical-users">For Non-Technical Users</a>
  - <a href="https://townlight.github.io/manuals/notice.html#for-it-and-technical-staff" id="toc-for-it-and-technical-staff">For IT and Technical Staff</a>
  - <a href="https://townlight.github.io/manuals/notice.html#start-and-smoke-check-townlight-notice" id="toc-start-and-smoke-check-townlight-notice">Start and Smoke-Check Townlight Notice</a>
  - <a href="https://townlight.github.io/manuals/notice.html#architecture" id="toc-architecture">Architecture</a>

<span id="townlight_notice-user-manual"></span>

# Townlight Notice User Manual

## Earlier release: shared meeting imports · Windows 1.8.1.1

Windows 1.8.1.1 added shared meeting imports for 31 source families, with 34 supported source/format pairs. Installed Windows Sandbox checks exercised preview, save and durable readback using public captures and fixtures, plus the documented Townlight handoffs. These checks do not establish automatic discovery on every live portal or a complete retest of every module.

[All 31 sources, formats and handoffs](https://townlight.github.io/manuals/meeting-imports.html) · [Installed acceptance](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.8.1.1/ACCEPTANCE-Windows-1.8.1.1.md).

Windows 1.9.1.1 contained Station 0.4.4, Records 1.8.0.dev4, Townlight Runtime 0.3.3 and Meetings 1.0.6. The release acceptance summary identifies the verified workflows and the builds that produced the evidence.


## Windows staff workflow — 0.3.0

For a new city, install the signed Townlight Windows 1.13.0.3 MSI and complete first-run under the intended named Windows account with an empty database and a new profile. For an existing city, verify the backup, close Townlight, run the signed 1.13.0.3 MSI, and reopen under the same Windows account and profile. Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data. The approved profile path is `%LOCALAPPDATA%\CivicSuite`. Keep existing profiles and backups.

1.  Sign in with an account allowed to use Notice and open Public Notices. Create a draft with title, actual notice text, type, event date, staff-selected calendar lead days and staff-verified statutory basis. Save it. Its deadline workpaper (a staff working document that is never published) uses the shared Core reminder helper; it does not establish legal sufficiency.
2.  Select the saved notice, read the deadline workpaper and source, enter review notes, then record staff review. Approve that saved revision only after the responsible staff member has checked the law, timing, content and channels. Mechanical rule success never removes the staff-review requirement.
3.  Perform official publication outside Townlight. Retain the actual proof file (up to 5 MB each and 10 MB total for the current approved content), posting location and actual posting date/time including time zone. A filename, target system name or checklist alone is not posting proof.
4.  Create the archive after approval and proof. The archive contains the actual notice, retained proof bytes, review/approval history and a per-file SHA-256/size manifest. Write and verify the ZIP export to preserve a usable file. ZIP entry timestamps are fixed for deterministic packaging; the record contains the recorded posting and audit times.
5.  For a Records handoff, enter the intended Records request UUID and select Attach archive to Records. This requires Records authority as well as Notice authority. Townlight retains an exact managed copy, verifies its hash, attaches it through the canonical Records writer and reports the request/archive identity and hash. Repeating the same handoff does not create a duplicate attachment. Open the request in Records and read back the attached archive. Disclosure still requires Records review/release authority.

Saved notices and history can be reopened from Public Notices. A content edit clears the prior review, approval and current proof selection; historical events/proof/archives remain retained. A stale open revision is rejected so staff must refresh and review the saved content. Missing review, approval or actual proof blocks the corresponding step. Back up/restore the matching complete new-format profile through System Health; the [Windows 1.13.0.3 acceptance](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md) records installed backup and recovery checks.

This replaces the disconnected standalone Public Notices controls. The separate Meetings notice/template/proof workflow remains available for meeting-specific records; it does not silently approve a different Notice draft. Staff remain responsible for legal sufficiency, official publication and the official record. No subscriber message or official notice is sent automatically.

## Standalone package boundary

The standalone FastAPI routes below remain registry/deadline/proof workpapers and deterministic planning helpers. The Windows authenticated lifecycle above is provided by the suite runtime using Notice’s durable workflow store; it is not a claim that every standalone helper performs an archive or Records transfer. Fixed rule packs are review aids and are not administered jurisdiction/effective-date legal rules. Subscriber/channel/accessibility/export helpers retain their documented planning boundaries.

## For Non-Technical Users

Townlight Notice helps city staff organize public hearing notices, legal notices, bid notices, vacancy notices, publication deadlines, channel planning notes, accessibility and language-readiness checks, proof requirements, subscriber delivery plans, archive/handoff packets, and export manifests. It can create a sample notice registry stub, build publication deadline reminders, check a draft packet against deterministic staff-review rules, create a staff-editable notice template, retrieve saved registry/deadline/publication-proof workpapers when IT enables persistence, assemble publication-readiness checklists, summarize channel planning, build accessibility/plain-language/translation readiness packets, build subscriber delivery plans, assemble archive/handoff packets, and assemble a notice/records export checklist.

Notice 0.3.0 is included in [Townlight Windows 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) with Townlight Core 1.3.0.dev4. The [Windows 1.13.0.3 acceptance](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md) covers the installed staff workflow. Standalone deployment is documented separately below.

## For IT and Technical Staff

Townlight Notice is a FastAPI Python package pinned to `townlight-core==1.3.0.dev6` on unreleased `main`; the Windows 1.13.0.3 MSI ships Townlight Core 1.3.0.dev4. The current runtime exposes:

Set `TOWNLIGHT_NOTICE_WORKPAPER_DB_URL` to enable SQLAlchemy-backed notice registry, deadline-plan, and publication-proof records. Leave it unset for deterministic stateless operation: registry and deadline POST requests return transient payloads, persisted GET routes return actionable 503 responses, and publication-proof storage is unavailable. When persistence is enabled, set `TOWNLIGHT_NOTICE_TRUSTED_WRITE_TOKEN` and send the matching `X-Townlight-Notice-Write-Token` header for durable workpaper routes (POST writes and persisted GET reads).

- `GET /`
- `GET /health`
- `GET /townlight_notice`
- `GET /docs`
- `GET /openapi.json`
- `POST /api/v1/townlight_notice/registry`
- `GET /api/v1/townlight_notice/registry/{record_id}`
- `POST /api/v1/townlight_notice/deadlines`
- `GET /api/v1/townlight_notice/deadlines/{plan_id}`
- `POST /api/v1/townlight_notice/rule-check`
- `POST /api/v1/townlight_notice/templates`
- `POST /api/v1/townlight_notice/publication-proof`
- `GET /api/v1/townlight_notice/publication-proof/{proof_id}`
- `POST /api/v1/townlight_notice/publication-check`
- `POST /api/v1/townlight_notice/accessibility-review`
- `POST /api/v1/townlight_notice/channels`
- `POST /api/v1/townlight_notice/subscribers/plan`
- `POST /api/v1/townlight_notice/archive-packet`
- `POST /api/v1/townlight_notice/export`

<span id="start-and-smoke-check-townlight_notice"></span>

## Start and Smoke-Check Townlight Notice

A fresh user can reach the core stateless API and public sample UI without a database, model server, account, or API key. Start the ASGI app target `townlight_notice.main:app`, then confirm `/health` reports Townlight Notice `0.3.0` and Townlight Core `1.3.0.dev6` on unreleased `main` (the Windows 1.13.0.3 MSI ships Townlight Core 1.3.0.dev4).

Minimal smoke-check workflow:

1.  Create a transient registry stub with `/api/v1/townlight_notice/registry`.
2.  Open `/docs` or `/openapi.json` to inspect accepted fields, then create a deterministic rule check with `/api/v1/townlight_notice/rule-check`. Unsupported notice types return supported choices instead of silently falling back to a generic rule.
3.  Open `/townlight_notice` and confirm it is a static public sample with boundary copy.
4.  If durable workpapers are enabled, confirm the trusted write token is configured before testing persistence-backed writes.

Run:

``` bash
python -m pip install -e ".[dev]"
python -m pytest -q
bash scripts/verify-release.sh
```

## Architecture

```mermaid
flowchart LR
  Staff["Clerk / communications / purchasing staff"] --> TN["Townlight Notice"]
  TN --> TC["Townlight Core 1.3.0.dev6"]
  TN -. future handoff .-> TM["Townlight Meetings 1.0.9"]
  TN -. future handoff .-> TP["Townlight Procurement 0.3.1"]
  TN --> Export["Notice and records export checklist"]
```

Townlight Notice depends on Townlight Core. Townlight Core does not depend on Townlight Notice. Townlight Notice v0.3.0 uses the shared Townlight Core notice deadline helper plus deterministic sample notice data, staff-review rule packs, notice templates, accessibility and language-readiness packets, subscriber delivery plans, archive/handoff packets, and optional publication-proof workpapers only; live agenda/procurement handoffs, legal sufficiency decisions, legal advice, official notice publication, publication-system write-back, and production notice-system integrations are future work.

## Agent-Ready Standard v1.0

Townlight Notice implements the [ForkCommons Agent-Ready Standard v1.0](https://github.com/forkcommons/.github/blob/main/docs/AGENT-READY-STANDARD.md).

### For Non-Technical Users

Townlight Notice publishes a small public discovery surface for automated assistants: `/robots.txt`, `/llms.txt`, and a read-only OpenAPI description at `/api/v1/public/openapi.json`. Public agents can read the root status JSON and the public notice compliance page at `/townlight_notice`, and use the public notice helper POST routes (`/api/v1/townlight_notice/publication-check`, `/api/v1/townlight_notice/rule-check`, `/api/v1/townlight_notice/templates`, `/api/v1/townlight_notice/channels`, `/api/v1/townlight_notice/subscribers/plan`, `/api/v1/townlight_notice/accessibility-review`, `/api/v1/townlight_notice/archive-packet`, and `/api/v1/townlight_notice/export`). AI model training crawlers are off by default.

Staff can turn public-agent access on or off and set a per-minute rate limit through the authenticated Agent Access API (`/api/v1/agent/policy`). These Agent Access controls are part of the unreleased standalone service API on `main`, not the Windows app. Turning public-agent access off also pauses the shared public routes (`/`, `/townlight_notice`, and the public notice helper POST routes) for human visitors until it is turned back on; `/health` and `/robots.txt` stay available, and the persisted notice workpaper routes keep working for callers presenting the configured write token when persistence is configured. Delegated agent access is off until a staff operator mints a scoped token and enables it. The persisted notice workpaper routes (`POST /api/v1/townlight_notice/registry`, `GET /api/v1/townlight_notice/registry/{record_id}`, `POST /api/v1/townlight_notice/deadlines`, `GET /api/v1/townlight_notice/deadlines/{plan_id}`, `POST /api/v1/townlight_notice/publication-proof`, `GET /api/v1/townlight_notice/publication-proof/{proof_id}`), Agent Access controls, and API documentation pages are blocked for delegated agent tokens. When persistence is configured, all six persisted notice workpaper routes require the `X-Townlight-Notice-Write-Token` header matching `TOWNLIGHT_NOTICE_TRUSTED_WRITE_TOKEN`; the three GET routes return 503 when persistence is not configured. Agent Access controls require the `X-Townlight-Notice-Write-Token` header matching `TOWNLIGHT_NOTICE_TRUSTED_WRITE_TOKEN` (unconfigured 503, missing/invalid 403).

### For IT and Technical Staff

- **Signed Windows release `townlight-windows-v1.13.0.3`:** Level 1. `install-manifest.json` describes the signed MSI, checksums, silent install, headless bootstrap, and `/health` probe; the MSI ships Townlight Notice 0.3.0 with Townlight Core 1.3.0.dev4.
- **Unreleased `main` (Townlight Core 1.3.0.dev6):** Level 3. Adds `/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`, operator-managed public-agent policy and shared per-client public rate limit, scoped delegated Bearer tokens, `POST /api/v1/agent/mcp` (tool `notice_health`), and a bounded persisted audit log. On unreleased `main`, Townlight Notice 0.3.0 depends on `townlight-core==1.3.0.dev6`.
- **Public routes:** `GET /health` (exempt), `GET /`, `GET /townlight_notice`, and the public notice helper POST routes (`POST /api/v1/townlight_notice/publication-check`, `POST /api/v1/townlight_notice/rule-check`, `POST /api/v1/townlight_notice/templates`, `POST /api/v1/townlight_notice/channels`, `POST /api/v1/townlight_notice/subscribers/plan`, `POST /api/v1/townlight_notice/accessibility-review`, `POST /api/v1/townlight_notice/archive-packet`, `POST /api/v1/townlight_notice/export`).
- **Operator controls (API-only on unreleased `main`; dedicated UI/CLI pending):** `/api/v1/agent/policy`, `/api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, and `/api/v1/agent/audit`, secured by the `X-Townlight-Notice-Write-Token` header matching `TOWNLIGHT_NOTICE_TRUSTED_WRITE_TOKEN` (unconfigured 503, missing/invalid 403). Delegated agent access is off until a scoped `tl_agent_...` Bearer token is minted and enabled.
- **Human-only gates:** delegated agent Bearer tokens are blocked on the persisted notice workpaper routes (`POST /api/v1/townlight_notice/registry`, `GET /api/v1/townlight_notice/registry/{record_id}`, `POST /api/v1/townlight_notice/deadlines`, `GET /api/v1/townlight_notice/deadlines/{plan_id}`, `POST /api/v1/townlight_notice/publication-proof`, `GET /api/v1/townlight_notice/publication-proof/{proof_id}`), Agent Access controls, and API docs (`/openapi.json`, `/docs`, `/redoc`, `/favicon.ico`, `/docs/oauth2-redirect`). When persistence is configured, all six persisted notice workpaper routes require the `X-Townlight-Notice-Write-Token` header matching `TOWNLIGHT_NOTICE_TRUSTED_WRITE_TOKEN`; the three GET routes return 503 when persistence is not configured. Turning public agent access off returns `403 public_agents_disabled` on the shared public routes and discovery for human visitors until it is turned back on; `/health`, `/robots.txt`, and the persisted notice workpaper routes keep working for callers presenting the configured write token when persistence is configured.

See [docs/AGENT-API.md](docs/AGENT-API.md) and [docs/llms.txt](docs/llms.txt) for the full route and policy reference.

```mermaid
flowchart LR
  Agent["Public agent or delegated MCP agent"] --> Disc["Discovery: /robots.txt, /llms.txt, /api/v1/public/openapi.json"]
  Disc --> Public["Public routes: /, /health, /townlight_notice, public helper POST routes"]
  Agent --> MCP["POST /api/v1/agent/mcp (scoped Bearer token, default off)"]
  Operator["Human operator (write token)"] --> Controls["Agent Access API (policy, tokens, audit)"]
  Controls --> Sidecar["Agent Access sidecar (policy, tokens, audit log)"]
  Sidecar --> Gate["Public-agent OFF switch and shared rate limit"]
  Gate --> Public
  Sidecar --> MCP
```

## Source package installation

Use locally built wheels from the exact component sources in the corresponding-source companion and verify their hashes. Do not relabel historical release assets. **Developer and package-maintainer check only.** Installing these Python packages from locally built wheels is a developer/package check;
the signed Windows MSI and its installed acceptance remain separate.

In a new Windows virtual environment, replace the example wheel-directory path
with your locally built wheel directory from the matching pinned source and verify its SHA256 manifest. Use `townlight_core-1.3.0.dev4-py3-none-any.whl` for the Windows 1.13.0.3 source; unreleased `main` requires `townlight_core-1.3.0.dev6-py3-none-any.whl`.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$wheelDir = (Resolve-Path '<built-wheel-directory>').Path
python -m pip install (Join-Path $wheelDir 'townlight_core-1.3.0.dev6-py3-none-any.whl')
python -m pip install (Join-Path $wheelDir 'townlight_notice-0.3.0-py3-none-any.whl')
python -c "import townlight_notice; from importlib.metadata import version; print(version('townlight-notice'))"
```

Expected principal import: `townlight_notice`; expected distribution version:
`0.3.0`. Use a fresh empty database/profile for workflow testing. Existing
city data and the previous release remain untouched; no in-place upgrade or
old-import compatibility shim is supplied.

## License

Code: Apache-2.0. See [LICENSE](LICENSE); historical grants are retained under docs/licensing/history.
Documentation: CC BY 4.0 ([LICENSE-DOCS](LICENSE-DOCS)).

Current owned code: Apache-2.0, without additional permissions. Historical grants retained under docs/licensing/history.
