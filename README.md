# Vanderholt Magna Research — Reports Archive

**Official publication archive and governance repository of Vanderholt Magna Research.**

Vanderholt Magna Research is a collective quantitative research institution focused on statistical rigor, mathematical modeling, and empirical validation. This repository preserves the permanent written record of the institution's working papers, technical notes, research briefs, and companion metadata records for video briefings, together with the editorial, reproducibility, and citation standards that govern them.

---

## Archive Status

This archive is in its **initial institutionalization phase**. Publication identifiers listed below as `Draft` represent reserved, in-preparation documents and have not yet completed internal review or been released as published findings. No document in this repository should be cited as a completed or peer-reviewed publication unless its recorded status is `Published`.

---

## Latest Releases

<!-- LATEST_START -->
*No publications have been formally released yet.* The following initial working papers are reserved and in preparation:

| ID | Series | Project | Version | Status |
| :--- | :--- | :--- | :--- | :--- |
| `VMR-2026-001` | Working Paper | [3I](https://github.com/Vanderholt-Magna-Research-Organization/3I) | `0.1-draft` | Draft |
| `VMR-2026-002` | Working Paper | [HDPM](https://github.com/Vanderholt-Magna-Research-Organization/HDPM) | `0.1-draft` | Draft |

See the full [Publication Registry](https://github.com/Vanderholt-Magna-Research-Organization/reports#publication-registry) and [Editorial Standards](governance/editorial-standards.md).
<!-- LATEST_END -->

---

## Publication Registry

The canonical machine-readable record is maintained in [`registry/publications.json`](registry/publications.json).

| ID | Title | Project | Series | Version | Reserved | Status | Record |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `VMR-2026-001` | *(Title pending registration)* | [3I](https://github.com/Vanderholt-Magna-Research-Organization/3I) | Working Paper | `0.1-draft` | 2026-12 | Draft | *(Pending)* |
| `VMR-2026-002` | *(Title pending registration)* | [HDPM](https://github.com/Vanderholt-Magna-Research-Organization/HDPM) | Working Paper | `0.1-draft` | 2026-12 | Draft | *(Pending)* |
| `VMR-VID-2026-001` | *(Title pending registration)* | General | Video Report | `0.1-draft` | 2026-12 | Draft | *(Pending)* |

### Status Definitions

| Status | Meaning |
| :--- | :--- |
| **Reserved** | Permanent identifier allocated; manuscript not yet submitted. |
| **Draft** | Document in active preparation; not reviewed and not for external citation as final research. |
| **Internal Review** | Submitted for methodological, statistical, and reproducibility audit within the institution. |
| **Revision Required** | Internal review returned required changes prior to release. |
| **Published** | Cleared internal review gates, archived with version tag and artifact checksums. |
| **Superseded** | Retained for historical record; replaced by a newer version or publication. |
| **Withdrawn** | Retracted from active reference due to material error; withdrawal notice retained permanently. |

Full lifecycle rules are defined in [`governance/editorial-standards.md`](governance/editorial-standards.md).

---

## Repository Architecture

| Path | Description |
| :--- | :--- |
| [`working-papers/`](working-papers/README.md) | Full-length research papers, formal derivations, and empirical studies |
| [`technical-notes/`](technical-notes/README.md) | Concise notes on methodology, statistical validation, benchmarks, and tooling |
| [`research-briefs/`](research-briefs/README.md) | Executive syntheses summarizing findings, implications, and risks of core research |
| [`video-reports/`](video-reports/README.md) | Permanent metadata records, transcripts, and checksums for institutional video briefings |
| [`governance/`](governance/README.md) | Editorial standards, reproducibility policy, and identifier/citation policy |
| [`registry/`](registry/README.md) | Machine-readable publication index (`publications.json`) and field reference |
| [`templates/`](templates/README.md) | Standardized templates for all series, internal reviews, and artifact manifests |
| `scripts/` | Automated repository integrity validation (`validate_archive.py`) |
| `tests/` | Unit tests for the archive integrity validator (`test_validate_archive.py`) |

---

## Institutional Governance & Standards

Every release in this repository is governed by four core policy documents:

1. **[Editorial Standards](governance/editorial-standards.md)** — Publication series requirements, review gates, conflict-of-interest and tooling disclosures, and immutable errata/retraction procedures.
2. **[Reproducibility Policy](governance/reproducibility-policy.md)** — Repository and commit pinning, data lineage, look-ahead/leakage controls, statistical reporting expectations, verification tiers, and SHA-256 artifact manifests.
3. **[Identifier & Citation Policy](governance/identifier-and-citation-policy.md)** — Permanent ID format (`VMR-YYYY-NNN`, `VMR-VID-YYYY-NNN`), semantic versioning, file naming conventions, and citation formats.
4. **[Data Governance Policy](governance/data-governance-policy.md)** — Data classification, prohibited repository content, external archive retention, point-in-time snapshots, and licensing verification.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the step-by-step submission and pull request workflow.

---

## Data & Artifact Storage

To keep this repository lightweight, versioned, and auditable:

- **In Git:** Source manuscripts (Markdown/LaTeX), lightweight compiled PDFs, vector/compressed figures, governance documentation, registries, and checksum manifests.
- **External Archive:** Raw datasets, large intermediate outputs, model artifacts, and raw video recordings are stored in Google Drive via `rclone` at:
  ```text
  gdrive:Vanderholt-Magna-Data/reports/
  ```
- **Integrity Verification:** External artifacts cited in published reports must be accompanied by SHA-256 checksums recorded in the publication's artifact manifest.

---

## How to Cite

For the archive as a whole, use GitHub's **"Cite this repository"** control powered by [`CITATION.cff`](CITATION.cff).

For an individual published report, use the citation block included in that document's record. General plain-text format:

```text
Author(s). (YYYY). Title of Publication (VMR-YYYY-NNN, vX.Y).
Vanderholt Magna Research. https://github.com/Vanderholt-Magna-Research-Organization/reports
```

---

## Repository Integrity Checks

Automated checks run via GitHub Actions on pushes to `main` and pull requests using [`scripts/validate_archive.py`](scripts/validate_archive.py). The script verifies registry consistency, internal link integrity, Markdown code fences, publication metadata frontmatter, and repository size/media constraints.

Run locally with:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_archive.py
```

---

## Affiliated Research Repositories

- **[3I](https://github.com/Vanderholt-Magna-Research-Organization/3I)** — Quantitative research project repository.
- **[HDPM](https://github.com/Vanderholt-Magna-Research-Organization/HDPM)** — Quantitative research project repository.

---

## Notice & Disclaimer

Materials in this repository are published strictly for research, methodological, and informational purposes. Unless explicitly stated otherwise in an individual document, publications represent internal quantitative research reviewed under Vanderholt Magna Research protocols and **have not** undergone independent external journal peer review. Nothing in this repository constitutes investment, financial, legal, tax, or regulatory advice, nor a solicitation or recommendation to buy, sell, or hold any security, asset, or instrument.

Corrections, methodological inquiries, and errata reports may be submitted through [GitHub Issues](https://github.com/Vanderholt-Magna-Research-Organization/reports/issues).
