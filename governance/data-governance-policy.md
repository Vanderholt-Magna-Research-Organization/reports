# Data Governance and Archival Policy

- **Policy ID:** VMR-POL-004
- **Version:** 1.0
- **Effective Date:** 2026-12-21
- **Scope:** All datasets, intermediate outputs, credentials, and media assets referenced by **Vanderholt Magna Research** publications

---

## 1. Purpose

Maintaining credible empirical research requires not only statistical rigor, but also lawful, secure, and disciplined handling of underlying data. This policy establishes boundaries on what may be committed to Git, how external artifacts are organized and retained, and how sensitive or licensed datasets must be handled.

---

## 2. Classification of Materials

| Tier | Examples | Git Allowed? | External Archive (`rclone`) |
| :--- | :--- | :--- | :--- |
| **Public Archival Text** | Manuscripts, Markdown records, governance docs, registries, BibTeX, checksum manifests | Yes | Optional backup |
| **Lightweight Derived Outputs** | Small summary tables (CSV/JSON), compressed/vector figures supporting published claims | Yes (keep total repo lightweight) | Mirror recommended |
| **Heavy or Binary Artifacts** | Raw/processed datasets (Parquet, HDF5, large CSV), model weights, master video recordings | **No** | Yes (`gdrive:Vanderholt-Magna-Data/reports/...`) |
| **Restricted / Licensed / Sensitive** | Proprietary vendor feeds subject to redistribution bans, API keys, credentials, PII | **Strictly No** | Only if permitted by license and access-controlled; **never** commit credentials |

---

## 3. Prohibited Repository Content

Contributors must **never** commit:

1. **Secrets or Credentials:** API keys, OAuth tokens, `.env` files, `rclone.conf`, service account keys, or private signing keys.
2. **Personally Identifiable Information (PII):** Non-public personal records, contact lists, account identifiers, or unredacted user data.
3. **Licensed Vendor Data Under Redistribution Restrictions:** Raw commercial datasets whose terms prohibit public Git mirroring. Where licensed data are used, publish the **retrieval script, schema specification, transformation pipeline, date range, and hash manifest** rather than redistributing the restricted dataset.
4. **Raw Media & Large Binaries:** Video files (`.mp4`, `.mov`, `.mkv`, `.avi`, `.webm`) and individual files exceeding the repository's 20 MB automated hygiene threshold.

---

## 4. External Archive Layout and Retention

External artifacts stored in Google Drive via `rclone` follow a deterministic hierarchy mirroring this repository:

```text
gdrive:Vanderholt-Magna-Data/reports/
├── working-papers/<VMR-YYYY-NNN>/v<X.Y>/
├── technical-notes/<VMR-YYYY-NNN>/v<X.Y>/
├── research-briefs/<VMR-YYYY-NNN>/v<X.Y>/
└── video-reports/
    └── published/
```

Retention rules:

- **Immutable Release Snapshots:** Once a publication moves to `Published` at version `v1.0`, files inside its `v1.0/` external directory must not be overwritten. Subsequent revisions create a new version directory (e.g., `v1.1/` or `v2.0/`).
- **Checksums:** Every referenced external artifact must have a SHA-256 digest recorded in `artifact-manifest.json` (or in the Video Report metadata record) before publication approval.
- **Withdrawn Publications:** External snapshots for `Withdrawn` publications are retained in place for auditability rather than deleted, subject to legal or licensing takedown obligations.

---

## 5. Point-in-Time Snapshots and Restated Data

Where external vendors retroactively restate historical series (e.g., macroeconomic revisions, corporate action adjustments, restated fundamentals), published analyses must record:

- **Retrieval Timestamp (UTC)** of the exact snapshot used.
- **Restatement Policy:** Whether the dataset is strictly point-in-time (as-reported vintage) or retroactively adjusted.
- **Snapshot Digest:** SHA-256 hash of the frozen raw extract retained in the external archive (subject to licensing permissions).

---

## 6. Licensing Verification

Before publishing a dataset description or derived artifact, authors must verify:

- The source provider's terms of use permit the intended research use and publication of derived statistics/figures.
- Required provider attributions and copyright notices are included in the report's References or Data section.
- Any access restriction affecting independent replication is disclosed explicitly in the Reproducibility section of the publication.
