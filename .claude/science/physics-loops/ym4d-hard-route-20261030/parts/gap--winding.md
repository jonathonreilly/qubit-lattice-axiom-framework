lead: OpenAI/GPT-6/configured ym-gap-1231
lease_until: 2027-01-01T04:18Z

## State of attack

**Open.** See the [handoff](#handoff) for the missing estimate.
The [thermal guide](../lean/Thermal/README.md) gives formulas
and replay instructions. Starting at a9ed0510587c9b2037e475586e5ced16d9db8581 on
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

02:10 UTC. Pushed 77f8423fcb. Shift1 checked the two-copy
construction after which two lookup probes failed and one unused
instance warning was removed. Shift2 proved a finite-step bound.
Mean1 checked positivity and order for
M(k) = ∫ u(x) u(y) w(x) w(y) k(gx,hy)
with w the spatial half weight. Here g and h have independent
gauge Haar laws, and x and y independent slice Haar laws.

For sharper control, translate the j-th scaled coordinate by s
and compensate by exp(−s tⱼ(x) − s²/2). The normalized difference
kernel equals exp(t(x)·t(y)) times

    2 − exp(−s²/2) [exp(s D) + exp(−s D)],   D = tⱼ(x)−tⱼ(y).

It belongs to the closure of finite Gram kernels. The bracket
is ≥ 2 + s² D², so applying M and taking s ↓ 0 should give
M(D² K) ≤ M(K), K the temporal kernel. Then β M(A K) ≤ 4 |E| M(K)
by summing over eight real coordinates per edge. Shift3 failed
at the derivative of the exponential difference and a sign.
Mean2 fixed both, but still failed at the last filter limit
and a closure membership argument.

02:15 UTC. Mean3 proved the coordinate limit and the action
bound. Replaced a rewrite under a lambda in mean_jump. Mean4
passed with no warnings through [WindingAction](../lean/Thermal/WindingAction.lean).
In particular, if every odd multiplier on a nonnegative
centre-invariant vacuum contracts by at most q < 1 in the Rayleigh
quotient, then β(1−q) ≤ C L². Testing the spectral and pressure
consequences in Replay2.

Separate hand check of the mean bound. For a finite collection
of entry vectors t, the Gram functions in a fresh Euclidean variable
z can be taken proportional to (zⱼ−tⱼ) exp(−‖z−t‖²). Completing the
square about (t+t′)/2 gives the factor
(1−(tⱼ−t′ⱼ)²)/4 times exp(−‖t−t′‖²/2), up to a positive common
constant. Indeed, the second moment of the centered Gaussian
with weight exp(−2‖z‖²) in one coordinate is 1/4 by integration
by parts. This checks the sign and normalization. The actual
Lean argument uses two copies and a finite translation followed by
the scalar limit, with no Euclidean integral formula as an input.

Attempt at a lower rate. For fixed x, integrate over the second
slice y and gauge g together. Flipping y at the seam while multiplying
g by the compensating centre gauge shifts the set of changed temporal
links to any of L layers. The changes have disjoint supports. For
positive weight W and a flip T, let D = (W−W∘T)/(W+W∘T). For an
odd function f one can insert D into ∫ Wf because W(1−D) is even.
If all L insertions work together this gives a contraction with
exponent at least L exp(−6 β L²). Only centre-odd tests. This
would still go to zero at large side, even with β fixed.

02:16 UTC. Replay2 passed. 514 distinct reports including 28
new ones, the same allowed axioms and 79 inherited warnings.
Same pinned dependencies as Replay1. SHA256

- Check.lean 6db97f4690dfef6fc54e352acb2ba9f16d2e03151da35839aeb48ae4b44805f7
- Check.log 5628849ba4658dab48610be770bfed6d88198b536dd94be809850c57e963b363

[QuadraticGap](../lean/Thermal/QuadraticGap.lean) proves for some
universal K ≥ 1, every β > 0, L ≥ 3, 0 < r ≤ 1,

    K L² ≤ β r  ⇒  some excited ratio > exp(−r)
                ⇒  0 < gap(β,L) < r.

For some universal C > 0 and all n ≥ 3, β ≥ C n³ implies
Pₙ(β) > log(1+1/22). In particular τₖ < C nₖ³. This excludes
that range for the ordinary small-pressure test. The calibration
is logarithmic in the inverse mesh. At a fixed physical side,
β/n³ tends to zero, so this exclusion leaves that test open
where it is needed.

02:19 UTC. Pushed 91eb9d44c2. Sheet1 proved the weighted sign
identity. Move1 failed at a dependent spatial side and a pair
projection. Move2 checked the gauge transformation, disjoint costs,
and continuous real modes extracted from positive complex eigenvectors.
Its product Haar instance was missing. Move3 supplied it via the
product of the two measure-preserving translations, and passed
odd_decay. Fixed a linter warning and errors at rewriting the
eigenfunction equation in the next file.

Improvement to try. Count only the active directions in each sheet.
A candidate eigenfunction can be tested separately against each
of the three generators. One direction costs L² links on average,
so the invariant-mode conclusion could hold below L exp(−2 β L²).
Then test equivalence of the ordinary gap at those rates to the
Rayleigh inequality restricted to invariant real functions.

02:21 UTC. Move4 checked the charged decay and the implication
for real modes with the three-direction cost, without warnings.
Replaced the uniform cost by the number of flipped directions.
Move5 checked this refinement but failed at recombining the
three Boolean indicators. Testing an explicit coordinate identity.

Independent finite check in layer_test.py. Used all seven nonempty
direction sets and each side from one through six. For every edge
and height compared the sign from two endpoint gauges and the
original cut to a direct flip at that height. 47775 comparisons,
all passed. For each of the 42 cases assigned link scores in
{−1,0,1} with Python Random(141703), used β = log 2, and summed
over every pattern of layer signs with rational weights. Checked the
identity with all insertions and the bound by the L-th power of
the single-layer hyperbolic tangent. These finite checks do not
establish the continuous inequality.

02:26 UTC. Move6 passed through [EvenGap](../lean/Thermal/EvenGap.lean).
The candidate threshold is now r* = L exp(−2 β L²). Above
exp(−r*) all positive eigenvalue ratios give a real continuous
centre-invariant eigenfunction perpendicular to the top.
The converse direction from a full gap to the invariant test
uses Parseval again. Replay3 is checking both directions.

A separate way to remove the unknown compactness constant is to
use five words W = (1,X,Y,Z,XY) in three winding matrices based
at each vertex. They carry distinct signs under the three axis
flips. Aim at total squared off-diagonal trace ≥ 5 by applying
Cauchy-Schwarz to the four-dimensional frame operator. Each
term can be split into two real tests. If the sum of the squared
increments is bounded by 480 times the separation, this gives
β(1−q) ≤ 576 L² and τₖ < 576 nₖ²(nₖ+4). Testing in Lean.

02:27 UTC. Replay3 passed. 546 distinct reports including 32
new ones, the same allowed axioms and 79 inherited warnings.
Same trust boundary as Replay1. SHA256

- Check.lean d3a8571df343704396d0f42bf6bc612ed63648fca6ecd1c8aff39e833e65b58f
- Check.log 2c8198908cde23415f5d1791580baf79a3d2417b6d4afb4ac18fb453413a5a55

[OddDecay](../lean/Thermal/OddDecay.lean) bounds the Rayleigh
quotient on continuous real tests odd under a k-direction centre
flip by ‖T‖ exp(−L exp(−2 β k L²)). For any 0 < r ≤ r*,
[even_gap_iff](../lean/Thermal/EvenGap.lean) identifies the full
finite gap inequality with the centre-invariant Rayleigh test.
[EvenSpectrum](../lean/Thermal/EvenSpectrum.lean) supplies
a nonzero continuous real top eigenfunction. Nothing here controls
the centre-invariant complement at the desired physical rate.
The restriction r ≤ r* makes this equivalence inapplicable at
any fixed positive rate as the volume grows.

A separate exact quaternion implementation in five_test.py gave a
minimum off-diagonal sum 8 and a maximum increment-to-loss ratio 96
for the 512 Q8 triples and all 262144 ordered pairs. These are
finite sample extrema only.

02:32 UTC. Pushed 3f4112fff6. Frame1 and Words1 failed on
matrix indexing, signs and the expansion of the five losses.
Words2 passed the sign cases. The entrywise conjugation, indices
after expanding the sums and the squared complex norm needed
more explicit rewrites. All candidate implications from the
word estimates elaborated. Waiting for the estimates themselves.

02:34 UTC. Words3 passed all 25 new proofs on the partial assembly
without warnings. Started Replay4. Next ask whether a local
plaquette gives a first excitation of finite energy at every fixed
β with no restriction on volume. This could supply BddAbove (rates T)
in [counting_iff](../lean/Thermal/CountRate.lean) and the pressure
limit for general β. The existing [calibrated_limit](../lean/Thermal/Extraction.lean)
already gives a sharper result along the special extraction.
This new aim is an upper bound on energies. Positivity of the
limiting rate would be an additional, separate task.

02:37 UTC. Plan for an arbitrary positive β. Use
F = halfTrace of a plaquette, A its vacuum mean and G = F−A.
Reserve degrees zero and four of the exponential of the temporal
score on those four links. Dominate the rank one kernel G(x)G(y)
in Gram order. On nonnegative functions the temporal factor
from the remaining links is at least exp(−4β) times the original
one when all constant offsets are kept. This predicts

    form(Gu,Gu) ≥ w exp(−4β) form(G²u,G²u)
    w = min(1/2,(β/2)^4/(24·8192)).

Try to show u(hx) ≥ exp(−6β) u(x) for left translation h on one
link, using four spatial plaquettes at half cost plus one temporal
link. Averaging over h should then bound the variance below by
d = exp(−12β) times the Haar mean of the squared half trace.
Positivity on G²u−d u should give an excited ratio ≥ d w exp(−4β).
The powers of β would be suitable for the strong coupling end.
These are targets pending proof.

02:38 UTC. Replay4 passed. 571 distinct reports including 25
new ones, the same allowed axioms and 79 inherited warnings.
Same trust boundary as Replay1. SHA256

- Check.lean 0f410bf188fca95859bf837823216ad21ab52162783d486f02084650abe5c07d
- Check.log 9a531e1badcc398880f18bd08ceb2abeceddffa0311b190ab652c5e228efb363

[ConcreteGap](../lean/Thermal/ConcreteGap.lean) proves
0 < G < r for β r ≥ 576 L²(1+r), L ≥ 3, r > 0 and β > 0.
Thus 1152 works for K in the previous result when r ≤ 1.
[ConcretePressure](../lean/Thermal/ConcretePressure.lean) proves
the strict crossing estimate τₖ < 576 nₖ²(nₖ+4) using r = 4/n.
This leaves both the delay and the physical lower rate open.

02:42 UTC. Pushed 4a1004da51. Local1 passed the Gram algebra
except for a scalar argument, with one failed lookup for a
measure-preserving identity. Local2 checked the power series
argument, including reservation of the two terms, but timed out
on products of matrix entries. Reversed the order by trace
inversion before expanding. Local3 had an extra tactic in that
calculation and no right Haar instance. Used the cyclic trace
to change to left invariance. Local4 passed the Gram estimates
and the variance estimate including the one-link cost. The
remaining error there concerned pulling the invariant multiplier
out of the averaged kernel. Local5 tests the corrected equality
together with the gauge invariance, centering and form inequality.

02:45 UTC. Local5 passed the gauge calculation. Local5 and Local6
needed type annotations for absolute values and iterated
subtractions in the quadratic form. Local7 passed without warnings
through existence of the pressure limit for every positive β.
Replay5 in progress.

Independent finite calculation in local_test.py. Used Q8 on one
square with integration over the four links at fixed plaquette
holonomy. For exp β in {2,3,4,6,8}, a direct sum over the three
free links agreed with the fourfold convolution of the single
link weight for all 64 pairs of holonomies. Omitted the common
positive constant offset from both sides. For α in
{−1,−1/2,0,1/2,1} subtracted the centered rank one matrix at
weight (exp β−1)^4/(16·24·8192), at least as large as w.
All 200 leading principal minors were strictly positive in
rational arithmetic. This checks the orientation, one finite
analogue of the coefficient and the constant subtraction.
It cannot establish the SU(2) result.

02:46 UTC. Positive direction, strong coupling. Seek constants
0 < c ≤ C with c β⁴ ≤ exp(−d(β)) ≤ C β⁴ as β decreases to zero.
This would determine the coefficient of log(1/β) even after taking
the large-volume limit. It would not reach the opposite end β→∞
where the continuum calibration lies. No inference by continuation.

The upper bound on d is already consistent with this goal.
For the lower bound inspect the vertex gauge average on side
six. Write X = ∑ mark and M(t) = ∫ exp(tX). Bipartiteness
predicts symmetry, and no parallel edges should force
∫ X² = 648 κ at any pair of input slices. Compare the fourth
order remainder to M(1/32) via the positive cosh series.
The matching argument in [GaugeUpper](../lean/Thermal/GaugeUpper.lean)
gives M(1/32) < 7. This would leave spread at most 6(32β)⁴.
Aim to turn the relative error of a rank one kernel into
an estimate on the cube sum cubic in that error. Use
[twice](../lean/ShortSteps/Double.lean) retaining the initial
size. The previous [fixed_rate](../lean/Thermal/FixedRank.lean)
only gives a fixed lower rate.

02:48 UTC. Replay5 passed. 624 distinct reports including 53
new ones, the same allowed axioms and 79 inherited warnings.
Same trust boundary as Replay1. SHA256

- Check.lean cd0ec6537f6cd551ede3704d20f8d98b4b631d929820ebce87a005b612e68cfa
- Check.log 312ec83723cf227f027ce9ce41849b6c885c9c21b9f98ef1d801b902c50f7d6f

[LocalLevel](../lean/Thermal/LocalLevel.lean) proves the
bound planned at 02:37. Put D = −log min(1/2,κ w exp(−16β)/2).
[LocalCeiling](../lean/Thermal/LocalCeiling.lean) gives
0 < G < D for every valid rectangular box at fixed β > 0.
[LocalLimit](../lean/Thermal/LocalLimit.lean) gives
10082 Pₙ > exp(−D n) for n ≥ 3 and existence of the finite
pressure rate d(β) ∈ [0,D]. The positivity question is separate.

02:50 UTC. Pushed f1606dc1a7. Six1 proved the graph claims.
Six2 failed on a centre element in the middle of a product and
the order of two finite sums. Six3 proved their sign relations,
the degree-four remainder inequality and the reference estimate
at 1/32. The lookup for the exponential series had three unknown
names, but the cosh series was available directly. Six3 still
failed when summing the diagonal and missed the Haar positivity
statement in the partial source. Testing the full moment,
relative error and cubic trace comparison.

The interval [A,A+2r], r=3(32β)⁴, A≥1 for the gauge integral
after division by the minor factor suggests an improved relative
error r/(1+r). Take the common approximation A(1+r/(1+r)).
The resulting inequality r/(1+r) ≤ 1/6 would hold for β ≤ 1/63.

02:53 UTC. Six4 passed the direct error estimate without warnings.
The variable version of [kernel_square](../lean/Thermal/Square.lean)
gives (1−r²)‖T‖²_HS ≤ ‖T‖². At r≤1/6 this bounds the excited
cube sum by (36/35)r³ after bounding each ratio by r. Six5 proved
the latter step and the scalar estimate on r/(1+r) but failed to
use r/(1+r)≤1. Six6 changes to direct division and tests the
dyadic implication for all large cubes and the best pressure rate.

02:55 UTC. Six6 passed through the trace comparison, then a
natural-number power bound needed an implicit index and Lean
warned on the exponent 800. Six7 passed the new proofs through
[fourth_order](../lean/Thermal/FourthRate.lean). Two lookup probes
for the sequence limit failed. Replaced them by the defining
filters. Six8 passed the entire partial source including
[fourth_limit](../lean/Thermal/FourthLimit.lean), without warnings.
Checking Replay6.

Separate check in six_test.py. Enumerated the graph by unordered
pairs at periodic distance one. Encoded edges by incidence subsets
and counted the zero coefficient of each power of the sign sum
by convolution with symmetric difference. This averages over all
2^216 vertex sign choices with unit weights on edges. The first
four moments were 0, 648, 0, 1273968, with 648 simple squares.
The signs are a finite analogue. For the scalar inequalities,
checked exp(3·648/32²)<7 with a degree 20 rational expansion and
geometric tail, and the endpoint η=1048576/6299563 at β=1/63 with
exact fractions.

02:58 UTC. Returning to the physical upper estimate for the crossed
integral. Prior [compression analysis](../library/gap-compress-opus.md#11-identity-i1-the-thermal-sum-is-a-chi-square-mutual-information-proved)
considers the ground-state Markov law. Here try the *squared*
cylinder with density k(x,y)²/M and a positive reference Q(y).
A completely different time normalization matters. The hoped-for
upper estimate is on S(2t) for the t-step kernel k. No vacuum
function required in the premise.

Replace k by the square root of its mean square over one final
link at a time. Do the same to Q. For each step k,Q → K,P
try to bound the nonnegative quantity

    ∫ k² log(k P / (Q K)).

At each choice of all other links this compares just two
conditional one-link laws. The sum over an ordering should be
∫ k² log(k/(u Q)), with u the final row norm divided by the
reference norm. Then M minus the sum is at most the integral
of k u Q, hence at most √M ‖T‖^t. A cost of M exp(−2tr)/400
would give a seed for the exact rate r by dyadic_best.
No bound of this type is yet available at the calibrated scale.
Test the reduction first.

02:59 UTC. Replay6 passed. 666 distinct reports including 42
new ones, the same allowed axioms and 79 inherited warnings.
Same trust boundary as Replay1. SHA256

- Check.lean c95f8ef1723d784a95bd7054b4e947a454e21a3ad686e7d483a4807e72ec8301
- Check.log 3ca32236eea0600f176a321763f8f34961201fa7e617c9ee5e4623a796ceedbd

For 0 < β ≤ 1/63, η = 3(32β)⁴/(1+3(32β)⁴), both d(β) and
every finite gap on a cube of side at least six are bounded
below by −log(5η) > 0. The upper bounds on both are D from
Replay5. Therefore cβ⁴ ≤ exp(−d(β)) ≤ Cβ⁴ at this end,
and d(β)/log(1/β) → 4 after the volume limit. This does
not control any tail of a calibrated extraction.

03:05 UTC. Erase5 partial replay checks the chain identity,
nonnegativity of every link cost, and row_factor for continuous
strictly positive amplitudes. Full coverage of the final links is
essential in row_factor. Repetitions are allowed. The product uQ
has the mass M of k and M minus the chain cost is at most their
inner product. The inequality is log x ≤ x − 1 applied to uQ/k.
The next question is whether the converse can lose just a
polynomial in side length, so this test detects the same rate.

03:09 UTC. Partial replay EraseGrid1 verifies the forward implication.
For 0 ≤ ε ≤ 1/400 the thermal sum S at period 2t is at most 5ε/2
if the cost for t steps is ≤ εM. From a single box of side 4t,
ε = exp(−2tr)/400 gives both d(β) ≥ r and the lattice lower bound
r on all larger cubes. Here t counts transfers. The Lean index
is t−1. The reverse route uses q(y)=k(x₀,y) and
u(x)=k(x,y₀)/k(x₀,y₀). Try choosing the anchor p=(x₀,y₀)
by averaging the determinant against two independent Haar pairs.
By gauge_bounds the log of the cross ratio should be ≤ 2β|E|
regardless of t. A polynomial loss would preserve every strict rate.

03:10 UTC. Independent finite check in entropy_test.py and
entropy_test.log in the local run directory. Counting measure, two
rows, eight columns, explicit two by two eigenvalues, determinant
enumeration and conditional probabilities computed by grouping.
All six orders worked. The example k(x,y)=1+δ(−1)^(x+∑yᵢ)
with δ=1/2 has thermal sum 1/4. Every separate final bit is
uniform even given x, hence gives zero unconditional cost against
a constant. The full cost divided by M is 0.1840321. All of it
appears when the other two bits are retained. The chain cannot
in general be replaced by a sum of single-link marginal tests.
This is a finite auxiliary example, outside the Wilson lattice.

03:13 UTC. Reverse bound in EraseGrid2. For every β>0, valid box
and t≥2 there exists one row x₀ independent of the order for which

    C(k,k(x₀,·))/M ≤ (32β|E| + 12) S(2t).

The integral of the squared determinant is 2(M²−Z(4t)).
Pointwise log(a/b)≤H gives
a² log(a/b)−(a²−b²)/2 ≤ (4H+3)(a−b)² by separating a≤2b.
The terminal cost inequality takes care of the normalization of
the product. The row selection averages the error multiplied by
k(x₀,y₀)² to remove its denominator. Both strict implications
for d(β) check in the finite proof. Removed one unused assumption
from loss_absorb. Replay7 now includes the scalar implication.

03:17 UTC. Replay7 passed with 728 checked reports, 62 new ones.
Same allowed axioms, 79 inherited warnings and trust boundary.
SHA256

- Check.lean 26e9d1b30da49c902ea626aa3e12ad6f1e91da3e714168cfee1ae6ec5a7da66f
- Check.log c227a59425b42d222bba5ff5d5415426dda02eadf5e05d72c911f5d82548eec1

[BoundaryGap](../lean/Thermal/BoundaryGap.lean) verifies the
equivalence to the hypothesis of best_gap when each smaller
positive mass is tested. A fixed positive physical mass passing
infinitely often would suffice. It remains to find such a mass.

Next try q equal to the square root of the final marginal density
without normalization. Test whether conditioning on a distant
slice must change one final link law on average. Keep the supremum
over subsets separate from any supremum over configurations.

03:19 UTC. Marg1 confirms the exact splitting against the actual
marginal q(y)=√∫k(x,y)²dx. For every partial list, using any
other reference adds a nonnegative cost, equal to the chain cost
of q against the other reference. Marg2 checks the one-link bound.
Changing one final link multiplies k by at most exp(6β). The bound
survives an arbitrary list of marginalizations and also holds for
q. Each normalized link charge against this q is ≤ 12β and ≤
(32β|E|+12) S(2t). These are averaged conditional divergences.
The maximum under consideration varies the set of links hidden
and the link tested. It does not vary the conditioning values.

03:20 UTC. Independent finite test in marginal_test.py and
marginal_test.log. Enumerated every subset for positive two-row
kernels with one, three, five and seven final bits and two
interaction strengths. Computed mutual information from Shannon
entropies of projections, with a biased Bernoulli law for the
reference penalty. Checked the split, cap twice the log oscillation
of the amplitude, total versus number of links times maximal charge,
and thermal lower bound on total by explicit eigenvalues. No
Wilson calibration or inference from these floating point tests.

03:22 UTC. Marg4 verified the decay law for linkPeak even at
d(β)=0. A different declaration already used cells, and the
physical inequality after field_simp had already cancelled the
positive logarithm. Fixing both. The [earlier conditional
calculation](../library/gap-seed4-astra62.md#many-dense-histories-in-the-same-reveal-order)
treats a neutral projection, delayed links with bounded known
detours and a different aspect ratio. It gives no inverse-volume
estimate in the ordinary problem at all positions of one order.
I have not assumed its hand estimates.

03:23 UTC. Marg5 passed. The finite signal also admits a witness
in every prescribed order if d(β) lies below a proposed rate.
The extra physical conclusions are in Replay8. For n=2t (t actual
transfers), N=24n³, define J as the supremum of normalized link
costs against the true marginal. On an extraction with finite
dⱼ ≤ D₀aⱼ, take D=D₀+1. A witness should obey

    400N j(e,H) > exp(−D aⱼ n)

where j(e,H) is half the conditional mutual information of e
with the opposite face given all links H after e in the ordering.
If aⱼ n ≤ T, this forces J/aⱼ³ above exp(−DT)/(9600T³).
The complementary estimate J/aⱼ³ ≤ 1/(19200T³) infinitely often
at some fixed T would suffice, with no rate hypothesis beyond it.

03:27 UTC. Next attempt. Test one link on each boundary while
retaining a specified set of other links at each end. Use f for
the initial link, e for the final link and k for the current
amplitude after all other unobserved links are integrated out.
Write A, B and C for integrating out e, f or both in the same
square-root convention. The product conditional amplitude is
p=AB/C. Try to prove for every approximation h to log k that
is additive in the two tested links

    ∫ k² log(k/p) ≤ ∫ (k²+p²) (log k−h)².

For this it is important that k² and p² have the same marginal
on dropping either of the two links. The interaction estimate
would permit arbitrary one-link potentials including large
spatial boundary terms, with no factor exponential in β.

03:27 UTC. Replay8 passed. 777 checked reports, 49 new ones,
same allowed axioms and 79 inherited warnings. SHA256

- Check.lean 65bdde7adae74e50538a44807a81765ccedf0b2dca71692eb9d46db939b1f6fc
- Check.log 898ea1d6a1ef3563213e184f4b02e8cfc87d1fd2b463c5a48f3a2c6a39de1e59

Both the lower witness for every ordering and the sufficient
one-order estimate are now in [PeakGap](../lean/Thermal/PeakGap.lean).
The former uses the richness hypothesis of calibrated_limit.
The sufficient estimate remains a hypothesis. No independent review.

03:29 UTC. Finite checks in interaction_test.py and
interaction_test.log. Enumerated 12 pairs of orders per scale
on positive five-bit laws split into two and three bits. Tested
six scales. The two-link information from projected Shannon
entropies agreed with direct conditional relative entropy. The
sum recovered the whole information and the error estimate held
using the additive fit anchored at zero in both coordinates.
This checks the coefficient and marginal normalization on these
examples only.

03:32 UTC. Pair4 checked the additive error bound and the
two-sided decomposition after fixing two underspecified terms
which exhausted the Lean heartbeat budget. Earlier checks failed
on those terms and algebraic normalizations. In the reverse
direction a rewrite hit the left product first. Pair5 now tests
the correction, using the candidate h=log p and a loss
4(1+12β)². At fixed β a polynomial loss in side also preserves
all strict rates.

03:33 UTC. Pair5 passed including the reverse inequality, the
ordinary finite spectral implication and its strict converse.
For any two full orders, let the tested pair run through their
N² positions. At each position use the amplitude with the earlier
links in the respective orders integrated out. A sufficient
normalized squared error is exp(−rn)/(400 N²) at every pair, where
the error uses k²+p² and the normalizer is M=∫k². For a strict
rate below d(β), even the fit log p eventually attains this at
every pair for every pair of orders. The side threshold can vary
with β and the strict rate. In particular there is no uniform
pass along the extraction from this statement.

03:39 UTC. Replay9 passed, 828 reports including 51 new ones, only the
allowed axioms and 79 inherited warnings. Source SHA256
af8404edc45902c093620fb71daebec7ab8044f16bea08369740b2f19642c34f,
log SHA256 d2b9bfda183b926b6beacae3ae0521a9521e1265931971ce62b42e85dbf0462a.
Next, sum over both orders to avoid charging the largest pair cost
once for every pair. The reverse inequality needs the same constant
for each pair and no uniform smallness.

03:40 UTC. Pushed e986a375fc. Ord1 checked exact summation over
two orders. concentration_test.py used rational remainders after
ten terms of log(1+z) on the binary auxiliary example
k=1+δ(−1)^(x₁+y₁), δ=1/100, with uniform bits on each side.
M=1+δ². In any order the active pair contributes D/M greater
than 1/(400·6²) but E(log p)/M below 1/800, with p=√M.
Dropping either active bit gives a constant squared density.
Every other tested pair has k=p, including spectator pairs
while both active bits remain. Thus at six or more bits per side
the uniform sufficient bound fails even at zero rate, while the
sum is below the fixed-time threshold. See concentration_test.log.
Finite diagnostic only, outside the Wilson problem and Lean replay.

03:41 UTC. Ord2 checked total_lower and total_upper, the direct
finite implication, independent_below and total_below. The first
full build rejected a name collision with Scale before calling
Lean. Renamed the family of approximations to AdditiveFits and
started Replay10b including the continuum consequences. No
proposed smallness bound has been substituted for a proof.

03:44 UTC. A further weak-coupling idea for the first crossings.
One cannot simply replace an entropy estimate by a uniform
finite-volume gap in the abstract trace argument. See the
[stratified comparison](../library/gap-seed-audit-fable.md#45-what-st_q-settles-and-what-it-does-not).
The count is a separate issue there. The conditional error
estimate still needs a Wilson argument.

Try sharpening the winding bound instead. The deterministic
line_cost loses a factor L from Cauchy-Schwarz on the path.
For one link with real coordinate vector v in eight dimensions,
write k=exp(β x·y/2). Together with its differentiated features
the kernel k should give the positive Gram array

    k times [[1, x_j], [y_i, y_i x_j + (2/β) δ_ij]].

Tensor these over distinct edges. A multilinear entry F of the
full path has first row F(x) and first column F(y). Subtract
F times the undifferentiated feature. The resulting Gram kernel
is k_path times the sum of errors from replaced edges, minus
k_path times (F(x)−F(y))². Every replaced word is a product of
unitaries and coordinate matrices of norm at most one. This
suggests an integrated cost bounded by (1+16/β)^L−1 per real
entry, and a crossing upper bound of order n². No independence
assumption on the Wilson links is intended.

03:45 UTC. Replay10b passed, 846 reports including 18 new ones.
Allowed axioms only, same 79 inherited warnings. SHA256

- Check.lean 6cca0df5888cbc7137e1b33d6ca050a7e3dfeae4ef1f2748808d91ae386f4eeb
- Check.log a1fe7b2b4e74da69420e5bec992a25c46ad1255e4c93b6fec3d86711ca261f2a

[TotalGap](../lean/Thermal/TotalGap.lean) reduces the scalar
problem to a sufficient upper bound of 1/800 for the total
normalized error at bounded physical time infinitely often.
Theorem calibrated_total proves a positive lower bound at
bounded physical time under richness. It does not supply
the required upper estimate.

03:50 UTC. The abstract Gram bound word_gram_bound checked in Arr9.
It uses finite arrays of continuous real kernels and their uniform
limits. The mixed derivative follows by factoring two first
differences and separating the diagonal exponential correction.
Expanding the tensor product indexes the error by replacements
of an arbitrary nonempty subset. Arr1 omitted a geometric dependency,
Arr2 a filter namespace, and lookup probes had unknown names.
Arr4 through Arr8 found errors with differentiated exponentials,
the order of finite sums, a reversed equality and evaluation of
continuous maps. The remaining errors in Arr9 are lookup probes.
Next specialize the multilinear polynomial to the ordered matrix
product, prove the uniform replacement bound and verify that a
winding uses distinct links.

03:56 UTC. Arr12 verified the multilinear coefficients of the
ordered product and the column bound after arbitrary replacements.
Arr13 to Arr15 verified the factorization of the ordinary Wilson
weight, the distinctness of the links and the integrated bound

    M((F(x)−F(y))² k) ≤ ((1+16/β)^L−1) M(k)

for one real coordinate F of the winding. M is the identical
nonnegative endpoint functional used in ActionMean. Failures
included rewriting under a lambda, the complement instead of the
path and a stale variable during extraction of walk_coord.
Arr15 still failed on rewriting the sum of the gauge-invariant
tests. Arr16 checked all steps through quadratic_first with
one linter warning. Factored out the two common spectral steps,
removed the warning and started Replay11.

Numerical check in path_test.py and path_test.log. Compared
quaternion products with complex matrices, and used 16 by 16
Kronecker products of real matrices to compute the mixed
derivative contractions. For each length 1, 2, 4, 8 and 16
took 29 paths, β=64 times length. On these samples all four
independent coordinate Gram matrices had positive least
eigenvalue. Checked the entrywise majorant and the averaged
loss on 40 nonnegative endpoint weights per length. Floating
point diagnostic only. No eigenvalues of the Wilson transfer
operator were inferred.

04:01 UTC. Replay11 passed, 906 checked reports, 60 additional
ones. Only the allowed axioms, 79 inherited warnings. SHA256

- Check.lean 9fc8e2416f99d4302eef0534cfa33786355af81c4ce9bdbc4199c911f47dfc92
- Check.log b0e4599496c4373b9a507b7438b67ee1d2e6b7108cfa2df59e1b9027b46d9270

[LinearGap](../lean/Thermal/LinearGap.lean) gives 0 < G < r
on cubes with side L ≥ 3 when βr ≥ 9216 L(1+r), r>0.
The improvement over the previous constant takes effect for
L>16. [QuadraticCrossing](../lean/Thermal/QuadraticCrossing.lean)
gives τₖ < 4608 nₖ(nₖ+4). The upper bound on the crossing is
still much larger than the logarithmic scale of interest.

Next test a comparison of thermal pressure with mutual
information that is uniform in volume and coupling at the cost
of doubling time. For a fixed box let I_n denote the full
mutual information in the law with density the square of the
n/2 step kernel divided by Z(n). Try to show

    I_{2n} ≤ 2 log Z(n) − log Z(2n) ≤ 2 I_n.

Finite check in time_test.py and time_test.log. Used SVD to
compute the operator norm, symmetric eigenvalues for the thermal
sum and Shannon entropies on both projections. Checked 3168
equal and unequal splits on 48 positive matrices, including
ones close to identity. No Wilson inference from these tests.

04:06 UTC. Time1 failed when rewriting the reference weight
inside a log with a positivity argument. Use definitional
equality instead. Time2 checked the lower bound, failed at
addition under an integral and the order of associating a
product for Fubini. Time3 checked both estimates for arbitrary
time splits, failed only when commuting the wrong product
in the equal-time specialization. Time4 in progress.

On the enlarged cube the existing three spatial crossings
give a factor 64 on log(1+S), where S is the excited sum.
Doubling time and space should thus cost at most 128 on the
original log(1+S). For the lower bound sharpened exp(4) ≤ 126
to exp(4) ≤ 55. The winding test then gives S > 1/55 if
β ≥ 4608 n(n+4). This is in the opposite direction from the
smallness needed to seed a gap.

04:08 UTC. Time4 passed on the spatial crossings, equal and
unequal time inequalities, weak_info_floor and weak_total_floor.
Lean derives I_n > 1/56 and 112 times total error > Z above
the stated threshold in β. Started Replay12 with the calibrated
implication in InfoGap and 932 axiom reports requested.

04:10 UTC. Can small pressure give small information without
doubling time? For general positive transfer matrices consider
D=d+1 states. With probability x keep the state, otherwise
resample uniformly. Choose d x⁴ = a in (0,1). The pressure
at period four is at most 2a. The opposite-face law is the
entrywise square of the two-step matrix divided by 1+a. Its
diagonal carries at least a/(1+a) in total and the marginals
are uniform. This suggests I ≥ a log D/(1+a) − 1.

Exploratory only. refresh_test.py compared an explicit sum over
the intermediate state to matrix products, joint KL and traces
in 20 cases. The reduced computation in refresh_test.log at
a=0.001, d=10^1000 gave pressure about 0.002 and information
about 2.29. These matrices need no spatial lattice. The
example cannot decide the Wilson inequality. Started Refresh1.

04:12 UTC. Replay12 passed. 932 reports, 26 more than Replay11.
Only the allowed axioms and the same 79 inherited warnings.
SHA256

- Check.lean fa5f8326a93522d0c483027538aef4084c529d2c95d4573497170fd50182329f
- Check.log 907f42e7450a8cec80b6465620caf8b0910adb3ed8de793e5a228db90ae18d5d

[BoxInformation](../lean/Thermal/BoxInformation.lean) proves
the sandwich at fixed spatial box. With doubling of both time
and space, [ScaleInformation](../lean/Thermal/ScaleInformation.lean)
gives I_{2n}(4n) ≤ 128 P_n(2n). The scalar implication in
[InfoGap](../lean/Thermal/InfoGap.lean) needs I_n(2n) at most
log(1807/1765)/2 on one even period n ≥ 800 with a_j(n+4) ≤ T
for infinitely many j at fixed T > 0. It gives mass at least
log(2)/T. The information hypothesis remains open.

04:13 UTC. Refresh1 failed on implicit matrix coercions in
the marginal calculation. In Refresh2 a power bound needed
a conversion from strict positivity to nonnegativity.
Refresh3 passed the finite matrix example. The full
builder then detected a name collision with Swap. Changed the
new definition to refreshLaw. Replay13 started with 947
reports requested.

## No-Go Discipline Gate

**N1. ATTEMPTED.** The sole claim tested here is a universal
same-period implication. Do there exist ε > 0 and a finite C
such that for every finite dimension and every real symmetric,
positive semidefinite, entrywise strictly positive stochastic
matrix T, P₄ < ε implies I₄ ≤ C? Use the full pair of opposite
labels at period four, counting measure and Z(k) = Tr(T^k).
[SamePeriod](../lean/Thermal/SamePeriod.lean) constructs, for
each ε and C, a matrix with P₄ < ε and C < I₄. A bound with
fixed constants would also have to apply to this family.

**N2.** A single implication. No pair of independent conditions.
The Wilson estimate is outside this claim.

**N3.** Rechecked the definitions and scanned Refresh and
SamePeriod for implied premises. No hits for the listed
assumption phrases. The dimension is free. The row and column
marginals, symmetry and positivity are proved. Finite numerical
checks play no role in the proof.

**N4.** No prior negative witness used. [FactorLimit](../lean/Thermal/FactorLimit.lean)
concerns pointwise product approximations on Wilson slices.
That is a different question.

**N5.** The conclusion concerns full-label information and a
full trace on a finite matrix. No estimate of a single Wilson
link, any one spectral mode or any spatial block is excluded.

**N6.** Changing log base rescales both observables and leaves
the quantifiers intact. Bounding the dimension would change the
premises. [BoxInformation](../lean/Thermal/BoxInformation.lean)
obtains an upper bound at doubled period. That changes the
left hand side. No physical premise or new axiom is required.

**N7.** A critic should insist on the Wilson kernel and the
spatial crossings. The example discards gauge averaging and the
three directions in which the torus can be reinterpreted.
[ScaleInformation](../lean/Thermal/ScaleInformation.lean)
uses exactly those crossings to control I at twice the period
on the larger cube. A uniform bound on the sum over conditional
interactions, from the spatial plaquette geometry, might
control information at the original period as well. The
matrix example gives no reason to reject that attempt.

**N8.** At 055173bb17 and cached main 8b11ae2bb95e the
search covered 232 and 234 no-go ledgers respectively and
39 documents with the generic negative terms in each tree.
No match for mutual information, same period, inverse purity,
boundary entropy or thermal pressure in those sets. A separate
search in the research library finds [M-1r](../library/gap-m1r-astra62.md#information-at-any-time-separation),
which uses growing spatial dimensions at fixed lag. It bounds
information from below without the requirement of small
pressure. No claim about retirement of that distinct problem,
or priority. Remote PR state unknown.

04:18 UTC. Replay13 passed on Lean 4.33.1. All 947 distinct
reports checked, 515 above the original 432. Only propext,
Classical.choice and Quot.sound. The 79 warnings were inherited.
The raw baseline Base.log SHA256 before the filename substitution
was d0bdbf58a5aa2c733b79298a80f0ca224c3e49ae9950019f7cb692079232fe76.
Final replay SHA256

- Check.lean 9234d75a1686ec3cafe7e61b17e02035180ee16125ed4f6cd1d2b682f22a128f
- Check.log 95d4913748b3e3b208b73e7369705d4ab2b0c6b0f20fcd46a5775bdb16797e96

Cached N5 scope report from the axiom log and author review

```
per_element: refresh_entry proves strict positivity of every transfer matrix entry
per_site: checked and not executed — the labels have no decomposition into spatial sites
per_mode: checked and not executed — the construction needs no individual spectral mode bound
per_block: checked and not executed — there is no spatial block partition of the label set
lattice_wide: same_period_failure compares full matrix traces and full-label information only, without a Wilson lattice
```

This is a finite matrix example. No inference of impossibility
for the Wilson theory, and no novelty or audit claim. The replay
uses the installed external libraries, with the same trust boundary
as Replay1. No separate rebuild of Mathlib or the upstream
construction, PR validation or independent physics review.

## Handoff

**Open.** On the SU(2) fixed-observable extraction let dⱼ be
the large-volume decay rate at coupling βⱼ and aⱼ the mesh.
The missing step in [best_gap](../lean/Thermal/Extraction.lean)
is limsup dⱼ/aⱼ > 0. This is sufficient for the centred scalar
hierarchy. Even success here would leave the joint field
construction, the short-distance comparison including the
stress tensor and OPE, the full physical spectrum and the other
groups in [the contract](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
to establish.

**What is available.**

- [LocalLimit](../lean/Thermal/LocalLimit.lean) proves existence
  and finiteness of the pressure rate at every β > 0.
  [FourthRate](../lean/Thermal/FourthRate.lean) gives a strictly
  positive volume-independent lower bound at 0 < β ≤ 1/63,
  side ≥ 6. [FourthLimit](../lean/Thermal/FourthLimit.lean)
  gives d(β)/log(1/β) → 4 as β decreases to zero after the
  volume limit. The calibrated couplings leave that interval.
- [LinearGap](../lean/Thermal/LinearGap.lean) controls the gap
  **from above** when the spatial side is small compared to β.
  [QuadraticCrossing](../lean/Thermal/QuadraticCrossing.lean)
  bounds the location of the first crossings from above.
  The physical argument needs control of their delay.
  The rate from the centre shifts alone decreases with large side.
- [PeakLimit](../lean/Thermal/PeakLimit.lean) identifies the
  rate in one-link conditional information at each fixed β.
  [TotalGap](../lean/Thermal/TotalGap.lean) and
  [InfoGap](../lean/Thermal/InfoGap.lean) leave finite estimates
  on the actual Wilson cylinder. Passing to the fixed-β limit
  does not control when the estimates start along the cutoffs.

**Next decision.** Try to control the sum of errors in
[TotalError](../lean/Thermal/TotalError.lean) on one even
period n ≥ 4, spatial side 2n, with n aⱼ ≤ T at infinitely
many cutoffs for a fixed T. For one pair of full orders and
one allowed family H, an upper bound 800 E(H) ≤ Z suffices.
In particular the target concerns a sum, so the method can
afford exceptional pairs. A promising place to use spatial
information is the change of log conditional density when
the two marked links are replaced in a partially integrated
cylinder. It would be necessary to control the error averaged
under both the original and recoupled laws, including the
dependence on which links have been integrated out.

The available one-link bound grows with β before summing over
pairs. The determinant comparison requires an estimate of the
excited sum itself. The new upper estimate on information at
doubled period needs small pressure at the preceding period.
These steps leave the same upper bound to prove. The calibrated
lower estimate also precludes seeking vanishing normalized
error on bounded physical scales. A small constant could work.
An alternative is one unrestricted n with 400 E(H)/Z ≤
exp(−m aⱼ n) for fixed m > 0. Neither upper bound has been
derived here. Optimizing the displayed constants or producing
more algebraic forms of these tests would leave that input
unchanged.
