# Reproducibility Policy

- **Policy ID:** VMR-POL-002
- **Version:** 1.0
- **Effective Date:** 2026-12-21
- **Scope:** All empirical, statistical, and computational claims archived in `Vanderholt-Magna-Research-Organization/reports`

---

## 1. Objective

A quantitative research claim is credible only to the extent that another qualified reader can trace **which data**, **which code**, **which parameters**, and **which assumptions** produced it. This policy establishes the minimum documentation and verification standards for reproducible reporting.

---

## 2. Code and Environment Pinning

Every Working Paper and Technical Note reporting empirical or computational results must record:

- **Companion Repository:** Full URL (e.g., `https://github.com/Vanderholt-Magna-Research-Organization/3I`).
- **Commit Hash / Release Tag:** Exact Git SHA (or immutable release tag) used to generate the published tables and figures.
- **Entrypoint(s):** Script, module, or notebook path(s) used to produce the reported artifacts.
- **Random Seeds:** Fixed seed(s) for stochastic simulations, sampling, or model training, where applicable.
- **Runtime Environment:** Primary language version and dependency lockfile reference (e.g., `requirements.txt`, `pyproject.toml`, or container digest).

---

## 3. Data Lineage and Leakage Controls

Publications must document data provenance clearly enough for independent scrutiny:

1. **Source Specification:** Provider/dataset name, retrieval date, license or access constraints, and raw snapshot identifier.
2. **Sample Window & Coverage:** Exact start/end timestamps, frequency, universe definition, and known gaps or missing observations.
3. **Transformations & Exclusions:** Filtering rules, outlier handling, imputation methods, alignment/resampling choices, and any excluded observations with justification.
4. **Temporal & Look-Ahead Leakage Prevention:** For time-series, forecasting, or sequential studies, explicitly state how train/validation/test splits respect chronological order, purge/embargo intervals (if used), and point-in-time availability of features and labels.
5. **Survivorship & Selection Bias:** Disclose whether delisted, discontinued, or failed entities are included in the historical sample.

---

## 4. Statistical Reporting Expectations

To prevent selective reporting and overinterpretation, empirical publications should report:

- **Point Estimates with Uncertainty:** Standard errors, confidence intervals, bootstrap intervals, or posterior credible intervals alongside point estimates (not point estimates alone).
- **Exact Sample Size ($N$):** Effective observation count and degrees of freedom for every major table and regression/test.
- **Test Diagnostics:** Exact test statistic definitions, $p$-values (avoiding misleading threshold-only stars without magnitudes), and effect sizes.
- **Multiple Testing & Search Disclosure:** Acknowledge hyperparameter searches, specification grids, or sequential hypotheses tested during exploration, and apply or report appropriate adjustments (e.g., Bonferroni, Benjamini–Hochberg, deflated metrics) where relevant.
- **Out-of-Sample Separation:** Clearly distinguish *in-sample fit*, *validation tuning*, and *untouched out-of-sample evaluation* in tables and narrative text.

---

## 5. External Artifact Archiving & Checksums

Large datasets, raw model outputs, and raw video recordings are stored outside Git in Google Drive via `rclone`:

```text
gdrive:Vanderholt-Magna-Data/reports/
```

For every **Published** report referencing external artifacts:

1. Place archived files under a deterministic, versioned path (e.g., `gdrive:Vanderholt-Magna-Data/reports/working-papers/VMR-2026-001/v1.0/`).
2. Compute **SHA-256** checksums for each referenced artifact.
3. Record paths, byte sizes, MIME/format types, and SHA-256 digests in an `artifact-manifest.json` file placed inside the publication directory (using [`../templates/artifact-manifest-template.json`](../templates/artifact-manifest-template.json)).

### Computing SHA-256 Checksums

Linux / macOS:

```bash
sha256sum path/to/artifact.parquet
# or on macOS:
shasum -a 256 path/to/artifact.parquet
```

Windows (PowerShell):

```powershell
Get-FileHash -Path "path\to\artifact.parquet" -Algorithm SHA256
```

---

## 6. Verification Tiers

Every published empirical report must declare its actual verification status honestly using one of the following labels in its metadata:

| Tier | Definition |
| :--- | :--- |
| `unverified` | Artifact references are documented, but end-to-end re-execution has not yet been performed. |
| `internally-reproduced` | A clean re-run executed from the pinned commit reproduced reported key figures within stated numerical tolerance. |
| `independently-replicated` | A reviewer external to the primary authoring group independently reproduced the results and signed off on a replication record. |

Reports must **never** claim a higher verification tier than is supported by a documented audit log or review checklist. Claims of `internally-reproduced` or `independently-replicated` must be accompanied by a completed [`../templates/replication-record-template.md`](../templates/replication-record-template.md). For licensing, retention, and prohibited-data rules, see [`data-governance-policy.md`](data-governance-policy.md).
