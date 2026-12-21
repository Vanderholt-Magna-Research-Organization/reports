# Internal Review and Methodological Audit Checklist

Attach a completed copy of this checklist to the publication pull request before changing a document's status to `Published`. Review requirements per series are specified in [`../governance/editorial-standards.md`](../governance/editorial-standards.md).

## Publication Information

- **Publication ID:** `VMR-YYYY-NNN` (or `VMR-VID-YYYY-NNN`)
- **Title:**
- **Series:** Working Paper | Technical Note | Research Brief | Video Report
- **Version Reviewed:**
- **Primary Author(s):**
- **Reviewer(s):**
- **Review Type:** `self-audit` | `internal-peer-review` | `external-peer-review`
- **Review Date:** `YYYY-MM-DD`

---

## 1. Scope and Framing

- [ ] Research question, hypotheses, and evaluation criteria are stated precisely.
- [ ] Claims in the abstract, summary, and conclusion do not exceed the underlying empirical evidence.
- [ ] Distinction between exploratory analysis and confirmatory testing is explicit.
- [ ] Negative, null, or inconclusive results are reported transparently.

## 2. Data Lineage and Leakage Controls

- [ ] Data sources, retrieval dates, access/licensing notes, and coverage windows are documented.
- [ ] Cleaning rules, imputations, outlier handling, and exclusion counts are specified deterministically.
- [ ] Temporal ordering, point-in-time availability, and train/validation/test splits preclude look-ahead leakage.
- [ ] Survivorship and selection biases are explicitly assessed and disclosed.

## 3. Statistical and Methodological Rigor

- [ ] Model specifications, assumptions, and failure conditions are clearly stated.
- [ ] Effective sample sizes ($N$) and uncertainty estimates (SE, CI, bootstrap, or credible intervals) accompany key results.
- [ ] Out-of-sample performance is clearly separated from in-sample and validation fit.
- [ ] Multiple-testing, specification search, or hyperparameter tuning exposure is disclosed and addressed where applicable.
- [ ] Appropriate baselines or benchmarks are included for comparison.

## 4. Reproducibility and Archival Integrity

- [ ] Companion code repository URL, exact commit SHA, entrypoint(s), and runtime/lockfile are recorded.
- [ ] Random seeds are specified for stochastic steps (or marked N/A).
- [ ] External datasets, outputs, or videos are archived under `gdrive:Vanderholt-Magna-Data/reports/...`.
- [ ] SHA-256 checksums are recorded in `artifact-manifest.json` (or metadata record for video briefings).
- [ ] Declared `verification_tier` accurately matches performed re-execution (`unverified`, `internally-reproduced`, or `independently-replicated`).
- [ ] `python3 scripts/validate_archive.py` passes with zero errors.

## 5. Disclosures and Editorial Quality

- [ ] Conflicts of interest and funding/sponsorship statements are present and accurate.
- [ ] Computational and assistive/AI tooling disclosures are included.
- [ ] Legal/informational disclaimer is present.
- [ ] Tables and figures have clear titles, axis labels, units, sample windows, and source notes.
- [ ] All citations and URLs resolve accurately; no placeholder text, dead links, or fabricated identifiers remain.
- [ ] Plain-text and BibTeX citation blocks match `registry/publications.json`.

---

## Decision and Sign-Off

- **Outcome:** `Approved for Publication` | `Revision Required` | `Deferred`
- **Key Review Notes / Required Revisions:**

  *(Summarize substantive observations, edge cases checked, and reproduction tolerance achieved.)*

| Role | Name | Date | Confirmation |
| :--- | :--- | :--- | :--- |
| Author | | | |
| Reviewer | | | |
