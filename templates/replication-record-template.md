# Replication and Verification Record — [VMR-YYYY-NNN]

Attach this record to the publication directory or pull request whenever a document declares `verification_tier: internally-reproduced` or `verification_tier: independently-replicated`. See [`../governance/reproducibility-policy.md`](../governance/reproducibility-policy.md).

## 1. Publication and Verification Metadata

| Field | Value |
| :--- | :--- |
| Publication ID & Version | `VMR-YYYY-NNN` (`vX.Y`) |
| Verification Tier Claimed | `internally-reproduced` \| `independently-replicated` |
| Verifier Name & Affiliation | Name (state relationship to primary author(s)) |
| Independent of Authoring Group? | `Yes` \| `No` |
| Verification Date (UTC) | `YYYY-MM-DD` |
| Companion Repository & Commit | `<URL> @ <40-char SHA>` |

## 2. Execution Environment

- **Operating System / Architecture:** e.g., `Ubuntu 22.04 LTS / x86_64`
- **CPU / GPU / Memory:** e.g., `8 vCPU, 32 GB RAM`
- **Language / Runtime Version:** e.g., `Python 3.11.x`
- **Dependency Lockfile / Container Digest:** Exact filename and SHA-256 (or image digest)
- **Random Seed(s):** Exact seed(s) confirmed

## 3. Input Artifact Checksum Verification

| Artifact | Expected SHA-256 (`artifact-manifest.json`) | Observed SHA-256 | Match? |
| :--- | :--- | :--- | :--- |
| `example-dataset.parquet` | `<64-char hex>` | `<64-char hex>` | `Yes` / `No` |

## 4. Exact Commands Executed

```bash
# Record the clean, end-to-end command sequence executed from a fresh environment
```

## 5. Results Comparison

| Table / Figure / Metric | Reported Value | Reproduced Value | Absolute / Relative Difference | Within Tolerance? |
| :--- | :--- | :--- | :--- | :--- |
| e.g., Table 1, Metric A | `--` | `--` | `--` | `Yes` / `No` |

**Stated Numerical Tolerance:** e.g., `|diff| <= 1e-6` for deterministic calculations; justify any floating-point or stochastic tolerance.

## 6. Discrepancies, Manual Steps, and Limitations

- **Undocumented Manual Steps Required:** `None` (or enumerate exactly).
- **Non-Reproduced Elements:** `None` (or explain restricted data, runtime constraints, or failed items).
- **Notes / Observations:** Any caveats affecting third-party replication.

## 7. Outcome

- **Verification Decision:** `Reproduced Within Tolerance` | `Partially Reproduced` | `Failed to Reproduce`
- **Verifier Confirmation:** Name, Date (`YYYY-MM-DD`)
