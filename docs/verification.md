# Verification — BeeStack: An Evidence-Typed Scaffold for Whole-Colony Honeybee Simulation

Run these checks from a clean development checkout:

```bash
uv sync --locked --all-extras
uv run --no-sync pytest --cov=src --cov-report=term-missing -q
uv run --no-sync python scripts/check_versioning.py --root .
uv run --no-sync python scripts/build_api_docs.py --check
uv run --no-sync python scripts/standard_render_manuscript.py --root . --validate-only
uv run --no-sync python scripts/check_compliance.py --root .
```

| Surface | Verified by |
| --- | --- |
| Repository tests | `uv run --no-sync pytest --cov=src --cov-report=term-missing -q` |
| CI workflows | `.github/workflows/ci.yml` |
| Manuscript sources | `uv run --no-sync python scripts/standard_render_manuscript.py --root . --validate-only` (and render/check when applicable) |
| API docs freshness | `uv run --no-sync python scripts/build_api_docs.py --check` |
| Version consistency | `uv run --no-sync python scripts/check_versioning.py --root .` |
| Standard conformance | `uv run --no-sync python scripts/check_compliance.py --root .` |

## What this proves

The checks establish that the code tests pass in the documented environment,
that `docs/manuscript/` sources are complete and have no unresolved
placeholders, that `docs/api/index.md` matches the generated source index,
that planned version `2026.12.31` agrees across package metadata, citation, and
changelog, and that all required docxology public-repository standard surfaces
exist. They do not independently validate scientific claims or external
services; repository-specific evidence and limitations live in `docs/` and the
manuscript.

The project reader writes its retained manifest to `output/reader/render_manifest.json`.
Use `uv run --no-sync python scripts/standard_render_manuscript.py --check`
after rendering. The vendored compliance checker still looks in
`output/manuscript/` for its recommended generic manifest. Leave that directory
to native hydration and verify the retained reader separately.

For a full documentation audit, follow the [full verification sequence](../README.md#full-verification).
After the native bootstrap PDF, generate and check the [retained reader](guides/manuscript-rendering.md)
before running signposting and the audit. The audit checks the reader manifest
and the generated directory needs its own guides.
