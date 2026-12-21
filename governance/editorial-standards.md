# Editorial Standards

- **Policy ID:** VMR-POL-001
- **Version:** 1.0
- **Effective Date:** 2026-12-21
- **Scope:** All publications archived in `Vanderholt-Magna-Research-Organization/reports`

---

## 1. Purpose and Institutional Principles

Credibility in quantitative research depends on restraint, verifiability, and honesty about uncertainty. Every publication released by **Vanderholt Magna Research** is expected to adhere to four core principles:

1. **Evidence Over Rhetoric:** Claims must be bounded by the exact sample, assumptions, and statistical power supporting them. Speculative interpretations must be explicitly labeled as such.
2. **Negative and Null Results Matter:** Failed hypotheses, inconclusive tests, and unstable out-of-sample results are recorded transparently rather than suppressed.
3. **Permanent Record Integrity:** Published findings are never silently modified or deleted. Errors are corrected openly through versioned revisions, errata, or formal withdrawals.
4. **Proportional Attribution:** Internal review is described strictly as internal review; it is never represented as independent external peer review unless an external review process actually occurred and is documented.

---

## 2. Publication Series

| Series | Directory | Purpose | Required Review Level |
| :--- | :--- | :--- | :--- |
| **Working Paper** | `working-papers/` | Full-length research papers, formal derivations, empirical studies, and robustness analyses. | Full methodological, statistical, and reproducibility audit |
| **Technical Note** | `technical-notes/` | Focused documentation of methodology, validation protocols, tooling, benchmarks, or negative results. | Technical accuracy and reproducibility check |
| **Research Brief** | `research-briefs/` | Concise executive syntheses grounded in one or more Working Papers or Technical Notes. | Consistency audit against cited source publication(s) |
| **Video Report** | `video-reports/` | Companion metadata record, summary, timestamps, transcript, and checksums for recorded briefings. | Alignment check against referenced written report(s) |

Research Briefs and Video Reports **may not** introduce unsupported empirical claims that are absent from their cited underlying written publications.

---

## 3. Publication Lifecycle

Every publication follows a defined state transition model:

```text
Reserved -> Draft -> Internal Review -> Revision Required (if needed) -> Published
                                                                            |
                                                                +-----------+-----------+
                                                                |                       |
                                                            Superseded              Withdrawn
```

| Status | Definition | Citable as Final? |
| :--- | :--- | :--- |
| `Reserved` | Identifier allocated in `registry/publications.json`; manuscript not yet submitted. | No |
| `Draft` | Active work in progress; incomplete or unreviewed. | No |
| `Internal Review` | Frozen snapshot submitted for structured review via `templates/review-checklist.md`. | No (cite as pre-release draft only) |
| `Revision Required` | Reviewers identified issues that must be resolved before release. | No |
| `Published` | Passed required review gates, versioned (`1.0`+), checksums recorded, and merged to `main`. | Yes |
| `Superseded` | Preserved for historical traceability; replaced by a newer version or successor ID. | Historical reference only |
| `Withdrawn` | Retracted due to a material error invalidating core conclusions; notice preserved permanently. | No (retracted) |

---

## 4. Internal Review & Audit Protocol

Before transitioning a document to `Published`, a pull request must include a completed copy of [`../templates/review-checklist.md`](../templates/review-checklist.md).

Where team size permits, **the reviewer must be a contributor other than the primary author**. If a single contributor is solely responsible for a release (for example, during early institutional setup), this must be explicitly stated in the publication's metadata field `review_type: self-audit` so readers can assess independence accurately.

Minimum review gates for Working Papers:

1. **Question & Scope Clarity:** Research question, hypotheses, and evaluation criteria are stated clearly without post-hoc reframing.
2. **Statistical & Methodological Rigor:** Assumptions, uncertainty estimates, robustness checks, and multiple-testing/overfitting controls are documented.
3. **Reproducibility Audit:** Companion repository URL, commit hash, data lineage, and external artifact checksums are recorded and verified.
4. **Disclosure Completeness:** Conflicts of interest, funding/sponsorship, data limitations, and computational/AI tooling assistance are disclosed.
5. **Editorial Precision:** Citations resolve, figures/tables are labeled with units and sample periods, and conclusions do not exceed the evidence.

---

## 5. Mandatory Disclosures

Every published report must include a concise Disclosure section covering:

- **Conflicts of Interest:** Financial, professional, or personal interests that could reasonably be perceived as influencing the research (or an explicit statement that none are known).
- **Funding & Sponsorship:** Any external funding, grants, or commercial sponsorship supporting the work (or an explicit statement that the work is unfunded/internally conducted).
- **Limitations & Data Constraints:** Known biases, missing data, survivorship or selection effects, and structural regime dependencies.
- **Computational & Assistive Tooling:** Transparent disclosure of major software libraries, automated pipelines, or AI-assisted tooling used for code drafting, editing, or analysis—noting that human authors retain full responsibility for verification and conclusions.

---

## 6. Corrections, Errata, and Retractions

1. **Patch Corrections (`v1.0.1`):** Typographical, formatting, or citation-styling corrections that do not affect data, code, figures, or conclusions. Recorded in the document's Revision History.
2. **Errata / Minor Revisions (`v1.1`):** Corrections to non-central numerical values, clarifications of methodology, or updated auxiliary tables where core conclusions remain intact. Requires a dated erratum note summarizing what changed, why, and the impact on reported results.
3. **Major Revisions (`v2.0`):** Substantive methodological revisions, expanded samples, or updated model specifications that materially alter findings. The prior version remains accessible through Git history and/or an archived tag.
4. **Withdrawals / Retractions:** When an error invalidates the central claims, the publication status is updated to `Withdrawn` and a dated **Withdrawal Notice** is placed prominently at the top of the document and in `registry/publications.json`. The identifier and historical record are **never** deleted or reassigned.

Use [`../templates/erratum-template.md`](../templates/erratum-template.md) for all errata, minor/major correction notices, and withdrawal statements. For confirmatory empirical studies with an untouched out-of-sample holdout window, authors are encouraged to commit a pre-registration record using [`../templates/preregistration-template.md`](../templates/preregistration-template.md) prior to holdout evaluation.
