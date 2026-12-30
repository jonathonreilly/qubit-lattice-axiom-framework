lead: OpenAI/GPT-6/configured ym-wilson-1229
lease_until: 2026-12-30T13:52Z

## Repo search

Started 2026-12-30 01:49 UTC at 17065454c648bd12a821b4cc6b8a06938d2bfece
on astra/mass-gap-laptop, the only branch served by this origin. The
shared checkout is behind. Use physics-loop/ym-wilson-1229 in a separate
sparse worktree. Procedure from the same revision. No live main,
ai/execution or PR refs. No claim of priority. Preflight allowed the
work and a push dry run. No separate worker, model-floor test or
numerical job. Memory cap unavailable. Worktree lock held.

Searched the pack and cached main 8b11ae2bb95e (research/mass-gap
and docs) for spatial summability, Riesz sequences, off-diagonal
sums, Schur products, tensor squares and grids. The closest result is
[SpatialRank](../lean/SpatialRank/Slow.lean), which allows a discarded
subspace depending on the phase and array. [Momentum](../lean/Momentum/README.md)
uses one spatial axis. [Phase](../lean/Phase/README.md) takes products
at recursively chosen locations. The search found no matching bound
for the whole cubic array.

## State of attack

The [target](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
remains open. Work first on the physical decay rate for the calibrated
SU(2) scalar sector. Use only the mathematical hypotheses in Lean.
No use of the framework axioms (Lattice, Qubit, Admissibility, Record)
or registered scale, kinetic or realized-state primitives. No fitted
decay rate, unique-phase assumption or pressure input.

## Obligations

- Lean verified the full coefficient bound for paired tests at r² and for one copy at r. The latter allows the starting age to depend on the grid.
- Lean verified the uniform spatial-difference bound exp(−2)/b² for squared norms at integer b > 0. This power is sharp on the full cone.
- gap: Control transmission by the Wilson action in physical units.
- gap: Full fields, short-distance identification, reconstruction and positive finite mass in the same vacuum for each required group.

## Work log

01:52 UTC. The Lean runner reports 4.33.1, commit 819816b2e0a3.
First test the following construction. Take two copies of the same
probe at large relative separation. At fixed grid size the limiting
matrix entries multiply. Squaring inverse-square clustering should
give summable rows in three dimensions. The separation may depend on
the grid. Check that the vacuum term is removed, and keep a strict
inequality for all coefficients and phases through the return to
finite separation and then to the Wilson tori. Compare this with
deriving summability by differentiating the spatial cluster estimate,
and with bounding the transmission through the exterior of Wilson
boxes. A criterion equivalent to a positive gap would leave the
dynamical question open.

01:54 UTC. First push 5ab73bc760. Started the combined SpatialRank
dependency build, input SHA-256
0deceb9eab3a0b9d452722f995658b4adf65b00cbc11af94ac415af8337956a2.
In Square.lean put d(k) = ‖T(k)(I−T(2))[X]‖². If d(1) > r d(0)
throughout the phase space then f(k) = d(k+1)² − r² d(k)² stays
positive. It becomes arbitrarily small. Its second difference must
be positive somewhere, as otherwise −f is convex and bounded above.
The scaled slope of the second difference of d² is monotone by
taking the separated product limit in each phase. Compactness should
give one age and positive margin across phases. This incurs r² in
place of r, sufficient for testing whether the optimal factor is 1.

01:56 UTC. Rows.lean and Products.lean written for the spatial estimate.
I use the second factor's time difference on the right to obtain a
bound B times inverse-square distance for the full complex entry.
In the product limit each complex entry is squared, not multiplied
by its complex conjugate. Taking its modulus gives the same summable
majorant. Plan to pass an error bound at four fixed ages first,
then use monotonicity in time. Dependency job 1798595591-55977 pending.

01:59 UTC. The base completed with 592 axiom reports accepted by
Phase.check. base.log SHA-256
bcdd42cad0f110fd13397a7e73c301827a1d71b4659d08e055f95d06f2d61684.
The wrapper rejected --setup=Config.lean as a filename. Submitted
the five proof files with a separate setup argument in joint1.
Window.lean budgets b/16 per raw age. Wilson.lean keeps b/4 after
passing from the phases to finite readings, at each fixed later lag.

02:05 UTC. joint1 returned 22 reports and three proof errors. Replaced
a division lemma and made the four natural indices explicit. Submitted
a fresh replay from the source bundle as full1. Separate approach for
one copy at any positive spacing below the same threshold r. The
pack's Threshold.lean proves invariance under repeated differences on
one axis. Searched for polynomial annihilators, convolution and
independence of translates, also in cached main's lg1 and ro1. I found
no analogue for a general finite stencil. If a nonzero combination
were fast, every finite convolution with it would be fast. Leading
terms make the convolution map injective. In a cube of side mN, the
additional boundary costs O((mN)²) sites for a fixed stencil. A slow
space of dimension at least N³/2 on a coarse subgrid of stride m must
then meet that image. This suggests a full-sphere estimate without
losing the rate. The common starting age might depend on the grid.

02:08 UTC. Drafted Cubes, Convolve and Translate separately during the
replay. The proposed implication is phasewise for every probe and
threshold r > 0 under reconstruction with unique vacuum and inverse
square clustering. A positive defect at any age k gives a positive
subspace at that same age on a sufficiently coarse subgrid by
phase_bound. To use it, write Qv = Pw, with v in this subspace, Q the
coarse embedding and P the finite convolution map. The fast assumption
on the stencil yields the bound (∑ |wⱼ|)² B r^t, and bound_iff would
contradict strict positivity at k, regardless of that prefactor.
The small box side N = 16 m² a works for thickness a and stride m.

02:11 UTC. Strengthen the proposed finite criterion to every phase.
Let the input X choose a fixed nonempty finite grid at spacing D > 0.
For unbounded ages k and each ε > 0 let a unit coefficient vector,
chosen after the cutoff j, have Wilson defect reading at most ε at
arbitrarily large j. At each fixed k, all_coefficients and compactness
give a minimum at most zero in the mixture. Backward propagation of
the nonpositive sign gives nested closed subsets of the unit sphere.
A common coefficient obeys the bound at all ages. Apply the existing
Excitation.separate to the tail starting at each k, using full support,
then recover X by the stencil theorem. For the converse use any unit
singleton. Critical points are D fixed before k, j tending to infinity
at each fixed k, and every phase as conclusion. Drafted Least.lean.
Jobs pending for full1 and the trial of the single-copy argument.

02:13 UTC. Independent analytic check under the same Hilbert-space
assumptions, outside Lean. Set v = (1−T(2))[X] and H = T(1)². For
0 < r ≤ 1, a positive slope of the scaled moments of H somewhere is
equivalent to a nonzero projection of v on (r,1]. A nonzero projection
gives mass on [r+ε,1] for some ε > 0 and thus unbounded scaled
moments. Conversely support in [0,r] gives a nonpositive defect.
For each D > 0 the discrete translation spectral measure of v has
square summable Fourier coefficients by the moved entry estimate at
k = 0. Plancherel and uniqueness of Fourier coefficients of finite
measures give an L² density. The measure of the projection is
dominated by this measure since H commutes with the spatial shifts.
A nonzero trigonometric polynomial on the three-torus vanishes only
on a null set by one-variable root counting and Fubini. Multiplying
by its squared modulus cannot remove the projection. This checks
the threshold conclusion without the finite-box rank count.

For the product check use the law of λμ for two independent draws
from the normalized spectral measure of H on v. Its mean exceeds r²
if d(1) > r d(0). Weighting by (1−λμ)² retains nonzero mass above r²
since v is orthogonal to the fixed space. The positive slope argument
then applies. On the matrix side Cauchy–Schwarz on pairs i,j with
weight |aᵢⱼ|² gives the same bound from the maximum row and column
sums. These checks do not replace kernel verification or review.

02:13 UTC. Full1 passed job 1798596256-59973, with 614 axiom
reports including 22 new ones checked by Phase.check. Only propext,
Classical.choice and Quot.sound allowed. Queued and local Check.lean
SHA-256 fbfda1ad3b1b203a8fc271ecd116ac965e0990ea6e17552ac56345afc96618e3.
Check.log SHA-256
95dd7366bb59cfe3e79176976ecef6c9d19e944f9f5d2eae9d8ef2a2cd93170f.
[Paired.su2](../lean/Paired/Wilson.lean) proves the common full
array bound for finite separated products with factor r². Imported
libraries supplied by the lab runner. Research status unchecked.
The single-copy trial and the dynamical upper bound remain open.

02:18 UTC. Paired theorem pushed at 838e6ab46e. The current draft
replaces the arbitrarily small tolerance at each k by one allowance
r^k for the finite defect, r = exp(−m)². For unbounded k take cutoff
error ≤ r^k uniformly over coefficients. Extract a convergent
subsequence of unit vectors. For any s > r and fixed earlier i,
the averaged defect at s divided by s^i is bounded above along the
subsequence by 2 (r/s)^k. Use nonnegative observations and
monotonicity in age of the scaled defect. After passing to the
limit in the vector, let s decrease to r. No extraction depending
on s or i is needed. Grid size and spacing are fixed before k.

02:22 UTC. To try fixing the starting age independently of grid size
for one copy, consider a signed coordinate swap of Euclidean time
and the largest component of the spatial displacement. In that
transfer direction each old time difference becomes a spatial
difference at a fixed shift. Momentum.spatial_cost together with
telescoping should bound such a difference after evolution for
time u by a constant times u^(-1/2) in operator norm. Eight
differences should suffice for a summable row bound. Need the
signed swaps on components and a representation by two fixed
positive-time tests after moving the separating plane. Inspecting
the imported declarations. A permutation of entries in a tuple
alone would not give that symmetry. No rotation claim yet.

02:31 UTC. The scratch declaration probe names returned errors for
unused candidate identifiers. It confirmed the lexicographic ordered
group and the dimension lemmas. Grid1 proved the volume and embedding
lemmas but failed on a missing equality decision in Convolve and on
the choice of lower bound in UniformGrid, which exhausted the default
elaboration budget. Added classical decidability locally, supplied
the full starting defect explicitly instead of zero, and raised
the budget on common_lag. Submitted full2, with the one-copy files,
the stronger tolerance and Smooth.lean. The latter tries to obtain
an eighth-difference bound directly on vectors, independent of the
rotation question.

02:38 UTC. axes confirmed comp_permInvariant only reorders tuple
entries. ComponentProperties has a separate symmetries field, so
inspect that declaration before using any coordinate change.

New route to a quantitative upper bound on the Wilson readings.
Set B = I−U for translation by one fixed physical unit, and let
E_b(n) = ‖T(bn) B^n v‖² where v is the time-difference vector.
This is the squared iterate of a normal operator. Its scaled slopes
at any positive factor should increase. A single good ratio anywhere
on this sequence thus controls the first ratio. The cone estimate
and a finite telescope suggest an upper factor 4·8/(8+4b) per step
at any b, strictly below 4 for b > 0. The normalized operator B/2
would contract exponentially per step. To bound the mass we need
4 exp(−2mb) at unbounded b for a common m > 0. Examine the converse
using the phasewise threshold theorem. No fixed b should suffice.

02:44 UTC. Full2 failed on the minimum over phase-vector pairs
and a beta-redex in the integral. The individual reports for
stencil_iff, freeze, smooth_power and fourth_decay contained only
the allowed axioms. Split compact_margin off and generalized the
integral step to a rare upper bound. Submitted full3 with Ray and
Stride. Normality gives a nondecreasing scaled slope on every
sequence E_b. Thus one ratio crossing at any order on an unbounded
set of strides gives a rare bound for B X. Use disintegration on
each tail and unchanged. Conversely the claimed gap would bound
the first ratio on every stride. No gap asserted.

Refinement to try. For |p| ≤ E one has 2(1−cos p) ≤
9(1−exp(−E))². This should compare the squared norm after a unit
spatial difference to the squared norm after I−T(1), using the
same joint law for times 1/2 and 1. At age b the multiplier
exp(−bE)(1−exp(−E)) is at most 1/(b+1), suggesting an inverse-square
upper bound for the ratio. Verify the identification of the
measures before using it.

02:48 UTC. swaps returned the field types for
SystemsWithFiveBounds.ComponentSymmetries. Both hyperoctahedral_inv
and rotation_inv hold at the component level. A rotated proof
would still have to transform supports and move the reflection
plane. No such conclusion in this build. In parallel with that
question, drafted Heat and Quadratic for the unit difference
in the original coordinates. An independent sharpness test for the
order of the bound uses the scalar multiplier
2(1−cos p) exp(−2bE) on |p| ≤ E. At E = p = π/b it is bounded
below by 4 exp(−2π)/b². This is a test of the cone estimate,
without any assertion that the Wilson spectrum contains these modes.

02:54 UTC. In Heat the new joint_times uses the given joint
projection measure at axial index zero and identifies each
coordinate calculus. This allows reuse of the measure at arbitrary
times with a different measure allowed for each input vector.
Quadratic uses that identity on x and then on T(b)x, avoiding an
assumption about a joint density. Cone treats the scalar bound by
direct multiplication. For a time-only analogue, taking the
multiplier T(2)(I−T(2)) and improving its peak uniformly would
exclude a neighbourhood of 1/2 in the spectrum. That route is
already covered by [Interior](../lean/Phase/Interior.lean).
Euclidean rotations alone have yet to be related here to a
spectral statement on real momentum. The comparison for the
original coordinates uses no Lorentz boosts.

02:55 UTC. Full3 (1798598580-77122) verified the individual reports
for criterion, su2_grid, step_curve and averaged. It failed because
Nat.add_comm rewrote n+1 in the order instead of b*n+b in the
age, and ring did not unfold the zeroth iterate. Corrected both
and submitted full4 including Heat, Quadratic, Cone and the
combined su2_stride. Input SHA-256
2d7f06bdac863b707c15456cfac2ba0bf5b18c0dbc9730b5685aadcae45c4056.

03:01 UTC. The scratch fields log confirms component forwardCone,
spatialRotations, the Euclidean isometry action on supports and
the field insertion bounds. Its optional name search failed at
type inference for a counter. There is no conclusion from the
search about the presence or absence of a boost theorem.

A sharper version takes two samples at offsets t/2 and t for
arbitrary t > 0. On the cone, t min(E,2) ≤ (1+2t)(1−exp(−tE)).
Bound b exp(−bE)(1−exp(−tE)) by t exp(−1) using
u ≤ exp(u−1) at u=bE. The squared-norm bound after cancelling
t² is then (1+2t)² exp(−2)/b². Take t down to zero in this
inequality of real numbers. The time samples are in a phase and
the final comparison uses only integer observations on the tori.
For the lower check take u=E=1/b and use sin(y)/y → 1. This
would give the best asymptotic constant allowed by the full cone,
independent of what the Wilson model attains. Drafted separately.

03:05 UTC. Full4 (1798599288-81700) accepted individual axiom
reports for ray_upper, first_step, strides_iff, and the cone bounds
including no_exponential for the first constants. It failed at the
last sign in heat_time and at two measurability goals. Prove the
sign explicitly and use continuity to get measurability. Full5
(1798599879-84988) now checks the sharp version from source. Input
SHA-256 083ca470daf2d14855b16fdfab7f7d53c325c068bb123611ab96deeffcf2cf07.

03:08 UTC. The example at 1/b varies with b. To check the fixed-test
quantifier, draft Mixture.lean on x in [0,1] at E=p=x with any
finite measure positive on neighbourhoods. Set w=x(1−exp(−2x))².
Integrate w times the nth power of the multiplier at stride b.
The cone bound passes to that integral. If the exponential
comparison held at any order for unbounded b, monotonicity of
the scaled slopes would give it at order zero. At order one,
separate at the variable x would bound exp(−2x) by r wherever
w(1−cos x)>0, which fails close to zero. This checks a scalar
mixture on the cone alone. It makes no use of the Wilson action.

03:11 UTC. Full5 returned Lean exit zero, with only the three
allowed axioms for sharp_step, wilson_quadratic, cone_limit,
no_exponential and su2_stride. Phase.check rejected the log for
unused tactics in Quadratic and Cone. The local and queued input
hashes matched. Check.log SHA-256
3f907e1c1a2c349a4e9f1314545ba305e2c69616efebc06119311c98798983e3.
Removed the two redundant tactics. Full6 (1798600253-86738)
also includes Mixture. Input SHA-256
58b2be34b64bcd11e33824b96991630a6441ce23356bf2d3414d1c458defcbc4.

03:12 UTC. Separate checks by hand. If the joint generators are
written as multipliers, the squared norm after one step integrates
2(1−cos p) exp(−2bE). It is at most E² exp(−2bE), whose maximum
for E ≥ 0 is exp(−2)/b² by differentiation. The Lean route avoids
the product of unbounded calculi. It identifies the two marginals
then uses time differences.

For the fixed mixture, choose 0 < a < d < min(1,−log(r)/2).
The positive minimum of w(x)·2(1−cos x) on [a,d] times its
positive measure gives a constant c > 0. Then G(b,1) is at least
c exp(−2bd), exceeding 4r^b G(b,0) for all sufficiently large b.
For each fixed b all G(b,n) are positive, and Cauchy–Schwarz
on half-integer powers gives G(b,n+1)² ≤ G(b,n) G(b,n+2).
This gives failure at every n directly, without disintegration.
No inference from this example to actual Wilson spectral support.

03:15 UTC. Full6 removed the warnings. It failed in line_slow
and line_failure. Supplied x as the existential witness before
rewriting, and reduced the function application before applying
line_exp. Submitted full7 (1798600515-87755), input SHA-256
3dc67d922da09973628cc19a9e9fa9dd36f12994d58ed8c3cb680dac046e467d.

03:20 UTC. Full7 passed. Lean 4.33.1 accepted the assembled
source and Phase.check accepted all 683 axiom reports, including
91 from Paired. Only propext, Classical.choice and Quot.sound
allowed. The queued source, local Check.lean and reassembled
737398 bytes have the same SHA-256 above. Full7 Check.log SHA-256
171a1e0512329e9288c66042cd958fbcd560d0acf077d4080dc9431c6d809e62.
Reproduce via [verify.py](../lean/Paired/verify.py) with the lab's
compiled Mathlib and YM4. No rebuild or independent review of
those libraries. The [results](../lean/Paired/README.md) remain
unchecked under the research review procedure.

## Next decision

[su2_stride](../lean/Paired/Application.lean) gives the uniform
upper bound exp(−2)/b² and the equivalence for the stronger
factor 4 exp(−2mb). For some common m > 0 the latter is needed
for each test on an unbounded set of b, at just one order per b,
to get a common scalar gap by this route. [line_failure](../lean/Paired/Mixture.lean)
rules out obtaining this from the cone and curvature alone. The
rate (1+log(2b))/b for the normalized difference tends to zero.
Increasing the order at fixed b changes the probe.

The missing step is an estimate from the Wilson action excluding
arbitrarily low nonvacuum energy in the neutral observables.
For a possible approach apply [OneDirection](../lean/Paired/Criterion.lean)
to the least direction of the four-time Wilson matrix, using
conditional integration over a time slab. The geometry must be
fixed before the growing ages. No estimate of the required
strength has been obtained from that integration. The component
existence question q < 1 is also open. No gate change.

## Requests

None.
