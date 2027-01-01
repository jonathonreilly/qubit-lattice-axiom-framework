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

## 04:29 UTC · Transfer modes on the whole half-line

[Power](../lean/oblique/RecoveryPower.lean),
[Bend](../lean/oblique/RecoveryBend.lean) and
[Mode](../lean/oblique/RecoveryMode.lean) passed with five axiom
reports, only propext, Classical.choice and Quot.sound. Log suffixes
8ara19sk, 1u9ft0e7 and 22r5ck4g. Fixed the absolute value notation,
square rewrites and a power rewrite which had selected the left side.

For any x ≥ 0 put w = max(1,x), D = 4^n and b = bend(n,x).
Here b₀ = x and bₙ₊₁ = (2bₙ−1)². Lean gives 0 ≤ b ≤ w^D and
|b−x^D| ≤ D² (x−1)² w^D by iterating the difference of squares.
Telescoping m powers and splitting at w^(Dm) = J gives, for J ≥ 1,

    |x^(Dm)−b^m| ≤ J m D² (x−1)² + x^(2Dm)/J.

The large-mode term needs a bound at twice the extra lag.
At x = 2, n = 1, m = 1 the difference is 16−9 = 7.
At x = 0 the reflected polynomial can be 1. Neither endpoint
is discarded. Next apply the estimate under a positive Hankel
functional and pay the second difference from the short grid.

## 04:33 UTC · A finite Wilson comparison

[Reverse](../lean/oblique/RecoveryReverse.lean) and
[Ceiling](../lean/oblique/RecoveryCeiling.lean) passed, logs
swr1z274 and ubqym4q7. On a torus of period 2B write F for the list
of m odd observables. Let p(a) denote its pair at separation 2a.
For a+b+m=B+1, p(b) equals the pair at 2a for the reversed list.
Indeed the two offsets sum to 2B after swapping and reversing the
slice indices. This works also for m=0. In between, the common-wall
Gram formula gives 2p(i+1) ≤ p(i)+p(i+2). Thus p never exceeds the
larger endpoint if a ≥ 5. Symmetric lists need only the starting
value. A single slice is allowed. Neither sign restrictions on
the coefficients nor a physical spectrum enter.

[Order](../lean/oblique/RecoveryOrder.lean),
[Moment](../lean/oblique/RecoveryMoment.lean) and
[Lattice](../lean/oblique/RecoveryLattice.lean) passed before extracting
the common exponent formulas, logs gxvb1awk, qmrs6chh, tyxsl_19.
I corrected the exponent associations, polynomial degree arguments,
one missing import and a collision on the name row.

For k from 1 to R use n=2j and m=2kR in the mode estimate.
Write Hᵢ for table entries, T for the pairing of those entries
with the coefficients of b^m, and G for lag. The finite estimate is

    |G(k+1)−T| ≤ 2JkR⁹ (H₂−2H₁+H₀) + G(2k+1)/J.

It requires the aligned even tick, initial height at least 4,
and room through lag 2k+1. In the polynomial variable y, x=y².
Both signs of the bound yield a nonnegative polynomial of degree
at most 4Dm. The Hankel functional is positive to this degree
by the existing Wilson packet theorem. The short degree 2kR³
is at most 2R⁴. No long-lag matching was used.

A separate check used rational kernels z^s+z^(2B−s), summed for
z=3/4, 7/8, 1. It built b by the linear Chebyshev recurrence,
convolved the source itself and evaluated the resulting double
sum. All twelve source and grid combinations passed for four J
values. See reciprocal.py and log/reciprocal.log in scratch.
This checks examples and indexing only. No independent provider
review. The proof is the Lean argument.

Order, Moment and Lattice passed after extracting the common
exponent formulas. Log suffixes 6qmog3xb, i18ogk78, azac5iub.
Next take the limit at fixed grid first, then send j and J to
infinity in that order.

## 04:37 UTC · Matching at arbitrary fixed integer lags

Pushed the finite result as 3f3c29044.
[Energy](../lean/oblique/RecoveryEnergy.lean),
[Thermal](../lean/oblique/RecoveryThermal.lean),
[Integral](../lean/oblique/RecoveryIntegral.lean),
[Budget](../lean/oblique/RecoveryBudget.lean),
[Long](../lean/oblique/RecoveryLong.lean) and
[Anchor](../lean/oblique/RecoveryAnchor.lean) passed, logs
h3w44qdl, 2n1mr9h6, 558vifqo, cgpknq5h, o6atm2kf, 1vop3l62.
I supplied a missing square identity and an explicit integrable
function, removed an unnecessary tactic and reversed an eventual
equality pointwise.

Write S for the continuum probe signal and V for the unsmeared
heat. The second difference at tick h costs at most 16h² V(1/2).
Indeed 1−exp(−hE) ≤ hE and E ≤ 4 exp(E/4) for E ≥ 0.
At fixed k the scaled cost is at most 8Jk V(1/2)/R.
The approximation evaluated on continuum entries has the same
error with J=1, without the exterior term, since x ≤ 1 there.

For positive S(1), divide each table by its own rescaled first entry
and multiply by S(1). All tables now use sₙ=S(1)/Gₙ(1).
The denominator is eventually positive. For a symmetric block
sₙ Gₙ(2k+1) ≤ S(1) eventually for each k. First fix J large,
then a large fixed table, then take sufficiently fine n.
Thus sₙ Gₙ(k+1) tends to S(k+1). This uses Grids and Aligned.
More generally long_lag needs only a common scaling, eventual
nonnegativity of the scaling and a finite upper bound at 2k+1,
possibly depending on k. It uses the same alignment. The proof
takes no diagonal limit in k and n.

## 04:38 UTC · The relative sixth power

[Six](../lean/oblique/RecoverySix.lean) passed, log c5cdgge8,
after correcting the order of divisions. On Grids, positive S(1),
Aligned and Symmetric, the ratio Gₙ(k+1)/Gₙ(1) converges to
S(k+1)/S(1) for each natural k. The theorem sixth_power gives
one C > 0 such that for every k and all sufficiently fine n,

    (k+1)⁶ Gₙ(k+1) < C Gₙ(1).

The proof uses S(r) ≤ V(r) and the existing monotonicity of
r⁶ V(r). It takes C=(V(1)+1)/S(1). The block stays fixed at
each refinement. This supplies a power estimate with physical
normalization given the stated matches. It does not produce
the matches or imply Dips. The comparison is compatible with
a positive multiple of r⁻⁸. I will test whether the two missing
powers can be obtained by controlling the spin-two part alone.
