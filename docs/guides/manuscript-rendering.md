# Manuscript rendering

Edit the numbered Markdown sections in [the primary manuscript](../manuscript/README.md).
These sources contain variables. Native hydration writes the current sections
to `output/manuscript/`. Follow the [offline Template replay](../template_snapshot.md)
to render these sources from tracked inputs in a disposable checkout.

## Rebuild the retained reader

The ordered `files` list in [config.yaml](../manuscript/config.yaml) selects
historical sections under [resolved/](../manuscript/resolved/). The standard
reader checks that edition's identity, section text, [bibliography](../manuscript/references.bib)
and [figures](../manuscript/figures/) before rendering. Editing a primary section
does not update this retained edition.

Install `uv` and Pandoc with Lua filter and citation support. From the repository
root, install the locked dependencies, validate the sources, render and check
the result.

```bash
uv sync --locked --all-extras
uv run --no-sync python scripts/standard_render_manuscript.py --root . --validate-only
uv run --no-sync python scripts/standard_render_manuscript.py --root . --formats md,html
uv run --no-sync python scripts/standard_render_manuscript.py --root . --check
```

Open `output/reader/manuscript.html` alongside `_combined_manuscript.md`
and `render_manifest.json` in `output/reader/`. The check compares the
manifest with the inputs and generated files. Keep the repository layout
intact so that image links resolve. To include `manuscript.pdf`, install
XeLaTeX, use `--formats md,html,pdf` and rerun the check. Never hand-edit
rendered files. See the [verification guide](../verification.md) for the
other project checks.

Before a local documentation audit, use the [full verification order](../../README.md#full-verification).
Render and check this reader after the native bootstrap PDF. Then run
`uv run --no-sync python scripts/signpost_project_tree.py` to create the
generated directory guides before auditing.
