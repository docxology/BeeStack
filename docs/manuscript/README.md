# Manuscript

The manuscript is written as modular, numbered markdown sections with
template-style variable tokens. Each section should make one narrow claim:
scholarship, claim ledger, source provenance, evidence-typed architecture,
grouped methods, empirical data, validation, results, synthesis, discussion,
limitations, roadmap, reproducibility, or governance. Run:

```bash
uv run python scripts/analysis_pipeline.py
uv run python scripts/z_generate_manuscript_variables.py
```

Resolved copies are written to `output/manuscript/`.
The hydration script resolves the complete source set before writing generated
sections. Failed token resolution preserves the previous output. Stale sections
are removed only after the current sections have been resolved and written;
this is not an atomic transaction across all output files.

The development PDF uses a compact layout. The `includefoot` option in
`metadata.geometry` reserves space for page numbers within the page.

For section roles, figure-callout rules, claim tiers, and the review checklist,
see the [manuscript development guide](../../docs/manuscript_development.md). For every number derived from code,
configuration, or generated reports, prefer a supported template token over a
literal value. For every fidelity claim, state whether the evidence is strict
FlyBody/MuJoCo, empirical reduced, reduced validated, or diagnostic/schematic.

Configured timing targets are not proof of executed cadence: the reduced loop
selects a policy each control tick and does not substep MuJoCo. Reproducibility
claims must identify the actual compared outputs and environment, not promise
byte-identical rendering or timestamped reports from a shared seed alone.
Optional template-bank diagnostics are N/A without supplied compatible templates;
neither a missing odor label nor missing alignment is an empirical selection.

Primary-source identity evidence and unresolved retrieval gaps are retained in
`output/reports/workflowz_source_verification.json`. Its registry observations
do not establish manuscript claim validity or biological validation; consult
the recorded scope limits before reusing a citation.

The [offline snapshot build](../../docs/template_snapshot.md) replays the retained variables and published figure sidecars with the pinned Template runner. Use the native renderer for release sealing.

## Public-repository standard snapshot

The numbered sections with tokens are the canonical hydration inputs.
The standard validator and renderer use the `resolved/` snapshot listed
in `config.yaml`. This retained edition predates the synthetic deposition
update. The archived graph and final fraction describe a seed-only run.
Neither ordinary hydration nor the offline replay updates `resolved/`.
Use newly generated, matching records and figures to evaluate a new run.

The planned package and paper version is `2026.12.31`. The standard
reader instead uses software `2.0.0` and manuscript `2.0` from
[the retained source](https://github.com/docxology/BeeStack/tree/a911eb0781726e5a036386a6e78bc04702b8dcb4).
The standard manifest records those versions, the source revision and
inventory digest separately from the development version. It verifies the
ordered text, bibliography and [original figures](figures/README.md).
Use the native renderer to build a new edition.

The standard reader writes to `output/reader/` by default. Native hydration
continues to use `output/manuscript/`. From an installed
development environment, build and check the retained edition separately.

```sh
uv run --no-sync python scripts/standard_render_manuscript.py --formats md,html --output-dir output/reader
uv run --no-sync python scripts/standard_render_manuscript.py --check --output-dir output/reader
```

HTML and PDF require Pandoc with the project Lua filter and citation processor.
PDF also requires XeLaTeX. The reader fails on unresolved references.
Keep the output directory with the checkout so relative paths to the pinned
figures remain valid.
