# beestack Package

The package is split by BeeStack's biological architecture:

- `body/`: BeeBody, FlyBody adapter, generated MJCF, kinematics, energetics.
- `brain/`: BeeBrain olfaction, mushroom body, central complex, vision, waggle.
- `mind/`: BeeMind beliefs, caste priors, policies, dance updates.
- `swarm/`: BeeSwarm agents, pheromones, communication, colony metrics.
- `niche/`: BeeNiche comb growth, thermal stepping, landscape and niche metrics.
  The reduced driver attempts deposition before heating and recording occupancy.
- `research/`: typed method scorecards, sensitivity sweeps, and report assembly.
- `visualization/`: deterministic figure builders, shared styling, narrative
  figure registry, sidecar metadata, and FlyBody-backed animation writers.
- `utils/`: small pure helpers shared across packages.

Root modules (`config.py`, `contracts.py`, `orchestrator.py`, `pipeline.py`,
`manifest.py`, `manuscript_variables.py`, `source_audit.py`, `figure_audit.py`)
hold cross-module contracts, shared script-pipeline steps, manuscript-variable
extraction, offline citation/source audits, and hydrated manuscript
figure-reference checks. Documentation audit excerpts preserve guide destinations
relative to the published report in `output/reports/`.
`config.py` includes typed `flybody`, `empirical`, `visualization`, and
`research` sections so scripts can vary runtime fidelity and outputs without
editing module code.

`retained_reader.py` verifies the retained publication inventory and
reference targets. It reads the historical edition separately from current
development metadata and does not run an analysis.
