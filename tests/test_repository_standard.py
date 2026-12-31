"""Repository-standard conformance tests for BeeStack."""

import json
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest
import yaml

from beestack import __version__
from beestack.retained_reader import verify_reader_html
from beestack.template_snapshot import write_template_snapshot_metadata
from beestack.version import MANUSCRIPT_VERSION, PACKAGE_VERSION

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
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text())
    config = yaml.safe_load((ROOT / "docs/manuscript/config.yaml").read_text())
    citation = yaml.safe_load((ROOT / "CITATION.cff").read_text())
    package = pyproject["project"]["version"]
    assert package == __version__ == PACKAGE_VERSION == MANUSCRIPT_VERSION
    assert config["paper"]["version"] == citation["version"] == package
    assert pyproject["project"]["license"] == citation["license"] == "MIT"
    assert (
        json.loads((ROOT / "codemeta.json").read_text())["license"]
        == "https://spdx.org/licenses/MIT"
    )
    assert json.loads((ROOT / "codemeta.json").read_text())["version"] == package
    assert "date-released" not in citation
    assert config["publication"]["doi"] == ""
    assert config["publication"]["release_status"] == "unreleased"
    assert config["publication"]["intended_version"] == package
    assert config["retained_snapshot"]["package_version"] == "2.0.0"
    assert config["retained_snapshot"]["manuscript_version"] == "2.0"
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert re.search(r"^##\s+\[?2\.0\.0\b", changelog, re.M)
    assert f"## [{package}] (planned)" in changelog


def test_retained_reader_uses_original_identity_and_images(tmp_path: Path) -> None:
    base = tmp_path / "docs/manuscript"
    shutil.copytree(ROOT / "docs/manuscript", base)
    cli = [
        sys.executable,
        str(ROOT / "scripts/standard_render_manuscript.py"),
        "--root",
        str(tmp_path),
    ]
    subprocess.run([*cli, "--formats", "md"], check=True)
    out = tmp_path / "output/reader"
    assert not (tmp_path / "output/manuscript").exists()
    subprocess.run([*cli, "--check"], check=True)
    manifest = json.loads((out / "render_manifest.json").read_text())
    record = manifest["retained_snapshot"]
    assert manifest["version"] == record["manuscript_version"] == "2.0"
    assert record["package_version"] == "2.0.0"
    assert record["source_commit"] == "a911eb0781726e5a036386a6e78bc04702b8dcb4"
    assert (
        record["inventory_sha256"]
        == "7f178048ec26b0bafbe522822b3fbfbf0a1f875c85a10893e5df4b158481ba1b"
    )
    assert manifest["development_version"] == MANUSCRIPT_VERSION
    assert len(manifest["sources"]) == 18
    text = (out / "_combined_manuscript.md").read_text()
    links = re.findall(r"\]\(([^)]+\.png)\)", text)
    assert len(links) == 33
    for link in links:
        figure = (out / link).resolve()
        assert figure.is_file() and figure.is_relative_to((base / "figures").resolve())

    config_path = base / "config.yaml"
    original = config_path.read_text()
    config = yaml.safe_load(original)
    for field in ("package_version", "manuscript_version"):
        changed = dict(config["retained_snapshot"], **{field: PACKAGE_VERSION})
        config_path.write_text(yaml.safe_dump(dict(config, retained_snapshot=changed)))
        assert subprocess.run([*cli, "--validate-only"]).returncode == 1
    config_path.write_text(original)
    config["files"].reverse()
    config_path.write_text(yaml.safe_dump(config))
    assert subprocess.run([*cli, "--check"]).returncode == 1


def test_canonical_figure_paths_survive_hydration() -> None:
    count = 0
    for section in (ROOT / "docs/manuscript").glob("[0-9][0-9]_*.md"):
        for target in re.findall(r"\]\(([^)]+\.png)\)", section.read_text()):
            canonical = (section.parent / target).resolve()
            assert canonical.is_file() and canonical.is_relative_to(ROOT / "output/figures")
            assert (ROOT / "output/manuscript" / target).resolve() == canonical
            count += 1
    assert count == 33


