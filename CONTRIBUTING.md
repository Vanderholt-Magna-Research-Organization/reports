# Contributing and Publication Submission Guide

This document defines the operational workflow for reserving identifiers, submitting new publications, conducting internal reviews, and recording corrections in the **Vanderholt Magna Research** reports archive.

Before preparing a submission, review the institutional policies in [`governance/`](governance/README.md).

## 1. Publication Workflow

1. **Reserve an Identifier**
   Open an issue using the [New Publication Submission](.github/ISSUE_TEMPLATE/new-publication.yml) form (or coordinate with an archive maintainer) to assign the next available sequential ID (`VMR-YYYY-NNN` or `VMR-VID-YYYY-NNN`). Identifiers are permanent and never reused.
   Add the reserved entry to [`registry/publications.json`](registry/publications.json) with status `Draft`.

2. **Select the Appropriate Template**
   Copy the matching template from [`templates/`](templates/README.md):
   - Working Paper: `templates/working-paper-template.md`
   - Technical Note: `templates/technical-note-template.md`
   - Research Brief: `templates/research-brief-template.md`
   - Video Report Record: `templates/video-report-template.md`

3. **Place the Files According to Convention**
   - Working Papers: `working-papers/VMR-YYYY-NNN-<slug>/README.md` (with optional lightweight PDF and `figures/` inside the directory)
   - Technical Notes: `technical-notes/VMR-YYYY-NNN-<slug>.md` (or directory if accompanied by figures/assets)
   - Research Briefs: `research-briefs/VMR-YYYY-NNN-<slug>.md` (or directory if accompanied by figures/assets)
   - Video Reports: `video-reports/VMR-VID-YYYY-NNN-<slug>.md` (raw video stored externally in Google Drive; never committed to Git)

   Use lowercase kebab-case for `<slug>` (e.g., `regime-stability-estimation`).

4. **Archive External Artifacts & Verify Integrity**
   Store raw datasets, large intermediate outputs, and raw video files in Google Drive under `gdrive:Vanderholt-Magna-Data/reports/`. Compute SHA-256 checksums for referenced external artifacts and record them in an `artifact-manifest.json` file (see [`templates/artifact-manifest-template.json`](templates/artifact-manifest-template.json)) or directly in the report metadata.

5. **Run Automated Validation Locally**
   Before opening a pull request, run:

   ```bash
   python3 scripts/validate_archive.py
   ```

   All checks must pass with zero errors.

6. **Submit a Pull Request for Review**
   Open a pull request against `main` using the default PR template. Attach or complete [`templates/review-checklist.md`](templates/review-checklist.md) according to the required review tier in [`governance/editorial-standards.md`](governance/editorial-standards.md).

7. **Publish and Update Registry**
   Upon approval, update:
   - Document frontmatter `status` (`Published`), `version` (`1.0`), and `date` (`YYYY-MM-DD`).
   - [`registry/publications.json`](registry/publications.json).
   - The publication index in the series `README.md` and the root [`README.md`](README.md) (including the `LATEST_START` / `LATEST_END` block when appropriate).
   - [`CHANGELOG.md`](CHANGELOG.md).

## 2. Corrections, Errata, and Retractions

Published documents are part of the permanent research record and must not be silently edited.

- **Typographical or formatting fixes** that do not alter meaning or results may be applied as a patch release (`v1.0.1`) with an entry in the document's Revision History.
   - **Material methodological, data, or numerical errors** require an erratum or a new minor/major version (`v1.1` / `v2.0`) documenting the exact nature and impact of the change using [`templates/erratum-template.md`](templates/erratum-template.md).
- **Invalidated findings** must be marked `Withdrawn` with a dated withdrawal notice explaining the reason; files and IDs remain in place.

To report a suspected error in any published or draft document, open an issue using the [Erratum / Methodological Issue](.github/ISSUE_TEMPLATE/erratum-report.yml) template.

## 3. Repository Hygiene

- Do **not** commit raw videos, large datasets, model weights, or uncleaned notebook outputs.
- Use relative links for internal repository references so links resolve cleanly across branches and mirrors.
- Keep commit messages descriptive and scoped (e.g., `pub(VMR-2026-001): submit initial draft for internal review`).
