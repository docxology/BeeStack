# docs/api/ — agent guidance

- Treat `docs/api_reference.md` as the detailed public API reference and keep
  this directory as the routing index for the typed layers.
- Any new public module, class or entry point must be added to both the
  layer table in `README.md` and `docs/api_reference.md`.
- Do not hand-edit generated outputs; keep API descriptions consistent with
  the source docstrings and the canonical tests.
- Verify local Markdown links resolve before committing.
