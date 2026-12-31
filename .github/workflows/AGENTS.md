# .github/workflows

Keep workflow steps conservative and aligned with local commands. Do not add
network-heavy full empirical downloads to routine CI; use metadata-only fetches,
assemble-only report generation after prerequisite scripts, digital-twin
readiness checks, and generated-report audits.

Keep bounded temporary-project regression inputs separate from the full installed-
CLI production gate. Native-runtime diagnostics must not skip tests, relax
coverage, replace physics, or silently extend the job's hard bound.

Produce and check the retained reader before signposting the generated
directories and auditing the output references. Preserve the native PDF
bootstrap and final publication gates.

Keep native-tool APT sources job-local and per-command. Preserve Ubuntu archive
signature verification, the runner's codename, and every required package; never
rewrite host source configuration or turn off authentication to repair transport.

- Canonical source: This directory's files are source-of-truth unless local guidance says otherwise.
- Regeneration command: n/a
