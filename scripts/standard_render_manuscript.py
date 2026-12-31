#!/usr/bin/env python3
"""Validate or render BeeStack's historical reader with its original edition identity."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
from pathlib import Path

from _docxology_standard.manuscript import (
    DEFAULT_OUTPUT_DIR,
    RENDER_SCHEMA,
    SOURCE_DATE_EPOCH,
    check_manuscript,
    load_config,
    manuscript_dir,
    validate_manuscript,
)
from beestack.retained_reader import prepare_reader, verify_reader

ROOT = Path(__file__).resolve().parents[1]
FILTER = Path(__file__).resolve().with_name("manuscript_crossrefs.lua")


def _print(checks: list[dict[str, str]]) -> int:
    failed = 0
    for item in checks:
        print(f"[{item['status'].upper()}] {item['check']}: {item['detail']}")
        failed += item["status"] == "fail"
    return int(bool(failed))


def _render(out: Path, base: Path, text: str, metadata: dict, formats: list[str]) -> None:
    if not formats or set(formats) - {"md", "html", "pdf"}:
        raise ValueError("Choose md, html or pdf")
    out.mkdir(parents=True, exist_ok=True)
    source = out / "_combined_manuscript.md"
    source.write_text(text, encoding="utf-8")
    files = [source]
    renderers = {"md": "builtin-concat"}
    for fmt in ("html", "pdf"):
        if fmt not in formats:
            continue
        target = out / f"manuscript.{fmt}"
        if fmt == "html":
            supported = subprocess.check_output(["pandoc", "--help"], text=True)
            math = "--math-method=mathml" if "--math-method" in supported else "--mathml"
            options = ["--to=html5", math]
        else:
            options = ["--pdf-engine=xelatex", "-V", "geometry:margin=1in", "-V", "fontsize=11pt"]
        subprocess.run(
            [
                "pandoc",
                source.name,
                "--standalone",
                "--from=markdown",
                f"--lua-filter={FILTER}",
                "--citeproc",
                "--fail-if-warnings",
                f"--bibliography={base / 'references.bib'}",
                "--metadata",
                f"title={metadata['title']}",
                *options,
                "-o",
                target.name,
            ],
            cwd=out,
            env={**os.environ, "SOURCE_DATE_EPOCH": SOURCE_DATE_EPOCH},
            check=True,
        )
        renderers[fmt] = "pandoc+lua+citeproc" + ("+xelatex" if fmt == "pdf" else "")
        files.append(target)
    manifest = {
        "schema": RENDER_SCHEMA,
        **metadata,
        "formats": formats,
        "renderers": renderers,
        "outputs": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files},
        "skipped": [],
    }
    verify_reader(manifest, metadata, text, out)
    (out / "render_manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--formats", default="md,html,pdf")
    parser.add_argument("--check", action="store_true", help="verify the existing reader")
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    out = (args.output_dir or root / DEFAULT_OUTPUT_DIR).resolve()
    try:
        if _print(validate_manuscript(root)):
            return 1
        base = manuscript_dir(root)
        text, metadata = prepare_reader(base, load_config(root), out, FILTER)
        if args.validate_only:
            return 0
        if not args.check:
            _render(
                out, base, text, metadata, [f.strip() for f in args.formats.split(",") if f.strip()]
            )
        if _print(check_manuscript(root, out)):
            return 1
        manifest = json.loads((out / "render_manifest.json").read_text(encoding="utf-8"))
        verify_reader(manifest, metadata, text, out)
        print(f"Verified retained manuscript {metadata['version']} for {manifest['formats']}")
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as error:
        print(f"Retained manuscript error: {error}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
