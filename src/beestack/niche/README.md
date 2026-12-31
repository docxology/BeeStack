# BeeNiche

BeeNiche owns comb construction, thermal dynamics, and landscape coupling. The
reduced backend uses a small voxel grid but exposes replacement points for sparse
GPU grids, BEEHAVE population coupling, and Hiveopolis-style thermal validation.

The reduced rollout tries to add one wall per tick. It ranks empty cells by
the fraction of their in-bounds neighbors in the same sheet that are occupied,
including diagonals and excluding the candidate. The first maximum in grid
order wins. `deposit_wax` requires support strictly above
`niche.wax_deposit_threshold`. A cell with no neighbors has zero support.
The general `local_comb_density` diagnostic still measures a clipped
three-dimensional volume including the target.

`thermal_step` uses dimensionless per-step mixing coefficients, not per-second
heat-transfer rates. Passive cooling defaults to `niche.passive_cooling_rate`;
an explicit argument overrides it. The explicit scheme admits only finite,
nonnegative coefficients with `0.12 + passive + 0.03*fanning + regulation <= 1`,
where regulation applies if any cells are occupied. Unsupported combinations
raise before updating, rather than clipping temperatures. Sources are degrees C
per step.
