# Publication Registry

This directory holds the canonical machine-readable catalog of all reserved, draft, published, superseded, and withdrawn publications of **Vanderholt Magna Research**.

## Files

- `publications.json` — Structured JSON registry validated automatically by [`../scripts/validate_archive.py`](../scripts/validate_archive.py).
- `publications.schema.json` — Formal JSON Schema (Draft 2020-12) specifying structure and constraints for `publications.json`.

## Field Definitions

| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | string | Permanent identifier (`VMR-YYYY-NNN` or `VMR-VID-YYYY-NNN`). |
| `title` | string \| null | Registered title (`null` until assigned). |
| `project` | string | Affiliated project (`3I`, `HDPM`, `General`, or new project slug). |
| `series` | string | One of `Working Paper`, `Technical Note`, `Research Brief`, `Video Report`. |
| `authors` | string[] | Listed author names (empty array until assigned). |
| `version` | string | Current version (`0.x-draft`, `1.0`, `1.0.x`, `1.x`, `2.0`, ...). |
| `status` | string | Lifecycle state per [`../governance/editorial-standards.md`](../governance/editorial-standards.md). |
| `review_type` | string \| null | `null`, `self-audit`, `internal-peer-review`, or `external-peer-review`. |
| `verification_tier` | string \| null | `null`, `unverified`, `internally-reproduced`, or `independently-replicated`. |
| `reserved_date` | string | Date ID was reserved (`YYYY-MM` or `YYYY-MM-DD`). |
| `published_date` | string \| null | Formal publication date (`YYYY-MM-DD`), or `null` if unpublished. |
| `repository` | string \| null | URL of companion research code repository, if applicable. |
| `commit_sha` | string \| null | Pinned Git commit SHA used to generate published results. |
| `path` | string \| null | Relative path to the publication file or directory inside this repository. |
| `external_archive` | string \| null | External `rclone` archive path for large datasets or raw video. |
| `sha256` | string \| null | SHA-256 digest of the primary archived artifact or compiled PDF, if applicable. |
| `supersedes` | string \| null | Prior publication ID superseded by this record, if any. |
| `notes` | string | Brief factual status or archival notes. |

## Synchronization Rule

Whenever an entry is added or updated in `publications.json`, the human-readable tables in the root [`../README.md`](../README.md) and the corresponding series `README.md` must be updated in the same pull request.
