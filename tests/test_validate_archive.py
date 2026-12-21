"""Unit tests for scripts/validate_archive.py (zero external dependencies)."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import validate_archive as va  # noqa: E402


def build_minimal_valid_repo(root: Path) -> None:
    for series_dir in va.SERIES_DIRS:
        d = root / series_dir
        d.mkdir(parents=True, exist_ok=True)
        extra = "`VMR-2026-001`" if series_dir == "working-papers" else ""
        (d / "README.md").write_text(f"# {series_dir}\n\n{extra}\n", encoding="utf-8")

    (root / "registry").mkdir(parents=True, exist_ok=True)
    registry = {
        "schema_version": "1.0",
        "organization": "Vanderholt Magna Research",
        "repository": "https://github.com/Vanderholt-Magna-Research-Organization/reports",
        "last_updated": "2026-12-21",
        "publications": [
            {
                "id": "VMR-2026-001",
                "title": None,
                "project": "3I",
                "series": "Working Paper",
                "authors": [],
                "version": "0.1-draft",
                "status": "Draft",
                "review_type": None,
                "verification_tier": None,
                "reserved_date": "2026-12",
                "published_date": None,
                "repository": None,
                "commit_sha": None,
                "path": None,
                "external_archive": None,
                "sha256": None,
                "supersedes": None,
                "notes": "Reserved.",
            }
        ],
    }
    (root / "registry" / "publications.json").write_text(
        json.dumps(registry, indent=2), encoding="utf-8"
    )
    (root / "README.md").write_text(
        "# Reports\n\n"
        "<!-- LATEST_START -->\n"
        "VMR-2026-001\n"
        "<!-- LATEST_END -->\n\n"
        "## Index\n\n"
        "See [Working Papers](working-papers/README.md) or [Index](#index).\n",
        encoding="utf-8",
    )
    (root / "CITATION.cff").write_text(
        'cff-version: 1.2.0\ntitle: "Test"\nmessage: "Cite"\nauthors:\n  - name: "VMR"\n',
        encoding="utf-8",
    )


class ValidateArchiveTests(unittest.TestCase):
    def test_minimal_valid_repo_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            build_minimal_valid_repo(root)
            _, errors = va.validate_repo(root)
            self.assertEqual(errors, [])

    def test_malformed_two_backtick_fence_detected(self) -> None:
        errs: list[str] = []
        va.strip_fenced_blocks_and_check("``powershell\necho hi\n", Path("a.md"), errs)
        self.assertTrue(any("two-backtick" in e for e in errs))

    def test_unclosed_fence_detected(self) -> None:
        errs: list[str] = []
        va.strip_fenced_blocks_and_check("```bash\necho hi\n", Path("a.md"), errs)
        self.assertTrue(any("unclosed code fence" in e for e in errs))

    def test_bare_hash_placeholder_link_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            build_minimal_valid_repo(root)
            (root / "video-reports" / "README.md").write_text(
                "# Video Reports\n\n[Watch](#)\n", encoding="utf-8"
            )
            _, errors = va.validate_repo(root)
            self.assertTrue(any("bare placeholder" in e for e in errors))

    def test_broken_heading_anchor_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            build_minimal_valid_repo(root)
            readme = root / "README.md"
            readme.write_text(
                readme.read_text(encoding="utf-8") + "\nSee [Missing](#does-not-exist).\n",
                encoding="utf-8",
            )
            _, errors = va.validate_repo(root)
            self.assertTrue(any("does-not-exist" in e for e in errors))

    def test_series_readme_missing_registry_id_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            build_minimal_valid_repo(root)
            (root / "working-papers" / "README.md").write_text(
                "# Working Papers\n", encoding="utf-8"
            )
            _, errors = va.validate_repo(root)
            self.assertTrue(any("working-papers/README.md" in e for e in errors))

    def test_raw_video_file_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            build_minimal_valid_repo(root)
            (root / "video-reports" / "sample.mp4").write_bytes(b"fake")
            _, errors = va.validate_repo(root)
            self.assertTrue(any("raw video file" in e for e in errors))

    def test_publication_missing_frontmatter_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            build_minimal_valid_repo(root)
            (root / "technical-notes" / "VMR-2026-009-note.md").write_text(
                "# No Frontmatter\n", encoding="utf-8"
            )
            _, errors = va.validate_repo(root)
            self.assertTrue(any("frontmatter" in e for e in errors))

    def test_published_entry_requires_metadata(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            build_minimal_valid_repo(root)
            reg_path = root / "registry" / "publications.json"
            reg = json.loads(reg_path.read_text(encoding="utf-8"))
            reg["publications"][0]["status"] = "Published"
            reg_path.write_text(json.dumps(reg), encoding="utf-8")
            _, errors = va.validate_repo(root)
            self.assertTrue(any("Published record must have a title" in e for e in errors))
            self.assertTrue(any("Published record must list authors" in e for e in errors))
            self.assertTrue(any("Published record must set published_date" in e for e in errors))
            self.assertTrue(any("Published record must set path" in e for e in errors))

    def test_artifact_manifest_validation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            build_minimal_valid_repo(root)
            wp_dir = root / "working-papers" / "VMR-2026-001-study"
            wp_dir.mkdir(parents=True)
            (wp_dir / "README.md").write_text(
                "---\n"
                'id: "VMR-2026-001"\n'
                'title: "Study"\n'
                "authors:\n  - Author\n"
                'project: "3I"\n'
                'series: "Working Paper"\n'
                'version: "0.1-draft"\n'
                'date: "2026-12-21"\n'
                'status: "Draft"\n'
                "---\n\n# Study\n",
                encoding="utf-8",
            )
            (wp_dir / "artifact-manifest.json").write_text(
                json.dumps(
                    {
                        "schema_version": "1.0",
                        "publication_id": "VMR-2026-001",
                        "version": "1.0",
                        "generated_date": "2026-12-21",
                        "external_root": "gdrive:test/",
                        "artifacts": [{"role": "bad-role", "sha256": "not-a-hash"}],
                    }
                ),
                encoding="utf-8",
            )
            _, errors = va.validate_repo(root)
            self.assertTrue(any("invalid role" in e for e in errors))
            self.assertTrue(any("invalid sha256" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
