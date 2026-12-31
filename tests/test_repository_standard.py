"""Repository-standard conformance tests for BeeStack."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_required_standard_docs_exist() -> None:
    for rel in (
        "docs/README.md",
        "docs/documentation-index.md",
        "docs/repository-standard.md",
        "docs/verification.md",
        "docs/manuscript/README.md",
        "docs/manuscript/config.yaml",
        "docs/manuscript/references.bib",
        "docs/api/README.md",
        "docs/api/index.md",
        "CONTRIBUTING.md",
        "CHANGELOG.md",
        "CITATION.cff",
    ):
        assert (ROOT / rel).is_file() and (ROOT / rel).stat().st_size > 0, rel


def test_documentation_index_lists_the_current_numbered_sections_once() -> None:
    docs = ROOT / "docs"
    index = (docs / "documentation-index.md").read_text(encoding="utf-8")
    linked = re.findall(r"\]\(manuscript/([0-9]{2}_[^/)]+\.md)\)", index)
    sections = sorted(path.name for path in (docs / "manuscript").glob("[0-9][0-9]_*.md"))
    assert sections and linked == sections


def test_resolved_manuscript_snapshot_is_complete() -> None:
    text = (ROOT / "docs/manuscript/config.yaml").read_text(encoding="utf-8")
    names = re.findall(r"- (resolved/[^\s]+)", text)
    assert names
    pattern = re.compile(r"\{\{[^{}]+\}\}|<<[A-Z][A-Z0-9_]+>>")
    for name in names:
        content = (ROOT / "docs/manuscript" / name).read_text(encoding="utf-8")
        assert content.strip() and not pattern.search(content), name


def test_version_alignment() -> None:
    assert "2.0.0" in (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert re.search(r"^##\s+\[?2\.0\.0\b", changelog, re.M)
