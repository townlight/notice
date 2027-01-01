# Changelog

> Windows delivery: this package is included in [MSI 1.7.0.1](https://github.com/townlight/townlight/releases/tag/townlight-beta-1-windows-1.7.0.1); [installed acceptance](https://github.com/townlight/townlight/releases/download/townlight-beta-1-windows-1.7.0.1/ACCEPTANCE-Windows-1.7.0.1.md) applies only to the identified artifact. Earlier entries retain their original release context.


> License: versions already released keep the license they shipped with (AGPL-3.0-only). New versions are Apache-2.0 for code and CC BY 4.0 for documents.

## [Unreleased]

### Added

- Implemented the ForkCommons Agent-Ready Standard v1.0 on unreleased `main` (Level 3): runtime discovery (`/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`), operator-managed public-agent policy and shared per-client public rate limit, scoped delegated Bearer tokens, `POST /api/v1/agent/mcp` (tool `notice_health`), and a bounded persisted audit log.
- Added `install-manifest.json` (Level 1 for the signed Windows 1.13.0.3 MSI; unreleased `main` Level 3) and `docs/AGENT-API.md` / `docs/llms.txt`.
- Added `fastapi>=0.135.0,<1.0.0` and moved the `main` dependency pin to `townlight-core==1.3.0.dev6` (the Windows 1.13.0.3 MSI ships Townlight Core 1.3.0.dev4).
- Added regression tests in `tests/test_agent_ready.py` and an `agent-manifest` CI job.

### Changed

- Closed pre-existing Notice debt on unreleased `main`: the three persisted workpaper GET routes now require the configured `X-Townlight-Notice-Write-Token` when persistence is enabled, durable write-token checks use `hmac.compare_digest`, and Agent-Ready regression tests cover trailing-newline and `root_path` policy and rate-limit enforcement.

## [0.3.0] - Unreleased naming candidate

- Rename the principal distribution/import to the Townlight Notice identities and pair with Townlight Core 1.3.0.dev2.
- Connect the Windows notice workflow to durable content-bound review/approval, actual posting-proof files, verified archives and permission-checked Records handoff. Mechanical checks never substitute for staff approval.
- Fresh-install candidate only; no legacy database upgrade or import shim. Existing data and historical release identities are preserved.
- Signed Windows installer acceptance and publication remain pending; source implementation is not installed verification.


All notable changes to CivicNotice will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.2.0] - 2026-06-19

### Added

- Added durable publication-proof workpapers for staff evidence packets linked to Clerk, procurement, board, or manual source records.
- Added deterministic statutory rule checks and staff-editable notice drafting templates for common notice types.
- Added subscriber delivery planning with active/suppressed subscriber accounting, deduped email recipients, required-channel checks, and language-review flags.
- Added accessibility, plain-language, and human-approved translation readiness packets for public notices.
- Added archive/handoff packets that assemble required notice evidence, missing items, and Clerk/Procure/Boards/Records handoff targets.

### Changed

- Moved CivicNotice to the `civiccore v1.2.0` release wheel used by the current Windows Local city-core platform.
- Synchronized runtime health/version tests, docs, release gate version surfaces, and public UI copy for the v0.2.0 notice workflow release.
- Preserved the deterministic notice registry, deadline tracking, publication-readiness, channel-planning, records-export, optional workpaper persistence, and honest unshipped-boundary behavior from v0.1.2.

## [0.1.2] - 2026-04-29

### Changed

- Moved CivicNotice to the `civiccore v0.9.0` release wheel.
- Replaced the local deadline-calculation implementation with the shared CivicCore notice deadline helper while preserving CivicNotice's disclaimer-bearing API and persistence shape.
- Updated verification gates, runtime metadata, landing-page copy, and release docs for the v0.1.2 release.

## [0.1.1] - 2026-04-28

### Added

- Optional SQLAlchemy-backed notice registry and deadline-plan records via `CIVICNOTICE_WORKPAPER_DB_URL`.
- Notice registry and deadline-plan retrieval endpoints for persisted records.

### Changed

- Dependency-alignment release: moved CivicNotice to `civiccore==0.3.0` while preserving the existing notice registry, deadline, publication-readiness, channel planning, records export, and public UI foundation.
- Updated CI, verification gates, package metadata, docs, runtime tests, landing page, and public UI labels for the v0.1.1 release.

## [0.1.0] - 2026-04-27

### Added

- FastAPI package/runtime foundation pinned to `civiccore==0.2.0`.
- notice registry helper using deterministic sample data.
- deadline tracking helper with staff-verification boundary.
- publication readiness tracking helper with review-required boundary.
- channel planning helper.
- Public-records export checklist for notice records.
- Accessible public sample UI at `/civicnotice` with browser QA coverage.
- Release gate: tests, docs, placeholder import guard, Ruff, and build artifact checks.

### Not Shipped

- legal sufficiency decisions, legal advice, live LLM calls, official notice publication, publication-system write-back, and notice system-of-record integrations.
