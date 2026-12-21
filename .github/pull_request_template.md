## Summary

- **Change Type:** `New Publication` | `Revision / Erratum` | `Governance / Policy` | `Infrastructure / Maintenance`
- **Publication ID(s) Affected:** *(e.g., `VMR-2026-001` or `N/A`)*
- **Summary of Changes:**

## Pre-Merge Verification Checklist

- [ ] No raw videos, large datasets, secrets, or build artifacts are included in this pull request.
- [ ] `python3 scripts/validate_archive.py` passes locally with zero errors.
- [ ] Relative internal links resolve cleanly.
- [ ] Changes affecting publication status or metadata are reflected in `registry/publications.json`, root `README.md`, and the relevant series `README.md`.
- [ ] `CHANGELOG.md` is updated for structural changes, policy updates, or publication releases.

## Additional Checklist for Publication Releases

*(Mark N/A if this pull request does not release or revise a publication.)*

- [ ] Appropriate template from `templates/` was used and required YAML frontmatter is complete.
- [ ] Completed `templates/review-checklist.md` is attached or included in the PR.
- [ ] Companion repository URL, commit SHA, and SHA-256 checksums for external artifacts are recorded.
- [ ] `review_type` and `verification_tier` reflect the actual audit performed.
- [ ] Disclosures (conflicts of interest, funding, tooling assistance, and disclaimer) are complete.
