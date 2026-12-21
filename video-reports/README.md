# Video Reports

Index and permanent written companion records for institutional video briefings produced by **Vanderholt Magna Research**.

> **Storage Policy:** Raw video files are **never** committed to Git. Master recordings are archived in Google Drive at `gdrive:Vanderholt-Magna-Data/reports/video-reports/published/` and verified via SHA-256 checksums recorded in each briefing's Markdown metadata record. Published briefings may also be mirrored on streaming platforms (e.g., YouTube Unlisted) for convenient viewing.

## Series Standards

- **Template:** [`../templates/video-report-template.md`](../templates/video-report-template.md)
- **Naming Convention:** `video-reports/VMR-VID-YYYY-NNN-<slug>.md`
- **Alignment Rule:** All quantitative claims presented in a video briefing must trace to cited Working Paper(s) or Technical Note(s).
- **Governance:** [`../governance/editorial-standards.md`](../governance/editorial-standards.md) and [`../governance/identifier-and-citation-policy.md`](../governance/identifier-and-citation-policy.md)

## Index

| ID | Title | Project | Version | Reserved | Duration | Status | Record |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `VMR-VID-2026-001` | *(Title pending registration)* | General | `0.1-draft` | 2026-12 | --:-- | Draft | *(Pending)* |

## Publishing Procedure

1. **Compute the SHA-256 Checksum**

   Windows (PowerShell):

   ```powershell
   Get-FileHash -Path "path\to\VMR-VID-YYYY-NNN.mp4" -Algorithm SHA256
   ```

   Linux / macOS:

   ```bash
   sha256sum path/to/VMR-VID-YYYY-NNN.mp4
   ```

2. **Upload Master Recording to Google Drive**

   Windows (PowerShell):

   ```powershell
   rclone copy "path\to\VMR-VID-YYYY-NNN.mp4" "gdrive:Vanderholt-Magna-Data/reports/video-reports/published/" --progress
   ```

   Linux / macOS:

   ```bash
   rclone copy "path/to/VMR-VID-YYYY-NNN.mp4" "gdrive:Vanderholt-Magna-Data/reports/video-reports/published/" --progress
   ```

3. **Create the Companion Metadata Record**

   Copy [`../templates/video-report-template.md`](../templates/video-report-template.md) to `video-reports/VMR-VID-YYYY-NNN-<slug>.md`, record the SHA-256 checksum, summary, timestamps, transcript/notes, source publication IDs, and streaming mirror URL (if applicable).

4. **Update Registry and Validate**

   Update [`../registry/publications.json`](../registry/publications.json), this index, and run `python3 scripts/validate_archive.py` before opening a pull request.
