lead: OpenAI/GPT-6/configured ym-gap-0101
lease_until: 2027-01-01T11:08Z

## State of attack

**Open.** The [handoff](#handoff) states the remaining physical
estimate. See the [proof guide](../lean/Thermal/Elimination.md)
for the lattice results, assumptions and comparison tests.

2027-01-01 08:51 UTC. Started at e5f934cd2b89 on the shared research
branch. [Prior work](../prior/elimination.md). Cached main 8b11ae2bb95e
for procedure and registry, freshness unavailable. Solo preflight passed
without a worker model or lane check. Lean queue reports 4.33.1.
Working on the supplied Wilson model. No framework axioms (Lattice,
Qubit, Admissibility, Record), scale, kinetic or realized-state primitives,
fits or spectral assumptions enter the finite calculation.

The [contract](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
is open. First attack the sufficient lower bound on d along the SU(2)
scalar extraction. The loss in the existing pointwise comparison grows
with volume. Try integration one link at a time. Charge one quarter
of each mixed log oscillation to a pair of coordinates. Test the
update cᵢⱼ + cᵢₖ cₖⱼ after integrating k, including the indirect
interactions created inside the new boundary. Try to preserve row
bounds through every time step. A successful bound must pay for the
number of links and give a positive asymptotic rate. Test the bare
action first, then identify what the same argument costs at large β.
A failure of a sufficient estimate will leave the physical question open.

## Obligations

- open: PhysicalRate -> scalar SU(2) mass gap and unique vacuum
- open: JointFieldsShortDistancesAndSpectrum -> Clay for every required group

## Requests

Independent check pending. No claim of a continuum gap.

## One integration

08:56 UTC. [FreeSquare](../lean/Thermal/FreeSquare.lean) and
[Eliminate](../lean/Thermal/Eliminate.lean). With c measured in
quarter oscillations, integrating k costs at most cᵢⱼ + cᵢₖ cₖⱼ.
Interpolate both exponents on the unit interval. Two mean value
theorems leave a covariance under a common tilt. Cauchy and the
two variance bounds give the product with no inflation. Each
nonnegative vector u with c u ≤ b and bₖ ≤ uₖ still satisfies
that inequality for the updated matrix, dropping column k.
This handles two choices of u simultaneously without a matrix
inverse. It makes no smallness assumption on the full volume.

Lean development log B3/Check.log, exit 0 on five modules with
19 reports. A1 and A2 failed on exponential continuity and pointwise
subtraction. B1 and B2 exposed missing topological and measure
instances, reversed differences and negated equality elaboration.
Fixed those and a name overlap with OrderedSum. Full replay pending.
Next test two rows of the bound on Wilson strips in temporal gauge.
The diagonal spatial plaquette incidences must be removed to get
twelve neighbors per edge counted with multiplicity.

## Wilson strips

09:04 UTC. D2/Check.log passed through [StripDecay](../lean/Thermal/StripDecay.lean).
58 reports on a reduced source including the needed Wilson definitions.
C1 to C3 exposed an integral rewrite, edge-count arithmetic and continuity
of the trace. D1 needed right translation of slice Haar. The replacement
proof integrates F(x⁻¹y) both ways. No topological assumption on a
thermodynamic limit.

Let q ≥ 0 satisfy (βq + 12β)q + β ≤ q. At time t+1 the raw strip
with endpoint spatial weights removed has a matrix of internal
quarter oscillations at its last slice with row sums ≤ βq.
The mixed cost from one final link to the whole first slice is
≤ βq^t. Inserting one internal slice costs 12β within it and β
to its new copy. On the middle, new and initial variables respectively
use weights (q,1,0) and (q^(t+1),0,1). The two inequalities survive
each integration and give both induction conclusions.
The gauge projection integrates the initial comparison at two
independent gauge values and retains the cross bound.

Testing [StripGap](../lean/Thermal/StripGap.lean) on the complete
bundle in All1. The step needed here is quadratic control of entropy
by the log error since the tested time is twice the strip length.

09:10 UTC. All1 failed on a rewrite of the outer square in strip_square.
Restricted pow_succ to q and t. Running All2. Meanwhile test the
large-β behavior on an exact Wilson bridge with a whole retained slice
between arbitrary cylinders. Removing the half weights leaves a
one-link log variation at most 2β per cylinder regardless of duration.
The magnetic action costs 8 on a central flip of a flat field.
Try to realize the opposite change by three disjoint sets of other
links, to test positive spatial weights as well as time blocking.
An averaged estimate would not have this pointwise obligation.

09:14 UTC. All2 elaborated with no errors and 1,014 reports, the last
one for strip_wilson. A second log parser checked the report names
and sets of axioms. The verifier rejected one new style warning
(unnecessary sequence focus in strip_square). Replaced the combinator
with ring on the remaining goal. Keep the warning check unchanged.
[Proof guide](../lean/Thermal/Elimination.md) includes a separate
two-moment calculation of the constant in the integration rule.

09:18 UTC. Reduced E3 passed (47 reports). E1 and E2 had a dependency
out of order in the trial assembly. E2 also left Fin 3 equalities and
a missing Finset name. For the full replay restored the existing Bands
file byte for byte after a filename collision and renamed the new
objects FlipBands and bandSigns. All3 running.

The three sets for edge i are all other parallel links, transverse
links at the same longitudinal coordinate and the remaining transverse
links. Every incident face meets each set once. Flipping one set
reverses the sign of the magnetic cost of a central flip at i.
The variation from the two time directions can absorb at most half
of this change. [BridgeRows](../lean/Thermal/BridgeRows.lean) tests
the resulting lower bound even on spatially weighted comparisons.

Now testing the influence on the conditional *law* of a whole SU(2)
link. Use a hemisphere as a fixed event. The four magnetic staples
favor one pole whereas the two time terms together cannot turn the
mode past the equator. Need a uniform integral estimate, since the
two poles themselves have zero Haar measure.

09:21 UTC. All3 passed with Lean 4.33.1 via Thermal/replay.py
--memory 10240. 1,026 reports, only propext, Classical.choice and
Quot.sound, 79 inherited warnings. All 225 Thermal module bodies
in the index match the replay. Source SHA256
3edce3370f4ee3e834187b4221adee518514c9f8e60138f488d6cfd12393af87
and log SHA256
43dfb3d71935ba68697144873aa62866dc49cb92fb3e779543a0d587828cf32c.
This uses the lab's compiled upstream imports. The checked bound on
both the lattice gap and d is log((1−13β)/β) at 0 < β < 1/14.
The projected bridge row lower bound is 6β for every link. Neither
estimate supplies the needed large-β lower bound on d.

09:23 UTC. F1 passed the refined temporal estimate and geometry.
F2 needed an explicit change of the integrand for two zero cases
and the identity trace. F3 checked the two polar means, then failed
to unfold polarError for a limit and reported one redundant tactic.
F4 includes the weighted result and the test against all continuous
functions into [0,1]. Shared the spatial partition and telescoping
proofs for both comparisons. The upper bounds used for concentration
come from the exact transfer integrals at arbitrary time.

09:25 UTC. F4 elaborated all 66 reports on the reduced source.
Removed an unused binder name and started the full replay in All4.
The integrated source matches the 231 staged Thermal module bodies.
A dependency scan found no reference to a Thermal declaration
missing from the transitive import list of any added file.

Separate sanity checks in exact_crosscheck.py and exact_crosscheck.log,
outside the proof. Traversed oriented loops on all 27 boxes with
each side in {3,4,5}, including the seams. Direct quaternion products
matched all 331,776 marked tests, using four group elements and
four backgrounds. The algebraic check of the integration constant
also agreed on an exact interpolation grid. A separate check of the
polar estimate uses the triangle inequality in normalized matrix
norm. Each time term costs at most the chord length between g and v,
bounded by √(2L(g,b)) + √(2L(v,b)). Thus the log difference divided
by β is at most −4u + 4v' + 2√(2u) + 2√(2v') where u ≥ 9/10 and
0 ≤ v' ≤ 1/140 are the losses to the pole. This decreases in u and
increases in v'. Bounding the roots at the corner by 27/20 and 3/25
gives −221/350, consistent with the Lean bound −1/4.
These checks do not supply an independent review or an inference
from a finite sample to the mass gap.

09:28 UTC. All4 passed with 1,045 reports, only the same three standard
axioms and the 79 inherited warnings. Full replay source SHA256
3af55e3c5dbc806d70fb3769489acd93a6972e531180996fa39103604dfe71bb
and log SHA256
c974a3311c56a350f0f63cb3c207da87703c708e97f606066862d6e1f442616a.
[variation_weight](../lean/Thermal/LinkVariation.lean) rules out
weighted contraction using uniform single-link conditional variation
on the retained slice for sufficiently large β. The lower bound holds
even allowing the weights to depend on the cylinder ends and lengths.
The physical transfer gap is still open. Test the effect of splitting
the six incident links at a vertex between spatial blocks next.

09:31 UTC. Spatial blocks. G1 exposed the order of faceLoss in the
reduced assembly and two central sign identities. G2 passed
[StarCut](../lean/Thermal/StarCut.lean) and
[BlockCut](../lean/Thermal/BlockCut.lean). If one edge is isolated
from the other five incident edges at its far end by its block,
the change of those other five reverses its magnetic response.
The full flip is a gauge transformation. Test the mixed bound
on that link against changes of each other block in sequence.
G3 tests an exit from any block of starting sites that omits
some whole plane. This includes tiles of arbitrarily large width
when the projection onto at least one axis omits a coordinate value.
The three-against-three split alone gives no spare cost in the
elementary temporal estimate. It is unnecessary for the plane test.

09:32 UTC. G3 failed to coerce a natural number to a finite
coordinate. G4 checked the coordinate exit and the block estimate
after passing to congruences in the natural numbers. Removed one
unused simp argument. Full replay All5 started. The site partition
statement uses mixed log bounds, distinct from the conditional
variation statement for single links.

09:37 UTC. All5 passed on all 235 staged Thermal modules. 1,054 reports,
only the three standard axioms and 79 inherited warnings. Source SHA256
ca24013fcee62e06117dd336494b2630d4f3e4f81ee5d71887b5c38f3f46a546
and log SHA256
72491645f1fda9d80af6f5a7acdcc26c6ef9a838daef4878f770a572cf382623.
[site_block_weight](../lean/Thermal/BlockWeight.lean) gives a weighted
row ratio at least 2β somewhere for every such partition.

Try the averaged information test instead. After integrating out
the complement of an oriented spanning tree, every remaining
assignment should be gauge equivalent to the identity on the
tree. Check that this symmetry survives taking square roots of
marginals and that the conditional information sum then stops
exactly, with no tail estimate.

09:42 UTC. H1 failed on an omitted magnetic_half in the reduced
assembly, extensionality on pairs and a rewrite in the forest proof.
H2 also needed the point argument unfolded in the last gauge step.
H3 checked the tree and count, with a missing binder q in the trial
extract of last_pos. Full check All6 uses that file intact.
[TreeOrder](../lean/Thermal/TreeOrder.lean) keeps V−1 oriented edges
of a tree. [TreeGap](../lean/Thermal/TreeGap.lean) aims to drop all
these edges from the ordered information sum. The next test is to
shorten both lists in the pair energy criterion, using invariance at
the first end through every marginalization at the last end.

09:44 UTC. All6 passed with 1,072 reports, 79 inherited warnings
and the three standard axioms. Source SHA256
039f6ce6c663181abf549fe76c157c9bb00800fbb5cd91e31d3956fa3cb5a92c
and log SHA256
bb47a63a9af2535acf8a76086269655d4c684cf4d86a5cdc594e264ffaf2977f.
All7 now checks both lists. Next approach to the open bound.
For positive amplitudes a and b, write D for
a² log(a/b) − (a²−b²)/2. Test whether the maximum of
3(a−b)²/2 and a²(log(a/b)−1/6) lies between D and 3D.
If the comparison holds it would remove the β² loss in the
reverse estimate and allow product fits with no normalization.
This changes the norm of the test. It would give no improvement
in the existing mean squared log norm.

09:48 UTC. A different comparison may suffice with no logarithms.
For the two squared amplitudes a² and b² use triangular discrimination
(a²−b²)²/(a²+b²). If u,v are their root mean squares over the
current link, the excess over the tangent at (u²,v²) equals
4(av−bu)²(av+bu)²/((a²+b²)(u²+v²)²) ≤ 4(a−bu/v)².
Averaging the tangent should recover the coarse discrimination.
Try telescoping over the final and then the initial list. The
conditional quotient on the second pass should cancel to give
exactly the product of the two conditional marginals. This would
give a direct sufficient test by squared root-density differences.
The earlier one-sided penalty still targets equivalence to mutual
information at the same time.

09:49 UTC. All7 checked the two-sided pair identity forest_pairs
and forest_energy. It failed on membership in the appended list
in forest_pass. A failed declaration and its dependent consequence
reported sorryAx, so this run does not verify the test. Replaced
simp by the explicit right injection into List.mem_append.
I1 checked the near-diagonal scalar bound. Its loss_floor used
mul_sub on the wrong side of the inequality. Restricted the rewrite.

09:50 UTC. I2 had an extraneous SlabMoves dependency in the reduced
test, an integrability expression that did not rewrite and an
unavailable Continuous.exp field. I3 passed all 9 reports through
[PairProjection](../lean/Thermal/PairProjection.lean). All8 checks
the corrected list proof and the summed comparison. J1 checked
the triangular discrimination excess. J2 had the same extraneous
dependency, two unused proof arguments and the integral of a sum
written as a sum of functions. J3 tests the corrected integration
and the cancellation when passing to the other boundary.

09:54 UTC. J3 passed all 14 reports on the discrimination step
including square_front. J4 checks the two inductions. The target
is 16 times a sum of squared errors bounding the squared distance
to a product with the same total mass. A separate finite calculation
in finite_joint.py and finite_joint.log formed marginals directly
by summing probability tables for 1 to 4 bits at each end. It
checked the chain identity, the two penalty bounds and the proposed
square bounds over 19,127 ordered tests on 124 positive tables
(including nearly singular and parity-dependent laws). Absolute
tolerance 1e−11 for the inequalities. This is a numerical check
of the order and normalization only. No Wilson estimate follows.

09:56 UTC. All8 passed all 1,091 reports, with the same three
standard axioms and 79 inherited warnings. All 246 staged Thermal
module bodies match the replay. Source SHA256
240241b85e58a832b6c8c053851385256032964888f00221117c991d2f427b08
and log SHA256
3d12923e3bec067046052807d890856e5d9fa8ebc5c67d8c658aae516a44b58f.
The shortened pair identity and the factor-three comparison hold
without a loss that grows in β. The two sufficient upper bounds
in forest_energy_gap and penalty_gap are still open.

09:57 UTC. J4 passed the two inductions (17 reports in total).
The full replay All9 tests the spectral overlap and the sharp
iteration. Aim for the following sufficient test. Use one pair of
orders leaving forests on the cube of side 2n for some even n ≥ 800
and sum the squared errors against the recoupled amplitudes.
If 700 times this sum is at most Z times exp(−m aⱼ(n+4)),
arbitrarily large periods should retain the physical rate m.
This would not supply the needed small squared errors.

10:02 UTC. All9 accepted tree_product, square_trace, square_gap,
fixed_square_gap and square_rate. The overall run failed. In
square_doubled the argument to rw was a number, and in square_below
the slack term had to be unfolded. Corrected both and started All10.
Try a two-copy estimate of each pair term. Swap the two last-link
values and use only the positive part of the loss in the product
of amplitudes. This keeps a bounded integrand under the two original
conditional copies. K1 failed on function inference in mean_combine.

10:05 UTC. Separate finite check of the two-copy calculation.
For a positive real matrix K of unnormalized amplitudes, use
counting measure and Z = ∑ Kᵢⱼ². Sum (Kᵢⱼ Kᵤᵥ − Kᵢᵥ Kᵤⱼ)₊²
over all four indices. By exchange symmetry and matrix
multiplication this is Z² − Tr((K Kᵀ)²). Also each entry
of K Kᵀ K is bounded by √(Z rᵢ cⱼ) by Cauchy, where r,c are
row and column masses. Weight by Kᵢⱼ and sum to compare the
trace with the overlap against the recoupled amplitude. This
gives the same factor two by a trace calculation. Exact integer
checks in swap_checks.py and swap_checks.log covered 21,556
positive matrices. Exhaustive alphabets {1,2,21} for sizes
1×1, 1×4, 2×2, 2×3, 3×2, 3×3 and 250 seeded 7×9 tests. No
transfer to a continuum estimate is assumed.

10:06 UTC. All10 passed on the 255 staged Thermal modules with
1,122 reports, the same three standard axioms and the 79 inherited
warnings. Source SHA256
3019131e04bc95b54ff0f49f7c662fe499d40921bda77035535b7e3f1ce62f84
and log SHA256
be354b45d80884961435e551fba4f92c05b67aa9333a15abd119cf4146d62bac.
[SquareRate](../lean/Thermal/SquareRate.lean) now gives the strict
rate equivalence at fixed β. The calibrated estimate in
[SquareGap](../lean/Thermal/SquareGap.lean) remains a hypothesis.
[Scope of the row bounds](../lean/Thermal/Elimination.md#no-go-discipline-gate).

10:08 UTC. K2 required explicit functions for continuity of
powers, unfolding the two link translations for the continuity
tactic and unfolding copySide once. It checked the marginal
identities partner_mass and cross_norm. K3 includes the
one-sided average and the summation.

10:09 UTC. K3 passed the pointwise square comparison and the
bound by one full mass for a single swap. The symmetry step
failed on a rewrite underneath a lambda. The transpose continuity
proof hit the elaborator heartbeat limit. Used integral_add
directly and factored out sum_sides for a general continuous
function. Removed the five unused simp arguments. No change
to limits or warning checks.

10:09 UTC. K4 passed on all 39 reduced reports without
diagnostics. All11 now tests the sum, both sufficient criteria
and the physical-scale lower bound. The dependency scan first
found a missing direct path from SwapScale to Extraction in the
import graph. Added the import. The concatenated test alone
would not have detected it.

10:14 UTC. All11 passed on all 263 staged Thermal module
bodies. Lean 4.33.1 via Thermal/replay.py --memory 10240 using
the lab's compiled upstream imports. Checked 1,149 reports
(202 added) against the source names and allowed axioms
propext, Classical.choice and Quot.sound. The 79 warnings are
inherited. Source SHA256
92a11c4f7346f3b89d9abc9bcd0b57b616e707ca42ec1af9434b65e7c7a46adc
and log SHA256
3e00d42a3cf5357afe6c708f5a4c2389b79a81b9f910589e0f8a6fdbd7957c47.
In particular calibrated_swaps gives Wₙ / Z > exp(−DT)/1400
for some D > 0 at all sufficiently late cutoffs in a rich
extraction, whenever aⱼ(n+4) ≤ T and n ≥ 800 is even.
Thus a small positive constant at a suitable T is the target.
Vanishing of the normalized sum at fixed T is excluded.

10:15 UTC. Pushed the verified swap test to the mirror. For the
geometry, try listing all wrapping chords first except for the
three starting at the top vertex. Then list interior chords.
Within either class use decreasing distance to the top. At each
non-top starting point x, try the face in the tree direction
rise x. The only neighbor that could move away from the top is
across a seam, and the new transverse edge is then interior.

10:18 UTC. M1 failed on a misplaced doc comment. M2 left the
priority comparison on the opposite side of a face open. A
case split on whether the marked direction rises fixed it. M3
checked the detour. M4 still had incompatible Boolean filters
and a partially applied function in the continuity proof.
Independently, detours.py and detours.log used an undirected
graph with each removed edge deleted, searching the remaining
graph for all three-link bypasses on a face. On the 27 boxes
with sides in {3,4,5}, 351 seeded orders with varying parents
passed for 44,226 face positions and 1,053 final positions.
Checked connectivity and the tree edge count at the end. No
estimate of the Wilson law is inferred from the enumeration.

10:20 UTC. M5 checked the count of three exceptions on any
valid box. Factored out continuity of the bypass map after
timeouts in M5 and M6. For each marked pair one can try
dominating the swap reading by w of the first copy plus w
of the second. M6 accepted share_mass. It restores the
second charge to the original integral by the constancy
of a two-link marginal on both link orbits. If w also
ignores the erased prefixes, the goal is just twice its
expectation on the original boundary law.

10:24 UTC. M7 needed the two functions under the integral
spelled out, and M8 still spent too long reducing the SU(2)
trace during unification. M9 accepted the composition with a
generic continuous function. It failed on the explicit element
for List.Pairwise and the inferred slice arguments of the loss
estimate. M10 passed its 78 reports without warnings. A direct
dependency scan caught a duplicate name bypass, already used
by Influence. Renamed the three-link path facePath. The other
flag, length_eq, is the list permutation method, unrelated to
the arithmetic theorem in Contacts. The full replay All12 also
tests the implication for the scalar continuum construction.

10:29 UTC. Next target β² E[p²] ≤ 32 exp(2) for an arbitrary
Wilson plaquette, independently of volume and cutoff. Use the
marked closing edge of a transfer cycle, define a positive
linear functional by the remaining powers, and test a Gaussian
coordinate translation of size two. Eight real coordinates per
SU(2) link. Try to rotate the direction of each spatial plaquette
before applying the estimate. N1 tests the first algebraic steps.

10:30 UTC. All12 passed, including the detour, the one-copy
cost and fixed_face_gap. Its sufficient budget remains open.
All 275 staged Thermal module bodies match the replay. Checked
1,185 reports, the same three standard axioms and 79 inherited
warnings. Source SHA256
d8dad70b71fd83e9ad5444b241d064047001fa2a14a89d2598c77c9e4e4a9088
and log SHA256
a9667f63de31e337cf7a7f78141891520003e50428f337d210c996a34590d3f8.

10:32 UTC. N1 passed the fourth-power and eight-coordinate
inequalities. It failed on the cycle total and the operator
coercions. N2 checked the marked trace, but the real limit
inequality was reversed and the cycle needed reindexing before
specializing to the transfer kernel. N3 passed the positive
trace argument and marked_loss_bound with constant 32 exp(2).
The temporal plaquette insertion needed associativity, and
the translation needed an explicit expression for the product
permutation. N4 tests the corrected formulas, permutation of
axes and the passage from the cycle to the cylinder.

10:34 UTC. N4 checked the insertion of the temporal loss and
the passage from the marked trace to the cylinder. The translation
still needed parentheses around the summands. Replaced an
unavailable nonzero-Fin decomposition by the two cases of Fin.cases.
N5 accepted wilson_face_second with the full Wilson measure. One
rewrite of a square under a lambda remained in marked_slice.
N6 passed all 44 reports without warnings, including spatial_second.
All13 includes the bound for the detour orders with scale β on
local links and 1 on the final three, followed by the calibrated
response test. No estimate on the response coefficients is assumed
in the plaquette argument.

10:36 UTC. [Marked](../lean/Thermal/Marked.md) includes a
separate derivation of the sign of the shifted kernel using
a Gaussian Fourier integral. The exact check in check_marked.py
and check_marked.log compared the ordered boundary product with
a time seam in permuted and translated coordinates. Scaled
matrix entries are Gaussian integers with common denominator
5. All 8,940 oriented positions on the 16 tori of side lengths
in {2,3} and one of lengths (2,3,4,5) agreed, including the
factor 2 in the entry norm relation. These are orientation
and normalization checks, independent of sampling the law.

10:40 UTC. All13 elaborated the full plaquette argument through
spatial_second. It failed on a strict positivity argument
supplied to a nonnegativity hypothesis in local_second. Wrote
hb.le explicitly. All14 replays the correction. The reported
dependencies on sorryAx from the failed run are rejected.

10:41 UTC. Investigating the three top positions separately.
Their holonomies have no short detours. Try distributing a
change of holonomy over m interior links on a straight line.
Opposite rotations should cancel the linear terms of the
Wilson action. If the cost scales as β/m, this could eliminate
the need to estimate any pair involving a top position at large
volumes. This is a proposed argument. P1 failed in the matrix
identity for a rotation plus its inverse. P2 uses the determinant
identity only where it contributes.

10:46 UTC. All14 passed with the uniform moment and the
normalized reduction. The 291 Thermal modules in the index
match the replay. Independent report parsing gives 1,234
reports in order, 287 new here since the start, only the three
standard axioms, 79 inherited warnings, no errors.
Check.lean SHA-256
`c498029196e68ef7ec2ad0a01969e20f303a2c0e844ca9d7170db93d7f8d017c`.
Check.log SHA-256
`200d6713568643ced4e55196f6c42fa6fbe1ddbaf03e2c68e8e6e4de9486f5bf`.
No proposed winding estimate entered this build.

10:48 UTC. P2 needed one reassociation under scalar
multiplication. P3 checked the simultaneous construction of
dyadic roots with m²(1 − halfTrace g) ≤ 2, the factorization
of every SU(2) element into two elements of nonnegative trace,
and the cancellation in a pair of rotations. P4 checked the
time plaquettes. The spatial sum needed an unfold and explicit
distribution over a sum. P5 tests both costs and averaging
the midpoint inequality through the gauge integral.

10:51 UTC. P5 elaborated the two actions. P6 passed
23 reports including the gauge integral, convolution in time
and marginalization over every disjoint prefix. P7 found two
coordinate rewrites and a timeout in matching the gauge action.
P8 passed the corrected axis argument, including the gauge
value at the neighbor reached through the periodic seam.
Trying to transfer the midpoint bound to one winding loop
while freezing the other two.

10:55 UTC. P9 checked the gauge move and failed on
a filter normal form. P10 passed with peak_mid, axis_price
and top_peak. The one-loop bound is 36β/m in log amplitude.
P11 accepted the three-step telescoping argument and failed
on the final arithmetic with a division. Replaced linarith by
a ring identity there. Q1 checked transposition of the squared
error array, with one base case of concatenation left. Testing
a quadratic estimate for the entire remainder using a product
weight and the entropy chain identity.

10:56 UTC. Q2 passed with the corrected reversal and
concatenation results. The quadratic cost from any terminal
list is at most 32 H² times the mass if the final log amplitude
has range at most H ≤ 1/4. Transposition handles the other end,
so the total is at most 64 H² times the mass. The proposed
application sets H = 108β/m. An escaped newline in the setup
script left the new modules out of the first All15 order check.
It stopped before Lean. Corrected the order and started All15
with the finite bound and its application to the scalar test.

10:58 UTC. Independently checked the Wilson layer and
the orientation of the accumulated rotation using exact rational
quaternions in check_axes.py. On 27 tori with sides in {3,4,5},
check_axes.log gives 243 axis segments, 729 comparisons of
the action bound with random, normalized and unit initial links,
and 1,458 comparisons of normalized top variables against
explicit ordered loop products. The test allows all shorter
integer lengths. The dyadic constraint enters in the root
construction. Testing whether the winding contribution tends
to zero uniformly above any positive physical time, using the
calibration in FixedObservableWitnesses.

10:59 UTC. Two tentative module names for the next
calibration argument collided with WindingScale and LocalLimit
in the isolated worktree. The dependency scan exposed the
cycle. Renamed the drafts TurnFit and TurnWindow and restored
the originals from the index after checking it against HEAD.
git diff --exit-code verified both paths. All15 was assembled
earlier, including both originals, and matches the 314 staged
modules. The follow-up modules are outside that replay.

11:02 UTC. All15 passed with the winding estimate and
the local test. All 1,299 axiom reports in order, 79 inherited
warnings, no errors or additional axioms. The indexed 314
Thermal modules match the replay. See the
[argument and independent entropy calculation](../lean/Thermal/Turns.md).
Check.lean SHA-256
`c47853bd6377596582d68e19e9129dc0757cf8ed5dfef104b35a61e18fc45be2`.
Check.log SHA-256
`aca31f8b230c5e969036fd5fbcd81edbd7c421905ee929c009f3c2a66d66b8c3`.
All16 tests the extension to fixed physical windows.

11:04 UTC. Checked the calibration and Rich statements in
the assembled source. They concern the centred separated
action-density observables. FixedObservableWitnesses supplies
βⱼ/(Kⱼ log L) → 11/(3π²), used only in passing from lattice
lengths to a fixed window here. Rich enters the lower bound
via the existing rate ceiling. The index matches the 318
modules in the All16 source. Awaiting the Lean result.

11:05 UTC. Separate arithmetic check in partial_pairs.py
and partial_pairs.log. Took 12 symmetric positive tables with
one to three binary local coordinates and three terminal
coordinates on each side. Equal local coordinates receive
a factor 10¹⁸. The terminal perturbation is M or M+1 with
M in {2,200,2·10⁶,2·10²⁰}, so H = 1/(2M) bounds the log
amplitude range after integrating the local positions. Directly
summed only pairs touching a terminal coordinate. Integer
square roots at 80 decimal places give outward bounds on the
squared errors. All 60 order comparisons agreed on transposition
and satisfied even the H² estimate from the independent entropy
argument. These tables test the calculation outside the gauge
model. They do not test the open physical estimate.

11:08 UTC. All16 passed on Lean 4.33.1. All 318 Thermal
modules in the index match the replay. The separate parser
matched all 1,305 reports in sequence, including 358 additions
since e5f934cd2b89. Only propext, Classical.choice and Quot.sound
occurred. No errors, 79 inherited warnings. The replay imports
compiled Mathlib, Formulation.FixedObservableContinuum and
YangMills.Construction.TransferOperators.FactsOfTheOperatorsOfACubicTorus.
These imports were not rebuilt. No external review or status change.
Check.lean SHA-256
`67dcd91a67d55e146457521625e7dcc4e1093253457751c5c099c47a785c916f`.
Check.log SHA-256
`5edd5e06c68b68829f6de50416aac10659bc370b797d4f20e2e49480754e1825`.
To generate a fresh log from the loop directory with the same
compiled imports, give a new directory as the last argument to
`python3 -B lean/Thermal/replay.py --memory 10240`.

The finite estimates remove the need to prove decay for the
last three marked links in this test. They give no upper bound
of the required size on the local sum at increasing β. I do
not have a derivation of that large-distance estimate. The
handoff records the open implication and its scale constraints.

## Handoff

**The Yang–Mills mass gap is open here.** The calibrated limit
uses βⱼ → ∞. For the SU(2) fixed-observable construction a
sufficient target is limsup d(βⱼ)/aⱼ > 0, where aⱼ is the mesh
and d is the thermodynamic pressure rate. See
[best_gap](../lean/Thermal/Extraction.lean#L38).
The positive lower bound from
[strip_wilson](../lean/Thermal/StripGap.lean) works at 0 < β < 1/14,
on every valid rectangular spatial torus and for d. The earlier
[fourth-power estimate](../lean/Thermal/FourthRate.lean) is
sharper as β decreases to zero. No extrapolation along the
calibrated trajectory is justified.

**Next estimate.** For some fixed T > 0, at infinitely many
cutoffs choose one even n ≥ 800 with aⱼ(n+4) ≤ T. On the
spatial cube of side 2n use the amplitude for n/2 time steps.
Keep an oriented tree visible on each end and order the
remaining links. With Sₙ defined in
[SquareOrders](../lean/Thermal/SquareOrders.lean) prove

    Sₙ / Z ≤ 1/1400.

[fixed_square_gap](../lean/Thermal/SquareGap.lean) then gives
a scalar gap of log(2)/T and a unique vacuum. One may instead
try 700 Sₙ / Z ≤ exp(−m aⱼ(n+4)) for a fixed positive m
without bounding the physical time. Both estimates are open.
The [strict-rate equivalence](../lean/Thermal/SquareRate.lean)
does not control the required time uniformly along the cutoffs.

[SwapGap](../lean/Thermal/SwapGap.lean) gives an alternative
target Wₙ / Z ≤ 1/2800 in the same time window. Each term of
Wₙ / Z is an expectation of a bounded loss on two independent
conditional copies with the same exterior. The tree orders on
this cube give (16n³+1)² terms. It is the sum that has to be
small. [SwapScale](../lean/Thermal/SwapScale.lean) tests the
opposite direction on a rich extraction. The [face order](../lean/Thermal/FaceOrder.lean)
separates the last three positions at each end from all the
others. For all other positions the three remaining
sides of a plaquette predict the marked link. The
[one-copy estimate](../lean/Thermal/Elimination.md#one-copy-estimates)
uses the resulting squared plaquette losses. For the
[normalized version](../lean/Thermal/Marked.md#return-to-two-spatial-boundaries)
take σ = β at these positions and 1 for the last three.
Prove that, after erasing the two prefixes, the reading R
for each pair can be bounded for the two direct samples X,Y by

    w(X) + w(Y) + c σ_f σ_e L(X_f,Y_f) L(X_e,Y_e),

where L is the half-trace loss and the continuous nonnegative
w does not depend on erased links. The coefficients c ≥ 0
and w can depend on the pair. It suffices that the sum of
E[w] + 256 exp(2)c be at most 1/5600 at the indicated periods.
The moments concern single links. They do not bound the mixed
response of the marginal amplitude. Proving a summable estimate
on that response at large β remains the central missing step of
this approach.

**Local version.** For n ≥ 55296βⱼ the [winding estimate](../lean/Thermal/Turns.md)
bounds the entire contribution from pairs involving the
last three positions by Z/4096. Use the face order on both
boundaries. It suffices to show that

    S_local / Z ≤ 1/2800

on the remaining (16n³−2)² pairs under the same physical time
constraint. The corresponding [one-copy estimate](../lean/Thermal/LocalResponse.lean)
uses σ = β on all these positions and 1/11200 in place of
1/5600. There is no independence assumption about the winding
variables in the local terms. They are part of the conditioning
data. Both local upper estimates are open.

**Calibrated window.** With FixedObservableWitnesses fix δ,T > 0
and require δ ≤ aⱼ n and aⱼ(n+4) ≤ T. The condition n ≥ 55296βⱼ
then holds eventually. [TurnWindow](../lean/Thermal/TurnWindow.lean)
shows that the omitted square sum divided by Z tends to zero
uniformly for aⱼ n ≥ δ, and gives the local criterion in this
window. With Excitation.Rich, [LocalFloor](../lean/Thermal/LocalFloor.lean)
gives some D > 0 independent of δ,T such that eventually

    exp(−DT)/1400 < S_local / Z

for every even n ≥ 800 in the fixed window. The floor is
compatible with passing the local test for large T. It prevents
a proof based on vanishing total local dependence at a fixed
physical time. The remaining target is small positive total
dependence. See [the precise quantifiers](../lean/Thermal/Turns.md#calibrated-physical-times).

**Scope.** A scalar result would still leave the common vacuum
and joint fields, their short-distance identification including
the stress tensor and operator products, the full physical
spectrum and the other groups in the
[contract](../library/cmtev-contract-r8.md#01-done-the-clay-contract).
The calibrated statements use the existing construction inputs.
The separate transfer estimates in StripGap assume only the
indicated parameters and box hypotheses. The bridge inequalities
apply only to the [specified uniform comparisons](../lean/Thermal/Elimination.md#no-go-discipline-gate).
No broader research route is retired by this record.
