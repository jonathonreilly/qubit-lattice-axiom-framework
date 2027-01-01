lead: OpenAI/GPT-6/configured ym-gap-1231
lease_until: 2027-01-01T02:25Z

## State of attack

**Open.** Starting at a9ed0510587c9b2037e475586e5ced16d9db8581 on
astra/mass-gap-laptop. This mirror serves only the research branch.
Cached origin/main 8b11ae2bb95e is a search snapshot. Its freshness
and the PR inventory are unknown. No ai/execution on this remote.
Separate worktree and local lock. Preflight allowed work, with high
load, no model floor check and no system memory cap. Lean 4.33.1.
Start 2027-01-01 01:44 UTC. No user deadline.

## Obligations

- gap: a positive lower bound on the ordinary decay rate divided by the mesh along a calibrated subsequence -> [scalar gap](../lean/Thermal/Extraction.lean)
- gap: common vacuum, full fields, short distance predictions and physical mass gap for each required group -> [Clay](../library/cmtev-contract-r8.md#01-done-the-clay-contract)

## Requests

None.

## Log

01:48 UTC. The [previous attempt](gap--counting.md#handoff) asks
for an upper estimate on the squared determinant of two cylinders.
The thermal argument tests all electric sectors. A large multiplicity
can hide the first level. A gap alone leaves the number of low states
to bound in [the converse question](../library/gap-seed-limit.md#6-step-7-the-converse-question).
The quantity needed for the physical conclusion is still open.

Try accessing the first level directly. On a periodic SU(2) Wilson cube
of side L ≥ 3 seek a bound on 1 minus the largest excited ratio of
order L² log β / β. This would test the first pressure crossing
at β of order L³ log L, improving the L⁴ log L bound from
[FirstBound](../lean/Thermal/FirstBound.lean). It goes in the upper
direction for the gap. Next test whether the same Dirichlet form
gives a lower estimate on the decay rate for physical cubes.

Use the ordinary transfer, Haar mass one and all modes. No measured
inputs, added axioms or premises from the Lattice, Qubit, Admissibility,
Record framework or its scale, kinetic or realized-state primitives.
Search of lean, library and parts for Dirichlet, winding, Rayleigh,
variational and powers of L, and of cached main for the combined terms.
[Fixed cube analysis](../library/gap-solve25-astra62.md#the-thermal-traces-of-the-complete-fixed-cube)
uses a cluster of eight states with side-dependent constants.
The Sussman and Alpoge account index, CA-III 108223, lists
“Scalar reflected decay from clustering or a mass gap”, the other
direction. The [problem statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6)
and literature search are context only. No novelty claim.

The proposed tests use the three winding matrices at a common vertex.
A single trace can vanish, e.g. on diag(i,−i). Even all three traces
vanish for the quaternion units. Check simultaneous conjugacy under all
eight flips instead. If a uniform lower bound for the sum of squared
tests fails, return to the crossed integral. If it works, compare
one-step variation to the vacuum free energy. The constants must
be independent of the number of links.

01:55 UTC. Rebuilt the original thermal bundle from the starting
revision. SHA256 of Base.lean is
98a62a658f04f1950ee45fa1101bf7e194cc0c38afff7158022d7c77218fa955.
All 432 reports checked after substituting Check.lean for the
diagnostic filename. Same 79 warnings. For development, use a
smaller lattice-only assembly and save each source and log.
Final check must include all the imports.

Set D(q,u) to the minimum over a single frame of the sum of three
link losses from q to u. Applying loss_path at
t = (D(q,u) − D(q,v))/12 in decreasing order gives
(D(q,u) − D(q,v))² ≤ 48 times the sum of the three losses.
Subtract the value at a signed triple to get an odd test.
The mismatch theorem plus compactness should give a fixed finite
family with sum of squares bounded below. Geo1 hit a heartbeat
limit on continuity and used a metric on the domain where only
the topology is available. Spec1 checked the complementary norm
from enumerated eigenvalue ratios but failed on the complex
real-part notation and a reserved identifier. Retrying both.

01:58 UTC. Geo2 and Geo3 still timed out on type inference for
continuous sums. Geo4 expanded just the three directions before
passing the proofs of continuity. It checked all 25 new statements
in OrbitDistance, OddTests and LineTests with the three allowed
axioms only. In particular, for each p, x ↦ F(p,x) denotes a
real test indexed by the spatial vertex. It flips under its own
centre shift. For all slices U,V and gauges g,

    ∑_x (F(p,x)(U) − F(p,x)(V))² ≤ 192 L² A(U,gV).

Here A is temporalAction. Spec2 failed on a rewrite under a lambda
and on implicit scalar and integrability arguments. Spec3 checked
Complement through VacuumForm. This includes the construction of
a continuous nonnegative maximizer by smoothing the modulus of a
top eigenvector and summing the eight shifts. Odd multipliers take
it to its orthogonal complement. The integral identity for the
squared change still failed to rewrite a sum of functions.
Testing the explicit pointwise sum.

02:01 UTC. Spec4 reached the last product integral. Changed the
direction of the measure-preserving composition to the integrability
theorem in Periodic. Both1 passed with 48 axiom reports and no
warnings. The new [winding_price](../lean/Thermal/WindingBound.lean)
proves for some fixed C, all β > 0, L ≥ 3 and 0 ≤ q < 1,

    all excited ratios ≤ q, ‖T‖ ≥ exp(−c), c ≥ 0
    imply β L (1−q) ≤ C (c+1).

To see the cancellation, take a nonnegative normalized vacuum u
invariant under the centre. For every test F, the integral J of
(F(x)−F(y))² against u(x) K(x,y) u(y) is at least
2 (1−q) ‖T‖ ‖Fu‖². Sum over vertices and tests. The lower bound
on the squared tests contributes L³. For the opposite inequality
use the L² variation bound and (βA−c) exp(−βA) ≤ exp(−c)
inside the gauge integral. Spatial factors cost at most one,
and (∫ u)² ≤ ∫ u². Only one power of L survives.
Next insert c = 352 L³ log β, then check the first crossings.

02:04 UTC. Scale1 checked winding_ratio and winding_gap. With
log β ≥ 1, 0 < r ≤ 1, L ≥ 3, β r ≥ (706 C+1) L² log β, at
least one individual excited ratio exceeds exp(−r). The gap is
strictly between zero and r in lattice units. Testing r = 1/n
at side 2n in the full replay. The first edit of the replay order
failed due to newline quoting and build rejected the missing modules.
Corrected the edit before starting Replay1.

Separate finite check in quaternion_test.py. Used the seven real
parts of nonempty ordered subwords rather than orbit distances.
All 512 triples in Q8 detected a change under at least four flips.
Of those triples, 216 had all three single traces zero.
The word changes agreed with minimizing over the four diagonal
rotations, and squared increments summed over words were at most
24 times separation on all 262144 ordered pairs. Finite examples
only. This does not check the full SU(2) integration.

Next try a direct Gaussian estimate. For scaled real link entries
t(x), the temporal kernel is proportional to exp(t(x)·t(y)).
Translate one coordinate by one and take the difference of two
features, correcting the diagonal by exp(−tᵢ−1/2). Its Gram
kernel would control the squared increment of that coordinate
independently of the other entries. Test positivity after the two
independent gauge averages. This could remove log β entirely.

02:07 UTC. Replay1 passed on Lean 4.33.1. 486 distinct reports,
including 54 new ones. Only propext, Classical.choice, Quot.sound.
Same 79 inherited warnings. Checks use the repository's pinned
ShortSteps bundle with its installed upstream imports. No separate
rebuild or review of the upstream dependencies. SHA256

- Check.lean e4aaa9c7a498d0bde1f5240ce358c856c07d53be518c42a9904cbee39db73095
- Check.log ee961d4636c7f338f8b58cd27b2384eb709b1d30decf4778aa220a3dcbc6dd20

[WindingScale](../lean/Thermal/WindingScale.lean) gives the gap
bound above. [CubicBound](../lean/Thermal/CubicBound.lean) proves
that all the first crossings obey τₖ ≤ C′ nₖ³ log nₖ, with nₖ the
integer ladder sizes. Indeed, one ratio above exp(−1/n) forces
the excited sum above 1/42. The [existence proof](../lean/Thermal/Crossings.lean)
applies. No monotonicity of pressure in β. The estimate gives no
positive lower bound on the delay between crossings. The constants
from compactness have not been evaluated.
