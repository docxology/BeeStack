# BeeStack API reference

This directory is the API reference index for the public typed layers of
BeeStack. The detailed signatures and contracts remain in the maintained
[`docs/api_reference.md`](../api_reference.md); this index routes readers by
layer and records the stable entry points.

| Layer | Module | Public surface |
| --- | --- | --- |
| BeeBody | `src/beestack/body.py` | FlyBody-backed walking/rendered body plan and strict FlyBody availability errors |
| BeeBrain | `src/beestack/brain.py` | Reduced AL/MB/CX and waggle-decoding kernels; availability-gated odor-template, calcium, antennal, follower, anatomy and report methods |
| BeeMind | `src/beestack/mind.py` | Active-inference-style belief and policy selection with explicit diagnostics |
| BeeSwarm | `src/beestack/swarm.py` | Dance recruitment, pheromone field, task allocation, BEEHAVE-compatible colony summaries, strict FlyBody/MuJoCo scenes |
| BeeNiche | `src/beestack/niche.py` | Comb, thermal, foraging-environment, Hiveopolis/BEEHAVE adapters and nest metric kernels |
| Digital twin | `src/beestack/digital_twin.py` | Readiness contract naming missing state variables, datasets, residuals and governance boundaries |

- Full typed records and pure helper functions: [`docs/api_reference.md`](../api_reference.md).
- Architecture and layer boundaries: [`docs/architecture.md`](../architecture.md).
- Verification and offline snapshot checks: [`docs/testing_philosophy.md`](../testing_philosophy.md), [`docs/template_snapshot.md`](../template_snapshot.md).

See [`AGENTS.md`](AGENTS.md) before editing API documentation.
