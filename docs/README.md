# BeeStack Documentation Index

This directory is the operating manual for BeeStack as a research-engineering
project. Use it alongside the [project overview](../README.md) and the generated reports under `output/reports/`.

- [Canonical manuscript](manuscript/README.md)
- [Pinned PDF and HTML snapshot verification](template_snapshot.md)
- [Project record](ISA.md) and [maintainer backlog](TODO.md)

## Start Here

- [architecture.md](architecture.md): module boundaries, data flow, and stack layering.
- [stack_contracts.md](stack_contracts.md): executable cross-layer contracts and rates.
- [configuration.md](configuration.md): validated YAML knobs in `docs/manuscript/config.yaml`.
- [api_reference.md](api_reference.md): public typed records and pure helper functions.
- [generated_outputs.md](generated_outputs.md): where every major artifact is written.
- [digital_twin_path.md](digital_twin_path.md): concrete path from the current scaffold to a full
  systems-biology colony and population-of-colonies digital twin.
- [research_operations_playbook.md](research_operations_playbook.md): what to run and inspect for each review
  question.
- [baseline_readiness.md](baseline_readiness.md): current Full Snapshot readiness targets, generated
  evidence anchors, and tracked follow-ups.
- [manuscript_development.md](manuscript_development.md): section roles, claim rules, hydration workflow,
  and manuscript review checklist.
- [validation_criteria.md](validation_criteria.md): acceptance criteria for Body, Brain, Mind, Swarm,
  Niche, docs, and manuscript outputs.
- [visualization_gallery.md](visualization_gallery.md): FlyBody 3D, empirical, reduced schematic,
  diagnostic, research-suite, and methods-analysis artifact index.

## BeeBrain Research Operations

- [empirical_beebrain.md](empirical_beebrain.md): curated anatomy/activity source registry and fidelity
  notes.
- [beebrain_data_pipeline.md](beebrain_data_pipeline.md): end-to-end download, parse, validate, analyze,
  visualize, and report workflow.
- [data_acquisition_runbook.md](data_acquisition_runbook.md): operational guidance for full downloads,
  source-bound completion-cache behavior, upstream errors, and bounded intake.
- [troubleshooting.md](troubleshooting.md): common failures and recovery steps.

## Body And Visualization

- [flybody_integration.md](flybody_integration.md): BeeBody's FlyBody render path and modified
  honeybee body plan.
- [animations.md](animations.md): fidelity, cumulative encoded playback clocks, contact sheets,
  accessibility metadata, and programmed-control versus observed-behavior claims.
- `waggle_3d_scenario.md`: strict short and long BeeBody/FlyBody/MuJoCo waggle
  scene method, viewport/shadow profile, artifacts, and validation criteria.
- [visualization_gallery.md](visualization_gallery.md): every GIF/figure/report mapped to backend,
  fidelity, source data, regeneration command, and validation status.

## Project Governance

- [agent_instructions.md](agent_instructions.md): operating rules for future agents.
- [research_operations_playbook.md](research_operations_playbook.md): regeneration tiers, claim tiers, and the
  source-to-manuscript artifact trace pattern.
- [baseline_readiness.md](baseline_readiness.md): current readiness gates and known cleanup targets.
- [spec_review.md](spec_review.md): mapping from the specification to implemented coverage.
- [testing_philosophy.md](testing_philosophy.md): real domain computations, explicit boundary fixtures,
  and the distinction between software verification and biological validation.
- [security_posture.md](security_posture.md): curated-fetch and container/resource controls, provenance,
  retained-data custody, and the limits of the static security audit.
- [signposting.md](signposting.md): directory README/AGENTS coverage and readiness-review rules.

Core generated audits:

- `output/reports/beestack_integrity_review.md`
- `output/reports/documentation_audit.md`
- `output/reports/generated_report_audit.md`
- `output/reports/flybody_contact_physics.md`
- `output/reports/beestack_research_report.md`
- `output/reports/methods_analysis.md`
- `output/reports/stack_synthesis_review.md`
- `output/reports/digital_twin_readiness.md`
- `output/reports/manuscript_figure_index.md`
- `output/reports/project_readiness_review.md`

Network-gated empirical reports such as `output/reports/empirical_analysis.md`
and `output/reports/waggle_follower_analysis.md` are generated only when local
public empirical payloads are present and parseable.

The API reference and validation criteria distinguish finite observed values from
null unavailable witnesses and actual zero. Configuration documents supported GIF
FPS and Kenyon class fractions; indexed diagnostics are not curated manuscript
evidence. Historical counts/PASS statements are not a new execution receipt.

## Repository standard and navigation

- [documentation-index.md](documentation-index.md) — complete index of repository and standard documents
- [repository-standard.md](repository-standard.md) — docxology public-repository standard followed here
- [verification.md](verification.md) — reproducible verification commands and scope
- [guides/getting-started.md](guides/getting-started.md) · [guides/testing.md](guides/testing.md) · [guides/manuscript-rendering.md](guides/manuscript-rendering.md) · [guides/versioning-and-releases.md](guides/versioning-and-releases.md)
- [manuscript/README.md](manuscript/README.md) — manuscript sources and build/validation notes
- [api/README.md](api/README.md) — API reference index
