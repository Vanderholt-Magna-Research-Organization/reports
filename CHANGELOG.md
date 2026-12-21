# Changelog

All notable structural changes, governance updates, and publication releases in the **Vanderholt Magna Research** reports archive are recorded in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added
- Institutional governance framework under `governance/`:
  - `editorial-standards.md` (publication series, lifecycle states, internal review gates, disclosures, and errata/retraction policy).
  - `reproducibility-policy.md` (code/commit pinning, data lineage, leakage prevention, statistical reporting expectations, and SHA-256 artifact manifests).
  - `identifier-and-citation-policy.md` (permanent ID allocation, semantic versioning, archival naming conventions, and citation formats).
  - `data-governance-policy.md` (data classification, prohibited content, external archive retention, point-in-time snapshots, and licensing verification).
- Machine-readable publication catalog in `registry/publications.json`, JSON Schema in `registry/publications.schema.json`, and accompanying documentation in `registry/README.md`.
- Series documentation (`README.md`) for `working-papers/`, `technical-notes/`, `research-briefs/`, and `templates/`.
- Standardized templates under `templates/`: `working-paper-template.md`, `technical-note-template.md`, `research-brief-template.md`, `video-report-template.md`, `review-checklist.md`, `preregistration-template.md`, `replication-record-template.md`, `erratum-template.md`, `artifact-manifest-template.json`, and `artifact-manifest.schema.json`.
- Institutional contributor guide (`CONTRIBUTING.md`), citation metadata (`CITATION.cff`), and this changelog (`CHANGELOG.md`).
- GitHub repository workflows and forms: `.github/pull_request_template.md`, `.github/ISSUE_TEMPLATE/`, and `.github/workflows/validate-archive.yml`.
- Automated zero-dependency archive integrity checker (`scripts/validate_archive.py`) and unit test suite (`tests/test_validate_archive.py`).

### Changed
- Rewrote root `README.md` as an institutional publication archive portal, adding the `LATEST_START` / `LATEST_END` sync markers used by the organization profile workflow, explicit status definitions, governance links, citation instructions, and research disclaimer.
- Upgraded `templates/report-template.md` with structured YAML frontmatter, disclosure statements, reproducibility manifest, revision history, and citation block while preserving the existing path.
- Rewrote `video-reports/README.md` with complete metadata-record rules, checksum verification steps, PowerShell and Bash `rclone` commands, and valid status entries.
- Expanded `.gitignore` to exclude raw video formats, Python cache files, and temporary artifacts.

### Fixed
- Closed and corrected malformed Markdown code fence in `video-reports/README.md`.
- Removed dead placeholder link (`[Watch](#)`) for unpublished video briefing `VMR-VID-2026-001`.
- Added missing `video-reports/` entry to the root directory structure table.

### Removed
- Redundant `.gitkeep` placeholder files from directories that now contain `README.md`.

## [Initial Archive Setup] - 2026-12-21

### Added
- Initial repository structure (`working-papers/`, `technical-notes/`, `research-briefs/`, `video-reports/`, `templates/`), base `report-template.md`, `.gitignore`, and initial reservation of `VMR-2026-001`, `VMR-2026-002`, and `VMR-VID-2026-001` (commit `db17462`).
