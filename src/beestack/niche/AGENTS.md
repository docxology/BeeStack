# niche/ - BeeNiche

- Keep comb geometry in `comb.py`, heat flow in `thermal.py`, and landscape
  scoring in `landscape.py`.
- Keep the reduced deposition step deterministic. Evaluate support from the
  previous sheet, protect existing content and heat the updated grid.
- Do not mix file I/O or plotting into Niche logic.
- Maintain explicit brood temperature targets and comb voxel constraints from
  config.