def test_historical_html_resolves_references_or_refuses_missing_renderer(tmp_path: Path) -> None:
    cli = [
        sys.executable,
        str(ROOT / "scripts/standard_render_manuscript.py"),
        "--root",
        str(ROOT),
        "--output-dir",
        str(tmp_path),
    ]
    result = subprocess.run([*cli, "--formats", "md,html"])
    if shutil.which("pandoc") is None:
        assert result.returncode != 0
        assert not (tmp_path / "render_manifest.json").exists()
        return
    result.check_returncode()
    subprocess.run([*cli, "--check"], check=True)
    page = tmp_path / "manuscript.html"
    html = page.read_text()
    assert html.count('href="#fig:') == 48
    assert html.count('href="#sec:') == 28
    assert html.count('id="ref-') == 88
    assert "[@" not in html
    text = (tmp_path / "_combined_manuscript.md").read_text()
    with pytest.raises(ValueError, match="cross-references"):
        verify_reader_html(text + "\n\n[@sec:missing]\n", page)


def test_template_snapshot_resolves_canonical_and_legacy_image_paths(tmp_path: Path) -> None:
    source = ROOT / "docs/manuscript"
    inputs = tmp_path / "docs/manuscript"
    output = tmp_path / "output"
    for directory in (inputs, output / "data", output / "manuscript"):
        directory.mkdir(parents=True)
    variables = json.loads((ROOT / "output/data/manuscript_variables.json").read_bytes())
    canonical = sorted(source.glob("[0-9][0-9]_*.md"))
    assert len(canonical) == 18
    for page in canonical:
        for path in re.findall(r"\]\(\.\./\.\./output/(figures/[^ )]+\.png)\)", page.read_text()):
            dest = output / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            for suffix in (".png", ".json"):
                shutil.copyfile(
                    (ROOT / "output" / path).with_suffix(suffix), dest.with_suffix(suffix)
                )
    inventories = []
    for pages in (canonical, sorted((source / "resolved").glob("[0-9][0-9]_*.md"))):
        for page in pages:
            shutil.copyfile(page, inputs / page.name)
        shutil.copyfile(source / "config.yaml", output / "manuscript/config.yaml")
        write_template_snapshot_metadata(tmp_path, variables)
        inventories.append(json.loads((output / "figures/figure_registry.json").read_bytes()))
    assert len(inventories[0]) == 33
    assert inventories[0] == inventories[1]
    for label, row in inventories[0].items():
        assert row["label"] == label
        assert (tmp_path / row["path"]).is_file()
        sidecar = json.loads((tmp_path / row["generated_by"]).read_bytes())
        assert sidecar["figure_path"] == row["path"]
        assert sidecar["manuscript_label"] == label
    # Removing a real input in the temporary copy must invalidate the snapshot.
    (tmp_path / next(iter(inventories[0].values()))["path"]).rename(tmp_path / "missing.png")
    with pytest.raises(ValueError, match="Missing or invalid archived figure"):
        write_template_snapshot_metadata(tmp_path, variables)


def test_api_index_reads_project_version(tmp_path: Path) -> None:
    script = tmp_path / "scripts/build_api_docs.py"
    script.parent.mkdir()
    (tmp_path / "docs/api").mkdir(parents=True)
    (tmp_path / "src/beestack").mkdir(parents=True)
    shutil.copyfile(ROOT / "scripts/build_api_docs.py", script)
    shutil.copyfile(ROOT / "src/beestack/version.py", tmp_path / "src/beestack/version.py")
    project = (ROOT / "pyproject.toml").read_text()
    for version in (PACKAGE_VERSION, "2027.01.01"):
        (tmp_path / "pyproject.toml").write_text(project.replace(PACKAGE_VERSION, version))
        subprocess.run([sys.executable, str(script), "--write"], check=True)
        assert f"Package version: `{version}`" in (tmp_path / "docs/api/index.md").read_text()
