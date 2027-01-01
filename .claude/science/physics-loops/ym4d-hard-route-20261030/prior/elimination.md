# Search for a bound on mixed differences across a Wilson slab

2027-01-01. Target branch e5f934cd2b89. The local mirror offers only
astra/mass-gap-laptop. No PR inventory, fresh main or ai/execution.
Searched the local research sources and an archive of cached main
8b11ae2bb95e under research/{mass-gap,ym4d}/library, plus main docs
filenames. Terms included Dobrushin, mixed oscillation, Schur,
marginalization, conditional information, uniform gap and 1/14.

* [Extraction](../lean/Thermal/Extraction.lean#L38), "theorem best_gap",
  uses rates at infinitely many cutoffs. The fixed-β limit alone
  leaves the limit of the rate in physical units open.
* [FourthRate](../lean/Thermal/FourthRate.lean#L24), "theorem fourth_best",
  uses β ≤ 1/63. [CrossRatio](../lean/Thermal/CrossRatio.lean#L48)
  has a bound "2*β*Fintype.card (Edge R)" independent of time.
  [BoundaryRate](../lean/Thermal/BoundaryRate.lean#L41) gives the
  consumer "theorem boundary_rate".
* [Single-link method](../library/gap-vmf-lip.md#L194) credits
  Dobrushin. The [cell study](../library/gap-cells-carbon.md#L14)
  mentions "0.492" for a different test. A larger range for a
  specific Lean theorem would give no new literature endpoint by itself.
* [Previous attempt](../parts/gap--winding.md#handoff) asks for the
  "sum of errors" under two laws. Uniform mixed log control would
  alternatively allow a direct product comparison for the entire slab.

Web search for Wilson mass gap, exponential clustering and pressure,
and Birkhoff contraction of log ratios. [Jaffe and Witten, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
set the continuum question. R. L. Dobrushin's influence method and
Garrett Birkhoff's projective contraction motivate the calculations.
No external estimate is imported. No claim of priority.
