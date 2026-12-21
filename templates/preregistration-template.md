---
id: "VMR-YYYY-NNN"
title: "Pre-Registration: Study Title"
authors:
  - "Primary Author"
project: "3I | HDPM | General"
series: "Technical Note"
version: "0.1-draft"
date: "YYYY-MM-DD"
status: "Draft"
review_type: "self-audit | internal-peer-review | external-peer-review"
verification_tier: "unverified"
preregistration_lock_commit: "<git-commit-sha-before-holdout-access>"
keywords:
  - "preregistration"
  - "study-design"
---

# [VMR-YYYY-NNN] Pre-Registration: Study Title

> **Purpose:** This record fixes hypotheses, data windows, model specifications, and evaluation criteria **prior** to accessing or scoring the untouched out-of-sample holdout period. Any subsequent deviation must be logged explicitly in Section 6 and disclosed in the final publication.

## 1. Research Question and Ex-Ante Hypotheses

| Hypothesis ID | Null Hypothesis ($H_0$) | Alternative ($H_1$) | Direction / Expected Effect | Primary Metric | Decision Threshold |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `H1` | State falsifiable null | State alternative | Two-sided / One-sided | Exact metric definition | Pre-specified rule |

## 2. Dataset, Sample Windows, and Holdout Boundary

- **Data Source(s) & Vintage:** Exact provider, dataset version, and expected retrieval policy.
- **In-Sample / Development Window:** `YYYY-MM-DD` to `YYYY-MM-DD`
- **Validation / Tuning Window:** `YYYY-MM-DD` to `YYYY-MM-DD`
- **Untouched Out-of-Sample / Holdout Window:** `YYYY-MM-DD` to `YYYY-MM-DD` (confirm whether already observed or strictly prospective).
- **Universe & Exclusion Rules:** Deterministic rules defined prior to model fitting.

## 3. Planned Methodology and Benchmarks

- **Primary Model / Estimator:** Exact specification and fixed estimation procedure.
- **Baseline / Benchmark(s):** Naive or standard benchmark(s) against which performance is judged.
- **Hyperparameter Search Budget:** Maximum number of configurations or search rules permitted during validation.
- **Multiple-Testing Correction:** Method to adjust for simultaneous hypotheses or specification grids (e.g., Holm–Bonferroni, Benjamini–Hochberg).

## 4. Stopping Rules and Falsification Criteria

Specify unambiguously what constitutes:

- **Confirmation / Support** for the hypothesis.
- **Null / Inconclusive** outcome.
- **Falsification / Abandonment** of the approach.

Confirm that optional stopping (extending or truncating the sample based on interim test statistics) is prohibited.

## 5. Planned Deviations Governance

Any unplanned adjustment forced by data defects, computational failures, or unforeseen regime events after the lock commit will be recorded below with date, rationale, and classification (`minor-operational` vs. `substantive-analytical`).

## 6. Post-Registration Deviation Log

*No deviations recorded at registration.*

| Date | Deviation Description | Rationale | Classification | Impact on Holdout Integrity |
| :--- | :--- | :--- | :--- | :--- |
| -- | -- | -- | -- | -- |

## Disclosures

- **Prior Data Exposure:** Disclose honestly whether any author has previously inspected summary statistics or series from the holdout window.
- **Conflicts of Interest:** None known (or state explicitly).
