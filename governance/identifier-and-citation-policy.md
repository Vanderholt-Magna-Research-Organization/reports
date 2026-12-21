# Identifier, Versioning, and Citation Policy

- **Policy ID:** VMR-POL-003
- **Version:** 1.0
- **Effective Date:** 2026-12-21
- **Scope:** All identifiers, file paths, versions, and citations in `Vanderholt-Magna-Research-Organization/reports`

---

## 1. Permanent Identifier Scheme

Every publication receives a unique, permanent identifier upon reservation:

| Format | Series | Example |
| :--- | :--- | :--- |
| `VMR-YYYY-NNN` | Written publications (Working Papers, Technical Notes, Research Briefs) | `VMR-2026-001` |
| `VMR-VID-YYYY-NNN` | Video Reports and companion metadata records | `VMR-VID-2026-001` |

Rules:

- `YYYY` is the four-digit UTC year of initial identifier reservation.
- `NNN` is a zero-padded three-digit sequential integer assigned independently for written (`VMR-`) and video (`VMR-VID-`) series within each year (`001`, `002`, ..., `999`).
- **Immutability:** Once allocated in [`../registry/publications.json`](../registry/publications.json), an identifier is permanently bound to that work. It is never reassigned, even if the draft is abandoned or withdrawn.

*(Note: External persistent identifiers such as DOIs via Zenodo or Crossref may be added in the future once a publication reaches final release; placeholder or fabricated DOIs are strictly prohibited.)*

---

## 2. Semantic Versioning

Publication versions follow a structured versioning scheme:

| Version | Meaning | Example |
| :--- | :--- | :--- |
| `0.x-draft` | Unreleased working draft prior to publication approval | `0.1-draft`, `0.2-draft` |
| `1.0` | Initial formally published release | `1.0` |
| `1.0.x` | Typographical, formatting, or citation-only patch (no change to results) | `1.0.1` |
| `1.x` | Minor revision or erratum (clarifications or non-central numerical corrections) | `1.1` |
| `2.0`+ | Major revision materially changing methodology, dataset, or core conclusions | `2.0` |

Git tags for published milestones use the format `<ID>-v<VERSION>` (for example, `VMR-2026-001-v1.0`).

---

## 3. Archival Path and Naming Conventions

Use lowercase ASCII kebab-case slugs (`a-z`, `0-9`, `-`), concise and descriptive (max ~6 words):

| Series | Canonical Path Pattern |
| :--- | :--- |
| **Working Paper** | `working-papers/VMR-YYYY-NNN-<slug>/README.md` *(plus optional lightweight PDF, `figures/`, `artifact-manifest.json`, `errata.md`)* |
| **Technical Note** | `technical-notes/VMR-YYYY-NNN-<slug>.md` *(or directory pattern if companion files are needed)* |
| **Research Brief** | `research-briefs/VMR-YYYY-NNN-<slug>.md` *(or directory pattern if companion files are needed)* |
| **Video Report** | `video-reports/VMR-VID-YYYY-NNN-<slug>.md` *(raw video archived externally via `rclone`)* |

Avoid spaces, uppercase characters (outside the `VMR-` / `VMR-VID-` prefix), accented characters, and dates in slugs. Dates and version metadata belong in YAML frontmatter and `registry/publications.json`.

---

## 4. Citation Standards

Every **Published** document must include a ready-to-use citation block in both plain-text and BibTeX formats.

### Plain-Text Format

```text
Last, F., & Last, F. (YYYY). Title of publication (Series, VMR-YYYY-NNN, vX.Y).
Vanderholt Magna Research. https://github.com/Vanderholt-Magna-Research-Organization/reports/tree/main/<path>
```

### BibTeX Format

```bibtex
@techreport{vmr2026001,
  author      = {Author One and Author Two},
  title       = {Title of Publication},
  institution = {Vanderholt Magna Research},
  type        = {Working Paper},
  number      = {VMR-2026-001},
  note        = {Version 1.0},
  year        = {2026},
  month       = dec,
  url         = {https://github.com/Vanderholt-Magna-Research-Organization/reports}
}
```

Citing pre-publication drafts must explicitly append `[Draft — not for final citation]` or `[Unreviewed Draft]` as appropriate.
