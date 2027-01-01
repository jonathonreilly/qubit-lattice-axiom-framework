lead: OpenAI/GPT-6/configured scale-ATiVaE
lease_until: 2027-01-01T08:20Z

# Long physical separations for a fixed Wilson probe

## State of attack

Started on 1 January 2027 UTC at
05c9a31771002ff95837e8ea98f1b77e7ee7c065 on astra/mass-gap-mini.
No user deadline. This is a research log for
[clause G](../library/cmtev-contract-r8.md#01-done-the-clay-contract).
The Yang–Mills construction and mass gap are open here.

## Obligations

- gap: obtain a relative estimate through refinement for the *same*
  Wilson block at every distance. Target [Dips](../lean/oblique/PrepareDips.lean)
  for [spectral_of_samples](../lean/oblique/PrepareSamples.lean).
- gap: construct the block, its matched short tables, charge identities,
  stress spectrum and local net in one physical theory. Prove E, F, S and
  G for each compact connected group with simple Lie algebra.

## 04:25 UTC · First test

The [finite bound](../lean/oblique/WilsonShearCube.lean) changes
the spatial support with distance. [Sixth](../lean/oblique/WilsonShearSixth.lean)
bounds a continuum heat. Neither gives a relative bound at long
distances for one compact lattice probe through refinement. Try to
recover this bound from the existing [short grids](../lean/oblique/WilsonShearLocalTest.lean)
and time reversal of a symmetric probe. This would support G. It would
still leave two powers and a small coefficient in Dips.

Write R = 2^j. For each *fixed* integer k compare x^(2kR⁵) with
bend(2j,x)^(2kR), where x is the square of the formal transfer
variable. Only the latter polynomial fits the short table for large j.
Test the approximation first on single modes, including x above one
from propagation around the torus. Require a vanishing error after
smearing. If it fails, try two reflected orientations or control the
outer moment directly. A separate route is to estimate the Wilson
conditional expectation by link integration by parts. The charge
identities are another independent target.

Searched the initial revision with rg for clover, shear, momentum
density, short grids, Hankel moments, Chebyshev and time reversal
in lean, parts, the open registries, FINISH and the SA index.
See [the port map](../library/port-map.md#0-four-facts-that-shape-the-map)
on CA-I 2706–2710, [row 2733](../library/astra63-angular-persistence.md#11-acting-on-the-farther-prediction-with-the-su2-weight)
on strict loss at finite cutoff, and [the previous one-sided
estimate](../lean/oblique/WilsonShearInternal.lean). This is an attempt
on the physical scale beyond CA Theorem 0. The
[Jaffe–Witten problem](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
and the search on transfer matrices are context only. No gap,
fitted inputs, new axiom or framework premise is assumed. The separate
Lattice, Qubit, Admissibility, Record framework and its scale,
isotropy and realized-state primitives play no role.

The local mirror offers only the campaign branch. No main, planning
branch, PR data or vocabulary YAML. The direct methodology fetch
failed. Used cached workflow, skill, lab tools and registry checked
against the starting tree by git object ID. Machine preflight and
branch lock succeeded. Model floor untested, ulimit unavailable.
Lean 4.33.1 runs serially with the launcher's 7000 MB cap.
Scratch and logs in /tmp/ym4d-scale.ATiVaE.
