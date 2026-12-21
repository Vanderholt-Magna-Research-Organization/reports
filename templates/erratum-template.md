# Erratum / Correction / Withdrawal Notice — [VMR-YYYY-NNN]

> **Action Type:** `Patch Correction` | `Erratum (Minor Revision)` | `Major Revision` | `Withdrawal Notice`
> **Affected Publication:** `VMR-YYYY-NNN` (version `X.Y` -> `X.Z`)
> **Notice Date:** `YYYY-MM-DD`
> **Reported By:** Name / GitHub Issue `#NNN`
> **Approved By:** Name / Role

---

## 1. Summary of Notice

One concise paragraph stating what was identified, whether the core conclusions remain intact or are invalidated, and the updated publication status (`Published`, `Superseded`, or `Withdrawn`).

## 2. Exact Locations Affected

| Section / Table / Figure / Equation | Original Statement or Value | Corrected Statement or Value | Cause of Error |
| :--- | :--- | :--- | :--- |
| e.g., Table 2, Row 3 | `--` | `--` | Data alignment / typo / code bug / formula error |

## 3. Impact Assessment

- **Impact on Headline Estimates / Uncertainty Bounds:** Quantify magnitude and direction of change.
- **Impact on Out-of-Sample Conclusions:** Clearly state whether qualitative conclusions change.
- **Downstream Publications Affected:** List any Research Briefs, Technical Notes, or Video Reports referencing the affected claim (e.g., `VMR-YYYY-ZZZ`, `VMR-VID-YYYY-NNN`), or state `None`.

## 4. Technical Root Cause and Corrective Action

- **Companion Repository Commit / Fix:** `<URL> @ <SHA>`
- **Updated Artifact Manifest / Checksum:** Link to new `artifact-manifest.json` (if external artifacts changed).
- **Preventive Control Added:** Brief note on regression test, validation rule, or review gate added to prevent recurrence.

## 5. Archival Preservation Statement

The prior version (`vX.Y`) remains preserved in Git history (tag `VMR-YYYY-NNN-vX.Y`) and in the external archive snapshot (`gdrive:Vanderholt-Magna-Data/reports/.../vX.Y/`) for auditability. It must not be overwritten.

## Revision History

| Date | Author(s) | Summary |
| :--- | :--- | :--- |
| YYYY-MM-DD | Name | Notice issued |
