# Verification — BeeStack: An Evidence-Typed Scaffold for Whole-Colony Honeybee Simulation

Run these checks from a clean development checkout:

```bash
uv sync --locked --all-extras
uv run --no-sync pytest --cov=src --cov-report=term-missing -q
python scripts/check_versioning.py --root .
python scripts/build_api_docs.py --check
python scripts/standard_render_manuscript.py --root . --validate-only
python scripts/check_compliance.py --root .
```

| Surface | Verified by |
| --- | --- |
| Repository tests | `uv run --no-sync pytest --cov=src --cov-report=term-missing -q` |
| CI workflows | `.github/workflows/ci.yml` |
| Manuscript sources | `python scripts/standard_render_manuscript.py --root . --validate-only` (and render/check when applicable) |
| API docs freshness | `python scripts/build_api_docs.py --check` |
| Version consistency | `python scripts/check_versioning.py --root .` |
| Standard conformance | `python scripts/check_compliance.py --root .` |

## What this proves

The checks establish that the code tests pass in the documented environment,
that `docs/manuscript/` sources are complete and have no unresolved
placeholders, that `docs/api/index.md` matches the generated source index,
that planned version `2026.12.31` agrees across package metadata, citation, and
changelog, and that all required docxology public-repository standard surfaces
exist. They do not independently validate scientific claims or external
services; repository-specific evidence and limitations live in `docs/` and the
manuscript.
