#!/usr/bin/env python3
"""Zero-dependency integrity validator for the Vanderholt Magna Research reports archive.

Checks performed:
  1. No disallowed raw video binaries or oversized files (> 20 MB) are present.
  2. Markdown fenced code blocks are balanced and properly opened (3+ backticks/tildes).
  3. Internal relative Markdown links, bare '#' placeholders, and heading anchors resolve.
  4. Root README.md preserves LATEST_START / LATEST_END markers required by org sync.
  5. registry/publications.json satisfies schema constraints and matches root & series READMEs.
  6. All JSON files (schemas, manifest templates, publication manifests) parse cleanly,
     and publication-level artifact-manifest.json files satisfy required fields/digests.
  7. CITATION.cff contains required top-level Citation File Format fields.
  8. Non-README publication Markdown files inside series directories carry required frontmatter.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent

SERIES_DIRS = (
    "working-papers",
    "technical-notes",
    "research-briefs",
    "video-reports",
)

SERIES_TO_DIR = {
    "Working Paper": "working-papers",
    "Technical Note": "technical-notes",
    "Research Brief": "research-briefs",
    "Video Report": "video-reports",
}

IGNORED_DIRS = {".git", "__pycache__", ".venv", "node_modules"}

DISALLOWED_VIDEO_EXTS = {".avi", ".mkv", ".mov", ".mp4", ".webm"}
MAX_FILE_BYTES = 20 * 1024 * 1024  # 20 MB

LATEST_START = "<!-- LATEST_START -->"
LATEST_END = "<!-- LATEST_END -->"

ID_RE = re.compile(r"^VMR-(?:VID-)?\d{4}-\d{3}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}(?:-\d{2})?$")
FULL_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
COMMIT_RE = re.compile(r"^[0-9a-f]{7,40}$")
VERSION_RE = re.compile(r"^\d+\.\d+(?:\.\d+)?(?:-draft)?$")

VALID_SERIES = set(SERIES_TO_DIR.keys())
VALID_STATUSES = {
    "Reserved",
    "Draft",
    "Internal Review",
    "Revision Required",
    "Published",
    "Superseded",
    "Withdrawn",
}
VALID_REVIEW_TYPES = {None, "self-audit", "internal-peer-review", "external-peer-review"}
VALID_VERIFICATION_TIERS = {
    None,
    "unverified",
    "internally-reproduced",
    "independently-replicated",
}
VALID_ARTIFACT_ROLES = {
    "raw-input",
    "processed-input",
    "model-output",
    "compiled-pdf",
    "video-recording",
    "supplemental-table",
    "environment-lockfile",
}

REQUIRED_FRONTMATTER_KEYS = (
    "id",
    "title",
    "authors",
    "project",
    "series",
    "version",
    "date",
    "status",
)

REQUIRED_REGISTRY_TOP_KEYS = {
    "schema_version",
    "organization",
    "repository",
    "last_updated",
    "publications",
}

REQUIRED_REGISTRY_KEYS = {
    "id",
    "title",
    "project",
    "series",
    "authors",
    "version",
    "status",
    "review_type",
    "verification_tier",
    "reserved_date",
    "published_date",
    "repository",
    "commit_sha",
    "path",
    "external_archive",
    "sha256",
    "supersedes",
    "notes",
}

MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
SUSPICIOUS_FENCE_RE = re.compile(r"^\s*``(?!`)\s*[a-zA-Z0-9_+-]+")
FENCE_LINE_RE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s+(.*?)\s*#*\s*$")


def github_heading_slug(heading_text: str) -> str:
    """Compute a GitHub-compatible heading anchor slug."""
    # Strip inline markdown links [label](url) -> label
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading_text)
    cleaned = cleaned.replace("`", "")
    cleaned = cleaned.lower().strip()
    cleaned = re.sub(r"[^\w\s-]", "", cleaned)
    cleaned = re.sub(r"\s+", "-", cleaned)
    return cleaned


def extract_heading_anchors(non_fenced_lines: list[tuple[int, str]]) -> set[str]:
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    for _, line in non_fenced_lines:
        match = HEADING_RE.match(line)
        if not match:
            continue
        base = github_heading_slug(match.group(1))
        if not base:
            continue
        if base not in counts:
            counts[base] = 0
            anchors.add(base)
        else:
            counts[base] += 1
            anchors.add(f"{base}-{counts[base]}")
    return anchors


def iter_repo_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(root).parts
        if any(part in IGNORED_DIRS for part in rel_parts):
            continue
        files.append(path)
    return files


def check_file_hygiene(root: Path, files: list[Path], errors: list[str]) -> None:
    for path in files:
        rel = path.relative_to(root)
        if path.suffix.lower() in DISALLOWED_VIDEO_EXTS:
            errors.append(
                f"[hygiene] {rel}: raw video file must be stored externally via rclone, not in Git."
            )
        size = path.stat().st_size
        if size > MAX_FILE_BYTES:
            errors.append(
                f"[hygiene] {rel}: file size {size / (1024 * 1024):.1f} MB exceeds 20 MB limit."
            )


def strip_fenced_blocks_and_check(text: str, rel: Path, errors: list[str]) -> list[tuple[int, str]]:
    """Validate fenced code blocks and return non-fenced (line_no, line) pairs."""
    non_fenced: list[tuple[int, str]] = []
    open_char: str | None = None
    open_len = 0
    open_line = 0

    for line_no, line in enumerate(text.splitlines(), start=1):
        match = FENCE_LINE_RE.match(line)
        if open_char is None:
            if match:
                fence = match.group(1)
                open_char = fence[0]
                open_len = len(fence)
                open_line = line_no
            else:
                if SUSPICIOUS_FENCE_RE.match(line):
                    errors.append(
                        f"[markdown] {rel}:{line_no}: malformed two-backtick code fence opening; use three backticks."
                    )
                non_fenced.append((line_no, line))
        else:
            if match:
                fence = match.group(1)
                rest = match.group(2).strip()
                if fence[0] == open_char and len(fence) >= open_len and rest == "":
                    open_char = None
                    open_len = 0
                    open_line = 0

    if open_char is not None:
        errors.append(
            f"[markdown] {rel}:{open_line}: unclosed code fence starting with '{open_char * open_len}'."
        )

    return non_fenced


def check_markdown_files(root: Path, files: list[Path], errors: list[str]) -> None:
    md_files = [p for p in files if p.suffix.lower() == ".md"]
    parsed_non_fenced: dict[Path, list[tuple[int, str]]] = {}
    anchor_cache: dict[Path, set[str]] = {}

    for path in md_files:
        rel = path.relative_to(root)
        text = path.read_text(encoding="utf-8")
        non_fenced = strip_fenced_blocks_and_check(text, rel, errors)
        parsed_non_fenced[path] = non_fenced
        anchor_cache[path] = extract_heading_anchors(non_fenced)

    for path in md_files:
        rel = path.relative_to(root)
        is_template = rel.parts[0] == "templates"

        for line_no, line in parsed_non_fenced[path]:
            # Strip inline code spans so literal examples aren't checked as live links
            scrubbed = re.sub(r"`[^`]*`", "", line)
            for match in MD_LINK_RE.finditer(scrubbed):
                raw_target = match.group(1).strip()
                target = raw_target.split()[0].strip("<>")
                if not target or target.startswith(("http://", "https://", "mailto:")):
                    continue
                if target == "#":
                    errors.append(
                        f"[link] {rel}:{line_no}: bare placeholder link target '#' is not permitted."
                    )
                    continue
                if is_template and ("YYYY" in target or "<" in target or ">" in target):
                    continue

                if target.startswith("#"):
                    fragment = target[1:]
                    if fragment not in anchor_cache[path]:
                        errors.append(
                            f"[anchor] {rel}:{line_no}: heading anchor '{target}' not found in document."
                        )
                    continue

                clean_target, _, fragment = target.partition("#")
                clean_target = clean_target.split("?", 1)[0]
                if not clean_target:
                    continue
                resolved = (path.parent / clean_target).resolve()
                if not resolved.exists():
                    errors.append(
                        f"[link] {rel}:{line_no}: broken relative link target '{target}'."
                    )
                elif fragment and resolved in anchor_cache and fragment not in anchor_cache[resolved]:
                    errors.append(
                        f"[anchor] {rel}:{line_no}: heading anchor '#{fragment}' not found in '{clean_target}'."
                    )


def check_root_readme_markers(root: Path, errors: list[str]) -> str:
    readme_path = root / "README.md"
    if not readme_path.exists():
        errors.append("[readme] README.md is missing.")
        return ""
    text = readme_path.read_text(encoding="utf-8")
    if LATEST_START not in text or LATEST_END not in text:
        errors.append(
            f"[readme] README.md must contain '{LATEST_START}' and '{LATEST_END}' markers for org profile sync."
        )
    elif text.index(LATEST_START) >= text.index(LATEST_END):
        errors.append("[readme] LATEST_START marker must appear before LATEST_END marker.")
    return text


def check_registry(root: Path, readme_text: str, errors: list[str]) -> None:
    registry_path = root / "registry" / "publications.json"
    if not registry_path.exists():
        errors.append("[registry] registry/publications.json is missing.")
        return

    try:
        data: Any = json.loads(registry_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"[registry] invalid JSON in registry/publications.json: {exc}")
        return

    if not isinstance(data, dict):
        errors.append("[registry] registry/publications.json root must be a JSON object.")
        return

    missing_top = REQUIRED_REGISTRY_TOP_KEYS - set(data.keys())
    extra_top = set(data.keys()) - REQUIRED_REGISTRY_TOP_KEYS
    for key in sorted(missing_top):
        errors.append(f"[registry] missing top-level key '{key}'.")
    for key in sorted(extra_top):
        errors.append(f"[registry] unexpected top-level key '{key}'.")

    if data.get("schema_version") != "1.0":
        errors.append(f"[registry] unsupported schema_version '{data.get('schema_version')}'.")

    last_updated = data.get("last_updated")
    if not isinstance(last_updated, str) or not FULL_DATE_RE.match(last_updated):
        errors.append(f"[registry] invalid last_updated date '{last_updated}'.")

    publications = data.get("publications")
    if not isinstance(publications, list):
        errors.append("[registry] 'publications' must be a JSON list.")
        return

    series_readmes: dict[str, str] = {}
    for series_dir in SERIES_DIRS:
        p = root / series_dir / "README.md"
        if p.exists():
            series_readmes[series_dir] = p.read_text(encoding="utf-8")

    seen_ids: set[str] = set()
    for idx, entry in enumerate(publications):
        if not isinstance(entry, dict):
            errors.append(f"[registry] entry #{idx} must be a JSON object.")
            continue

        missing = REQUIRED_REGISTRY_KEYS - set(entry.keys())
        extra = set(entry.keys()) - REQUIRED_REGISTRY_KEYS
        for key in sorted(missing):
            errors.append(f"[registry] entry #{idx}: missing required key '{key}'.")
        for key in sorted(extra):
            errors.append(f"[registry] entry #{idx}: unexpected key '{key}'.")

        pub_id = entry.get("id")
        if not isinstance(pub_id, str) or not ID_RE.match(pub_id):
            errors.append(f"[registry] entry #{idx}: invalid publication id '{pub_id}'.")
            continue

        if pub_id in seen_ids:
            errors.append(f"[registry] duplicate publication id '{pub_id}'.")
        seen_ids.add(pub_id)

        series = entry.get("series")
        if series not in VALID_SERIES:
            errors.append(f"[registry] {pub_id}: invalid series '{series}'.")

        status = entry.get("status")
        if status not in VALID_STATUSES:
            errors.append(f"[registry] {pub_id}: invalid status '{status}'.")

        version = entry.get("version")
        if not isinstance(version, str) or not VERSION_RE.match(version):
            errors.append(f"[registry] {pub_id}: invalid version '{version}'.")

        if entry.get("review_type") not in VALID_REVIEW_TYPES:
            errors.append(f"[registry] {pub_id}: invalid review_type '{entry.get('review_type')}'.")

        if entry.get("verification_tier") not in VALID_VERIFICATION_TIERS:
            errors.append(
                f"[registry] {pub_id}: invalid verification_tier '{entry.get('verification_tier')}'."
            )

        reserved_date = entry.get("reserved_date")
        if not isinstance(reserved_date, str) or not DATE_RE.match(reserved_date):
            errors.append(f"[registry] {pub_id}: invalid reserved_date '{reserved_date}'.")

        published_date = entry.get("published_date")
        if published_date is not None and (
            not isinstance(published_date, str) or not FULL_DATE_RE.match(published_date)
        ):
            errors.append(f"[registry] {pub_id}: invalid published_date '{published_date}'.")

        if status == "Published":
            if not entry.get("title"):
                errors.append(f"[registry] {pub_id}: Published record must have a title.")
            if not entry.get("authors"):
                errors.append(f"[registry] {pub_id}: Published record must list authors.")
            if not published_date:
                errors.append(f"[registry] {pub_id}: Published record must set published_date.")
            if not entry.get("path"):
                errors.append(f"[registry] {pub_id}: Published record must set path.")

        commit_sha = entry.get("commit_sha")
        if commit_sha is not None and (
            not isinstance(commit_sha, str) or not COMMIT_RE.match(commit_sha)
        ):
            errors.append(f"[registry] {pub_id}: invalid commit_sha '{commit_sha}'.")

        sha256 = entry.get("sha256")
        if sha256 is not None and (not isinstance(sha256, str) or not SHA256_RE.match(sha256)):
            errors.append(f"[registry] {pub_id}: invalid sha256 digest '{sha256}'.")

        supersedes = entry.get("supersedes")
        if supersedes is not None and (
            not isinstance(supersedes, str) or not ID_RE.match(supersedes)
        ):
            errors.append(f"[registry] {pub_id}: invalid supersedes id '{supersedes}'.")

        rel_path = entry.get("path")
        if rel_path is not None:
            if not isinstance(rel_path, str) or not (root / rel_path).exists():
                errors.append(f"[registry] {pub_id}: declared path '{rel_path}' does not exist.")

        if readme_text and pub_id not in readme_text:
            errors.append(
                f"[registry] {pub_id}: missing from root README.md publication index."
            )

        if series in SERIES_TO_DIR:
            s_dir = SERIES_TO_DIR[series]
            if s_dir in series_readmes and pub_id not in series_readmes[s_dir]:
                errors.append(
                    f"[registry] {pub_id}: missing from '{s_dir}/README.md' index."
                )


def check_json_files(root: Path, files: list[Path], errors: list[str]) -> None:
    for path in files:
        if path.suffix.lower() != ".json":
            continue
        rel = path.relative_to(root)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"[json] invalid JSON in {rel}: {exc}")
            continue

        if path.name == "artifact-manifest.json" and rel.parts[0] in SERIES_DIRS:
            validate_artifact_manifest(rel, data, errors)


def validate_artifact_manifest(rel: Path, data: Any, errors: list[str]) -> None:
    if not isinstance(data, dict):
        errors.append(f"[manifest] {rel}: root must be a JSON object.")
        return
    for key in (
        "schema_version",
        "publication_id",
        "version",
        "generated_date",
        "external_root",
        "artifacts",
    ):
        if key not in data:
            errors.append(f"[manifest] {rel}: missing required key '{key}'.")
    pub_id = data.get("publication_id")
    if not isinstance(pub_id, str) or not ID_RE.match(pub_id):
        errors.append(f"[manifest] {rel}: invalid publication_id '{pub_id}'.")
    artifacts = data.get("artifacts")
    if not isinstance(artifacts, list):
        errors.append(f"[manifest] {rel}: 'artifacts' must be a list.")
        return
    for idx, item in enumerate(artifacts):
        if not isinstance(item, dict):
            errors.append(f"[manifest] {rel}: artifact #{idx} must be an object.")
            continue
        if item.get("role") not in VALID_ARTIFACT_ROLES:
            errors.append(f"[manifest] {rel}: artifact #{idx} invalid role '{item.get('role')}'.")
        digest = item.get("sha256")
        if not isinstance(digest, str) or not SHA256_RE.match(digest):
            errors.append(f"[manifest] {rel}: artifact #{idx} invalid sha256 '{digest}'.")


def check_citation_cff(root: Path, errors: list[str]) -> None:
    cff_path = root / "CITATION.cff"
    if not cff_path.exists():
        errors.append("[citation] CITATION.cff is missing.")
        return
    text = cff_path.read_text(encoding="utf-8")
    for field in ("cff-version:", "title:", "message:", "authors:"):
        if not re.search(rf"^{re.escape(field)}", text, flags=re.MULTILINE):
            errors.append(f"[citation] CITATION.cff missing required field '{field[:-1]}'.")


def check_publication_frontmatter(root: Path, errors: list[str]) -> None:
    for series_dir in SERIES_DIRS:
        base = root / series_dir
        if not base.is_dir():
            errors.append(f"[structure] missing required series directory '{series_dir}/'.")
            continue
        for md_file in sorted(base.rglob("*.md")):
            if md_file == base / "README.md":
                continue
            rel = md_file.relative_to(root)
            # Only enforce frontmatter on top-level publication records or folder README.md
            if md_file.name != "README.md" and md_file.parent != base:
                continue
            text = md_file.read_text(encoding="utf-8")
            if not text.startswith("---\n"):
                errors.append(
                    f"[frontmatter] {rel}: publication document must start with YAML frontmatter ('---')."
                )
                continue
            end_idx = text.find("\n---", 4)
            if end_idx == -1:
                errors.append(f"[frontmatter] {rel}: unclosed YAML frontmatter block.")
                continue
            header = text[4:end_idx]
            for key in REQUIRED_FRONTMATTER_KEYS:
                if not re.search(rf"^{re.escape(key)}:", header, flags=re.MULTILINE):
                    errors.append(f"[frontmatter] {rel}: missing required key '{key}'.")


def validate_repo(root: Path = REPO_ROOT) -> tuple[int, list[str]]:
    errors: list[str] = []
    files = iter_repo_files(root)

    check_file_hygiene(root, files, errors)
    check_markdown_files(root, files, errors)
    readme_text = check_root_readme_markers(root, errors)
    check_registry(root, readme_text, errors)
    check_json_files(root, files, errors)
    check_citation_cff(root, errors)
    check_publication_frontmatter(root, errors)

    return len(files), errors


def main() -> int:
    file_count, errors = validate_repo(REPO_ROOT)

    if errors:
        print(f"Archive validation FAILED with {len(errors)} error(s):\n", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"Archive validation PASSED ({file_count} files checked, 0 errors).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
