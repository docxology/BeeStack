from __future__ import annotations

import json
import sys
from pathlib import Path

from beestack.body.flybody_scene import _write_scene_readmes  # noqa: PLC2701
from beestack.documentation_audit import (
    audit_documentation,
    documentation_audit_markdown,
    signposted_directories,
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_ROOT = PROJECT_ROOT / "scripts"
if str(SCRIPT_ROOT) not in sys.path:
    sys.path.insert(0, str(SCRIPT_ROOT))

from beestack.documentation_signpost import (  # noqa: E402
    write_project_readiness_review,
    write_signposts,
)


def test_signpost_writer_excludes_caches_and_creates_context(tmp_path: Path) -> None:
    for directory in (
        ".git/hooks",
        ".mypy_cache/3.11",
        ".venv/lib",
        ".pytest_cache/v",
        ".ruff_cache",
        ".uv-cache/sdists-v9",
        "htmlcov",
        ".mplconfig",
        "src/beestack/body",
        "src/beestack/digital_twin",
        "output/animations/flybody_bee/assets",
        "output/animations/flybody_scenes/waggle",
        "output/llm",
        "output/figures",
        "output/figures/empirical",
        "output/figures/methods",
        "output/figures/research",
        "output/figures/renders",
        "output/pdf",
        "output/slides",
        "output/web",
        "output/reports",
        "output/data/empirical_sources/example-dataset/files",
        "output/diagnostics/walk_probe/assets",
    ):
        (tmp_path / directory).mkdir(parents=True)

    result = write_signposts(tmp_path)

    assert result.passed
    assert "output/animations/flybody_bee/assets/README.md" in result.readme_written
    assert "output/animations/flybody_scenes/waggle/README.md" in result.readme_written
    assert "output/llm/README.md" in result.readme_written
    assert "output/figures/empirical/README.md" in result.readme_written
    assert "output/pdf/README.md" in result.readme_written
    assert not (tmp_path / ".git" / "README.md").exists()
    assert not (tmp_path / ".venv" / "README.md").exists()
    assert not (tmp_path / ".uv-cache" / "README.md").exists()
    asset_readme = (
        tmp_path / "output" / "animations" / "flybody_bee" / "assets" / "README.md"
    ).read_text(encoding="utf-8")
    asset_agents = (
        tmp_path / "output" / "animations" / "flybody_bee" / "assets" / "AGENTS.md"
    ).read_text(encoding="utf-8")
    assert "Copied FlyBody OBJ/XML assets" in asset_readme
    assert "Generated or downloaded artifact area" in asset_agents
    llm_readme = (tmp_path / "output" / "llm" / "README.md").read_text(encoding="utf-8")
    figures_readme = (tmp_path / "output" / "figures" / "README.md").read_text(encoding="utf-8")
    empirical_agents = (tmp_path / "output" / "figures" / "empirical" / "AGENTS.md").read_text(
        encoding="utf-8"
    )
    slides_agents = (tmp_path / "output" / "slides" / "AGENTS.md").read_text(encoding="utf-8")
    reports_readme = (tmp_path / "output" / "reports" / "README.md").read_text(encoding="utf-8")
    scene_readme = (
        tmp_path / "output" / "animations" / "flybody_scenes" / "waggle" / "README.md"
    ).read_text(encoding="utf-8")
    pdf_agents = (tmp_path / "output" / "pdf" / "AGENTS.md").read_text(encoding="utf-8")
    mpl_agents = (tmp_path / ".mplconfig" / "AGENTS.md").read_text(encoding="utf-8")
    twin_readme = (tmp_path / "src" / "beestack" / "digital_twin" / "README.md").read_text(
        encoding="utf-8"
    )
    assert "LLM-assisted research notes" in llm_readme
    assert "manuscript-primary PNGs" in figures_readme
    assert "split companion relationships" in figures_readme
    assert "*_data.json plot-data files" in empirical_agents
    assert "canonical manuscript source" in slides_agents
    assert "visual inventories" in reports_readme
    assert "visual-quality QA payloads" in reports_readme
    assert "Strict FlyBody Scene: waggle" in scene_readme
    assert "Local export artifact area" in pdf_agents
    assert "Matplotlib support area" in mpl_agents
    assert "Digital-twin readiness catalog" in twin_readme

    second = write_signposts(tmp_path)
    assert second.readme_written == ()
    assert second.agents_written == ()


def test_signposted_directories_ignores_local_tooling_hidden_dirs(tmp_path: Path) -> None:
    for directory in (".agentastic", ".idea", ".vscode", ".github", "src/beestack"):
        (tmp_path / directory).mkdir(parents=True)

    relative = {
        directory.relative_to(tmp_path).as_posix() for directory in signposted_directories(tmp_path)
    }

    assert "." in relative
    assert ".github" in relative
    assert "src/beestack" in relative
    assert ".agentastic" not in relative
    assert ".idea" not in relative
    assert ".vscode" not in relative


def test_audit_keeps_source_relative_guide_links_working_from_reports(tmp_path: Path) -> None:
    docs = tmp_path / "docs"
    reports = tmp_path / "output/reports"
    docs.mkdir()
    reports.mkdir(parents=True)
    (docs / "README.md").write_text(
        (PROJECT_ROOT / "docs/README.md").read_text(encoding="utf-8"), encoding="utf-8"
    )
    (tmp_path / "README.md").write_text(
        "Reduced [guide](docs/overview.md#model) and [web](https://example.org/guide).\n"
        "![Reduced witness](../figures/witness.png)\n",
        encoding="utf-8",
    )
    markdown = documentation_audit_markdown(audit_documentation(tmp_path))
    for name in ("empirical_beebrain.md", "flybody_integration.md", "visualization_gallery.md"):
        assert f"](../../docs/{name})" in markdown
        assert (PROJECT_ROOT / "docs" / name).is_file()
    assert "[guide](../../docs/overview.md#model)" in markdown
    assert "[web](https://example.org/guide)" in markdown
    assert "![Reduced witness](../figures/witness.png)" in markdown


def test_documentation_audit_ignores_template_snapshot_only_outputs(tmp_path: Path) -> None:
    (tmp_path / "docs").mkdir()
    (tmp_path / "output" / "manuscript").mkdir(parents=True)
    (tmp_path / "docs" / "template_snapshot.md").write_text(
        "Open `output/web/index.html` and `output/reports/validation_report.json`.\n"
        "Also check `output/reports/ordinary_missing.json`.\n",
        encoding="utf-8",
    )

    audit = audit_documentation(tmp_path)

    assert "output/web/index.html" not in audit.missing_output_paths
    assert "output/reports/validation_report.json" not in audit.missing_output_paths
    assert "output/reports/ordinary_missing.json" in audit.missing_output_paths


def test_documentation_audit_reports_missing_signposts_and_outputs(tmp_path: Path) -> None:
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "manuscript").mkdir()
    (tmp_path / "scripts").mkdir()
    (tmp_path / "src" / "beestack" / "body").mkdir(parents=True)
    (tmp_path / "output" / "manuscript").mkdir(parents=True)
    (tmp_path / "README.md").write_text(
        "\n".join(
            [
                "# BeeStack",
                "Use `uv run python scripts/missing.py`.",
                "See https://example.org/source and output/reports/missing.md.",
                "This is reduced and empirical, not a full simulator.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    (tmp_path / "src" / "beestack" / "body" / "README.md").write_text(
        "Nested signpost reference to output/reports/nested_missing.md.\n",
        encoding="utf-8",
    )
    (tmp_path / "src" / "beestack" / "body" / "AGENTS.md").write_text(
        "Nested signpost guidance.\n",
        encoding="utf-8",
    )

    audit = audit_documentation(tmp_path)

    assert not audit.passed
    assert "output/reports/missing.md" in audit.missing_output_paths
    assert "output/reports/nested_missing.md" in audit.missing_output_paths
    assert "." in audit.missing_agents_dirs
    assert "docs" in audit.missing_readme_dirs
    assert not audit.signposting_passed
    markdown = documentation_audit_markdown(audit)
    assert "Missing README Files" in markdown
    assert "Missing AGENTS Files" in markdown


def test_flybody_scene_writer_preserves_complete_signposts(tmp_path: Path) -> None:
    scene_dir = tmp_path / "output" / "animations" / "flybody_scenes" / "waggle"

    _write_scene_readmes(scene_dir, "waggle")

    parent_readme = scene_dir.parent.joinpath("README.md").read_text(encoding="utf-8")
    scene_agents = scene_dir.joinpath("AGENTS.md").read_text(encoding="utf-8")
    assert "Strict FlyBody Scene Outputs" in parent_readme
    assert "- Scope:" in parent_readme
    assert "- Regenerate: uv run python scripts/generate_animations.py" in parent_readme
    assert "Generated strict FlyBody/MuJoCo scene area" in scene_agents
    assert "Regeneration command: uv run python scripts/generate_animations.py" in scene_agents


def test_project_readiness_review_uses_signposting_and_known_gaps(tmp_path: Path) -> None:
    (tmp_path / "output" / "reports").mkdir(parents=True)
    write_signposts(tmp_path)
    (tmp_path / "output" / "reports" / "documentation_audit.json").write_text(
        json.dumps(
            {
                "passed": True,
                "docs_checked": 9,
                "missing_output_paths": [],
                "missing_readme_dirs": [],
                "missing_agents_dirs": [],
            }
        ),
        encoding="utf-8",
    )
    (tmp_path / "output" / "reports" / "beestack_research_report.json").write_text(
        json.dumps(
            {
                "known_gaps": [
                    "Mass and inertia are represented conservatively, not yet validated.",
                    "Full nectar landscape seasonality remains a future adapter layer.",
                ]
            }
        ),
        encoding="utf-8",
    )

    json_path, md_path = write_project_readiness_review(tmp_path)
    payload = json.loads(json_path.read_text(encoding="utf-8"))

    assert payload["passed"]
    assert payload["signposting"]["passed"]
    assert payload["research_known_gaps"]
    assert payload["prioritized_improvements"][0]["priority"] >= 1
    assert "BeeStack Project Readiness Review" in md_path.read_text(encoding="utf-8")


def test_github_dir_uses_github_md_signpost(tmp_path: Path) -> None:
    (tmp_path / ".github" / "workflows").mkdir(parents=True)
    result = write_signposts(tmp_path)
    assert ".github/GITHUB.md" in result.readme_written
    assert ".github/workflows/README.md" in result.readme_written
    assert not (tmp_path / ".github" / "README.md").exists()
    assert (tmp_path / ".github" / "GITHUB.md").is_file()
