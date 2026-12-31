lead: OpenAI/GPT-6/configured ym-thermal-1230
lease_until: 2026-12-31T04:02Z

## State of attack

**Open.** The [handoff](#handoff) gives the unresolved estimate.
[Proof guide](../lean/Thermal/README.md#counting-excited-states).
Latest complete verification below under [Tracking the side length](#tracking-the-side-length).

2026-12-31 02:46 UTC. Starting from astra/mass-gap-laptop
6a02f9ad002fb6dec6045c5f455d04211c335daa in a separate sparse worktree.
The mirror serves only that branch. Local origin/main 8b11ae2bb95e is
a search snapshot, freshness unknown. No ai/execution or PR inventory
served. Procedures read from the research branch. Solo preflight passed,
without a worker model check. The queue reported Lean 4.33.1.

Full [target](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
open. First seek a physical lower bound for the ordinary thermal decay
rate d on the SU(2) Wilson cutoffs in [Extraction](../lean/Thermal/Extraction.lean).
The scalar gap follows if d divided by the mesh has positive limsup.
No converse from the scalar gap is assumed. No physical axioms, empirical
inputs or fitted parameters used. The Lattice, Qubit, Admissibility and
Record rules and the three registered primitives supply no input here.

## Obligations

- gap: a positive lower bound in physical units along infinitely many calibrated cutoffs -> scalar gap
- gap: joint fields, short distances and the full spectrum for every required group in a common theory per group -> Clay

## Requests

None. Author work, independent review pending.

## First probes

On a cube of side L, write N(E) for the number of excited ratios
at least exp(−E), including multiplicity. [N2](../library/gap-seed-limit.md#6-step-7-the-converse-question)
asks for an upper bound with slope strictly below L/2 in log N
together with a spectral gap. [Sparse](../lean/Thermal/Sparse.lean)
uses an earlier trace. Bounding each ratio separately leaves their
number uncontrolled. In the [stratified example](../library/gap-seed-audit-fable.md#41-the-model)
the ratios 1/q have multiplicity 3(q^L−q). Hard constraints there
differ from the Wilson weight. No conclusion for Wilson follows.

Search of library, parts and cached main research for sublinear entropy,
pressure, multiplicity, polynomial state counts, logarithmic time,
weak trace and equal aspect. [Theorem SH](../library/gap-seed-shape.md#15-explicit-thresholds-tr-for-cubes--proved-each-line-is-checked-by-hand-below)
uses fixed aspect. No claim of priority. The [problem statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6)
is context only.

Try exchanging all three sides from L to 2(L−1) at time L−1.
The proposed gain is a state count test up to slope L with only
a logarithmic loss, allowing cutoffs where the trace at time L/2
can initially be large. The decisive check is whether the loss from
the three exchanges stays polynomial and whether one can discard
all energies above an explicit cutoff for the *actual* Wilson integrals.
In the opposite direction try crossing from a small cube to an
arbitrary side at logarithmic time to control low-energy multiplicities.
Then attack the count itself by exploiting Wilson locality. These are
proposals. An equivalent reformulation alone would not resolve positivity.

02:48 UTC. Count1 failed on the exponent in the tail estimate.
Specifying the base in pow_mul fixed it. Count2 checked Counting and
Aspect against TheoremS with Lean and Mathlib. Eight new axiom reports,
only propext, Classical.choice and Quot.sound. Full integration pending.

For t ≥ 6, K natural, let w bound exp(−k) times the count below
energy (k+1)/t for every k < K. The excited trace at time t is
at most K w + exp(−K/2) S(3), with S(3) the excited trace at time 3. Each ratio
with t-th power below exp(−K) pays half its exponent for the tail.
Exchanging all three spatial sides from t+1 to 2t costs (2t)^3
on the log trace. Next bound the short trace by Jensen on the
Wilson integrals, then combine the estimates.

02:53 UTC. Replay1 exhausted memory in the Lean interpreter, as did
the unmodified ShortSteps prerequisite (Core), the upstream portion
(Base), the Wilson portion with external construction imports (Wilson)
and the base branch bundle (Prior and Prior6, one thread and explicit
memory thresholds). Testing the lattice portion with the construction
imports removed. Wilson2 checked the vacuum bound and the trace at
time 3 but failed in grid_trace. The cast of t+1 differed on the two
sides. Changed the normalization of that cast and requested Wilson3.

Write B = ⌈288β+2⌉. Jensen gives log(top) ≥ −6β L³. Thus
1+S(3) ≤ exp(18β L³). At L=t+1 and K=B t³ the omitted part costs
at most exp(−t³). Next try the explicit threshold
w = exp(−rt)/(2²¹ B t⁶). Passing this once at t ≥ 800 should
force a rate above r whenever 0 ≤ r ≤ t²/2.

02:55 UTC. Wilson3 succeeded on the Wilson action, operator and trace
through Assembly, nine ShortSteps modules and the counting proof,
with Mathlib only. The lab wrapper returned an object but could not
import it from the job directory (Box1). Use source bundles throughout.
An isolated import of the external construction failed at the default
limit (Imports/One) and succeeded with lean -M8192 -j1 (Imports/Two).
Added an optional memory argument to replay.py. The version, source
digest and axiom checks are unchanged.

02:56 UTC. Box2 failed at a line break in a tactic and reported
an unnecessary sequencing warning. Box3 passed after fixing both.
All 20 new axiom reports checked on a lattice bundle which included
the proof of absorb from Tail. Requested Replay2 for the entire
integration with the imported construction.

[OneBox](../lean/Thermal/OneBox.lean) certifies rate r+log(2)/t.
[CountRate](../lean/Thermal/CountRate.lean) proves that for r ≥ 0
and a bounded set of rates, d > r iff a single admissible box passes.
Every sufficiently large box then passes. At d ≤ r every admissible
box contains a violating finite collection. This includes d = r = 0.
The k tests are finite in number. Their spectra and comparison with
real thresholds still need mathematical bounds. This is no numerical
decision procedure for equality.

A second check on the trace estimate uses the layer integral for
a finite set of powers x_i = ρ_i^t in [0,1]. With D = exp(−K), the
sum of min(x_i,D) is bounded by the sum of √D √x_i, thus by √D S(3).
On [D,1], integrate the number of x_i above u. On each interval
[exp(−k−1),exp(−k)] this contributes at most (1−1/e) w. Take the
supremum over finite sets. This hand derivation is independent of
assigning each eigenvalue to a floor bin. No independent audit.

Next consider the smallest s satisfying 1+N(E) ≤ exp(sE) for
all E ≥ 0. Does failure of positivity force s to grow linearly,
with positive rates forcing only logarithmic growth? Try a direct
telescoping estimate of the ordered powers.

02:59 UTC. Replay2 got through the version line, then exhausted
memory. Replay3 passed in Lean 4.33.1. Run
`python3 -B lean/Thermal/replay.py --memory 10240 NEW_DIRECTORY`
from the pack root. This sets a per-process limit and uses one thread.
270 axiom reports checked, 79 inherited warnings and no additional
diagnostics. The parser rejected --memory 0. Replay3 hashes in SHA256

- Check.lean 1610ebe8472bd78f1ddb796247b1848e6ba2a697738bd38af58004b24578750d
- Check.log a6a6ac97c619bd83a7f459bae28d7d19468afc8a8030e730c9e872cb45d0509a

The trust boundary is as in [Replay](../lean/Thermal/README.md#replay).
External compiled imports trusted, no fresh library build. The
fixed-observable construction is due to Ethan Sussman and Levent
Alpoge. The change gives a finite counting criterion at each cutoff.
There is still no lower bound on d in physical units.

03:02 UTC. Pushed b74cebbd24. Rank1 failed on an unfolded infinite
sum and an inferred reciprocal. Rank2 passed. For positive integer s,
[RankBound](../lean/Thermal/RankBound.lean) asks that
(1+|I|) x^s ≤ 1 on each finite set of excited ratios ≥ x, for all
x in [0,1]. At x = exp(−E) this is 1+N(E) ≤ exp(sE).
Summing squares of the powers by removing the smallest from each
finite set gives a sum ≤ |I|/(1+|I|). Singleton sets give x^s ≤ 1/2
for each ratio. Thus S(18s) ≤ 2^−16. On side 2n with n ≥ max(800,36s)
this gives a rate of at least log(2)/(2s), regardless of n/s.
Conversely a positive seed rate r bounds the log trace at time s by
(2n)^3 exp(−rs)/71 for 2n ≥ 2s and sufficiently large s. Hence
s = ⌈3 log(2n)/r⌉ suffices at all sufficiently large n. With a bounded
set of rates there is no intermediate growth regime.

Fixed1 passed on the Wilson lattice bundle with β ≤ 1/2000 and
r = log(5/3)/6. This does not cover the calibrated couplings.
The replay source check found a name collision with Fits. Renamed
the new condition RankFits. Replay4 pending with physical statements.

Next test the genuine one-step kernel. Seek an orthogonal complement
where the integral operator has norm strictly smaller than its full
norm. Factoring out the two half spatial weights leaves an average
over vertex gauges. Each temporal trace has Haar mean zero. Jensen
then gives a pointwise lower comparison m = exp(−β number_of_edges),
with upper comparison 1. The balanced rank-one subtraction would
give an upper ratio (1−m)/(1+m), strictly below one but approaching
one exponentially fast with volume. Check explicitly what this
can and cannot imply for the count.

03:04 UTC. Replay4 passed with the same command in a fresh directory.
288 axiom reports checked, same warning prefix. SHA256

- Check.lean 39d3448926291aebf51001a2ffeef0785e4a3017e6330c326da104224f422a4e
- Check.log b0b06872831bdad567b647bdd4ac0b44e2273cfe85c91bf2993f7aab3f448329

[CountPhysical](../lean/Thermal/CountPhysical.lean) applies on
the Inputs with Rich supplied by su2_limit. Write a for the mesh.
Call s a fit if s is a positive integer and the rank bound holds
on some side 2n with n ≥ max(800,36s). At all sufficiently fine
cutoffs, a s ≥ c > 0 for every fit, by the existing upper bound
on d and the new lower bound. Conversely a fit with m a s ≤
log(2)/2 for infinitely many cutoffs proves the scalar gap at
m > 0 and uniqueness of that vacuum. Count_gap also proves the
criterion with the finite grid at each smaller rate. The missing
direction is an upper bound on a s for fits, or a direct proof
of the grid estimates. All these implications refer to the
same given extraction. No interchange of its limits.

03:07 UTC. Pushed eec5b40259. The first test of the operator proof
had a bundle script syntax error. Top2 failed on a reserved binder,
Row1 on MemLp.congr, Gauge1 on local continuity registrations. Fixed
these and the unused section variables. Top3, Row2 and Gap1 passed.
Gap1 includes all 15 new results on actual Wilson boxes. Replay5
requested. If V is spatial volume, m = exp(−3βV) and c = 2m/(1+m).
On every valid spatial rectangle and β > 0 each excited ratio is
at most 1−c < 1. Orthogonality is to the explicit half spatial
weight. The two-dimensional combination with a top eigenvector makes
this sufficient for every other slot. It also rules out a second
top eigenvector. On a cube of side L a slope s ≥ 3 with
c(s−3) ≥ 18βL³+log 2 suffices by the short trace. This estimate
costs exponential time in V.

Try narrowing the range of the temporal gauge integral on the
six-cube. The three directions and two parities give six matchings.
The sign moment method should bound the ratio of upper to lower
comparisons by exp(1944 β²). If this is ≤ 7/5, the relative error
after rank-one subtraction is ≤ 1/6. Try bounding the square sum of
the excited ratios using the same relative error and thus the trace
at 3. Test β ≤ 1/80, which would extend the interval checked here.

03:10 UTC. Replay5 passed. 303 axiom reports, same warning prefix.
SHA256

- Check.lean 5bf64bd6b7c8721c2fc6350ba6f42d99de8708200cd009dcd84d5920292c7967
- Check.log 21ac95e976b595665899df1ddef85e86a2f0a4c7772c6e195aa90358b312c4db

[WilsonGap](../lean/Thermal/WilsonGap.lean) uses the actual gauge
average for every positive β. For V sites there are 3V edges.
The guarantee on c goes to zero at fixed β as V grows. On side
2n even the loose requirement 18β(2n)³ < s ≤ n/36 would force
β n² < 1/5184. Thus this particular sufficient estimate for s
cannot certify RankFits at calibrated cutoffs. The loss comes from
taking the worst endpoints across an entire spatial slice.

03:13 UTC. Pushed f8f5e2e6f8. Adapted ShortSteps.Signs and Moment
to the three spatial directions and the parity of the source
coordinate. Match1 omitted the Signs prerequisite. The square
estimate needed explicit scalar and product-integral arguments
(Square1, Square2). Strong1 exposed a simplifier that had already
closed its goals and a dependent rewrite of the top norm. Strong2
checked all operator and gauge estimates, then failed because the
base of a power needed a weak inequality. Fixed. Replay6 pending.

Separate arithmetic check with rational operations. For x = 1944/80²
sum exp(x) through order 8, and bound the rest by x⁹/9! divided by
1−x/10. Rounding this upper bound up to millionths gives 1.354931,
below 7/5. The residual ratio at the exact rational upper bound is
less than 0.150718. Its cube divided by one minus its square is
less than 0.003504. The Lean proof uses a split exponent and
coarser constants. Independent check on the constants only.

Now try to exclude just this pointwise argument at weak coupling.
On an even torus compare the identity slice with a slice whose
vertical central signs alternate in a horizontal coordinate. The
mixed kernel pays positive cost on every horizontal-vertical square.
Try comparing that cost with the Haar weight of a neighborhood of
identity gauges on both diagonal kernels, uniformly in the side.

03:15 UTC. Replay6 passed in Lean 4.33.1 with 324 axiom reports
and the inherited warning prefix. SHA256

- Check.lean 97a5e8f560717b8dd78cc52cb890c395225745b6abf5ec78c39eb203c5795cc0
- Check.log bb4d33faed7eed1fac91ab0b6e15f8789c01fc4690b79a9d99d6e5e1992d4d55

**Fixed lattice result.** [Strong](../lean/Thermal/Strong.lean)
proves a gap ≥ log(5/3)/3 on every periodic spatial cube of side
at least six, for 0 < β ≤ 1/80. The previous
[fixed_gap](../lean/ShortSteps/Fixed.lean) had 1/2000 as its upper
endpoint. This comparison is specific to those Lean results.
No claim of priority in the literature.

Each sign translation changes one edge trace in a matching.
Convexity combines the six matching estimates. After removing
the spatial factors, on side six the ratio between upper and
lower bounds is at most exp(1944β²) ≤ 7/5. Subtracting 7/6
of the lower rank-one kernel gives pointwise error ≤ K/6
for the original kernel K. Write T for the operator, H² for the
integral of K². Expanding the squared error and using the Rayleigh
bound gives 35 H² ≤ 36 ‖T‖². The top accounts for ‖T‖²,
so the square sum of the other ratios is ≤ 1/35. Each ratio
is ≤ 1/6 by the hyperplane argument, giving S(3) ≤ 1/210.
ShortSteps.Double.lattice propagates this. The logarithmic counting
result now also holds up to 1/80. All rates here are in lattice units.

03:20 UTC. Pushed 7c8b68adb0. Minus1 and Minus2 exposed inference and
timeout issues in the SU(2) compactness argument, and simplification
of matrix products in the wrong order. Minus3 checked propagation of
a square cost δ to total cost δV/2. Minus4 passed after separating
the general compactness proof. The mixed gauge integral is at most
exp(−βδV/2). A neighborhood of identity gauges has product mass p^V
for fixed p>0 and costs at most δV/4 on both diagonals. Hence for
large β the diagonal exceeds the mixed integral by a factor at least
exp(βδV/8). The spatial weights cancel in a product of four entries.
This controls every pointwise factorization by arbitrary p(u) q(v).

Try a sharper proof. The sum of the squares (2a−b−c)² and
(2d+b−c)² on each real and imaginary component of four unitary
matrices should give δ=1. This also avoids a non-explicit minimum.

03:24 UTC. Minus5 passed the explicit square cost with no diagnostics.
The matrix identity uses the vanishing mixed terms at a signed square.
A separate hand check is to view SU(2) as unit quaternions. Then
halfTrace(x y⁻¹) is the Euclidean inner product and the signed sum of
the four inner products is at most ‖b+c‖ + ‖c−b‖ ≤ 2√2. The four
losses sum to at least 4−2√2 > 1. This checks the constant by a
different inequality, outside Lean. Replay7 is testing the integrated
proof including a mesh estimate. The prediction on cubes of side
2n is r ≤ 2 a^k whenever 3k ≤ n³. Here r is the lower multiplier in
r K(u,v) ≤ p(u) q(v) ≤ 2 K(u,v) and a is the lattice spacing.


## No-Go Discipline Gate

**N1.** ATTEMPTED. For every sufficiently large real β and every
spatial box with even first side ≥ 2, seek real functions p and q
on slices and a nonnegative r with r K ≤ p q ≤ 2 K everywhere for
the ordinary SU(2) one-step Wilson kernel. The functions can depend on
β and on the box. [compare_four and rank_one_limit](../lean/Thermal/FactorLimit.lean)
bound r by 2 exp(−βV/8), V the vertex count. This single family
includes normalization, distinct left and right factors, and the
relative-error estimate |K−p q| ≤ θ K for 0 ≤ θ < 1 with r = 1−θ.

**N2.** One inequality quantified over that family. No conjunction of
independent failure conditions. The spacing estimate is downstream.

**N3.** Source and premise scan. No assumption on the functions beyond
the inequalities. The fixed neighborhood has positive mass by the
open-set property of Haar measure in [Near](../lean/Thermal/Near.lean).
The mention of registered primitives and the absence of a presumed
converse above are scope notes. The mesh consequence separately uses
the stated blocking and calibration hypotheses.

**N4.** No previous negative witness is used. In particular
[the older B2 estimate](../library/gap-crux-skeleton-max.md#42-lemma-b2-a-gap-bound-that-does-not-see-the-magnetic-term-proved-from-hopfs-theorem)
at lines 202–205 bounds a cross-ratio *above* for a finite-volume
spectral estimate. This argument bounds one *below*. The parity model
in ShortSteps is a different kernel.

**N5.** The estimates concern the entire pointwise kernel. The proof
uses individual matrix entries, translated squares and the full
vertex sum. No obstruction asserted for any single excitation, any
local observable, or a product approximating a longer time interval.

**N6.** The ratios are invariant under spatial reweighting of the two
arguments by positive functions. A convention for those weights cannot
affect the estimate. The proof makes no new physical postulate. It
does not require classifying all other approaches or potential axioms.

**N7.** The alternating slice can have tiny spatial weight. A critic
could discard it and estimate an integrated square residual for a
multiple-step transfer kernel against an optimized product, using
the top eigenfunction. [Square](../lean/Thermal/Square.lean) illustrates
the relevant squared-norm estimate. The objective is to make the
normalized excited trace small at a time proportional to inverse mesh.
No pointwise hypotheses on all slices would be available then.
That objection defeats any inference to failure of the gap, while
the four entries remain compulsory for the stated pointwise family.

**N8.** Searched the research tip 7c8b68adb0. Among 314 no-go ledgers
no hit for pointwise product or rank-one comparison, minorization or
one-step kernel in the targeted search. Among the 39 docs matching
the discipline's generic negative terms the five rank-one matches
concern finite-dimensional measurements or projectors. The pack
does discuss cancellation of spatial weights, including B2 above and
[the multi-step proposal](../library/gap-agy-solve2-argon.md)
at lines 126–155. The latter changes the integration and the time
step. No previous impossibility or priority claim is inferred from
this search. Review state remains author only.


03:26 UTC. Replay7 passed with 350 axiom reports and the unchanged
79 warnings. Lean 4.33.1. SHA256

- Check.lean a21b10ee3079c6262558a1b0d59a8e2cc2d911765948d542833df4b3d4d05a1b
- Check.log e219abc49af73a46b98ddba405418ac30fdf1e3206d19d28f337a6263d32197b

[calibrated_factor](../lean/Thermal/Pointwise.lean) verified r ≤ 2 a^k
for all positive n, cube side 2n, 3k ≤ n³ at late cutoffs. This uses
β ≥ log(1/a)/3 and the vertex count 8n³. In particular r ≤ 2 a⁹
on all even sides ≥ 6. Cached scope report from the Replay7 axiom
log and the author assessment of the quantifiers, N5

```
per_element: entry_square bounds one real matrix component in the frustrated square
per_site: square_toll checks one translated square at every vertex of the box
per_mode: checked and not executed — no spectral mode estimate in this comparison theorem
per_block: total_toll sums the signed square costs on a periodic spatial box
lattice_wide: rank_one_limit bounds the pointwise product for the entire one-step kernel
```

The scoped result is an upper estimate. No PR, forensic validator or
independent audit run. No campaign-wide impossibility asserted.

Next test an averaged quantity. Look at a pair of periodic cylinders
before and after exchanging their ends. Centre shifts of a whole pair
of slices preserve its direct weight. If at least one shift forces
a positive action on the crossed pair, can this bound the ordinary
partition ratio below at fixed size as β grows? Need the true
ordinary transfer integral and a uniform cost over endpoint choices.

## Averaged test at fixed size

03:32 UTC. Pushed c114ff414b. For fixed endpoints u and v consider
the eight centre shifts of u on spatial cuts. If v could be carried
to all of them by gauges, their values at the origin would give
eight linearly independent matrices in dimension four. Trace of the
relative gauge is constant between cuts but changes sign exactly once
around a direction with a differing bit, hence vanishes at the origin.
The trace pairing thus separates the eight matrices. No flatness
assumed. Cent1 and Cent2 needed the correct sum permutation theorem,
group association and simplification. Cent3 has checked this dimension
argument. The compactness estimate still needs continuity registration.

Plan for the true thermal sum at time 2t. Let A = Kₜ(u,v) Kₜ(x,y)
and B = Kₜ(u,y) Kₜ(x,v), using the kernel of T^t. Shifting both u and v
leaves A unchanged. At least one shift should make B exponentially small
as β grows for each fixed t and box. Then integrate the square of A−B.
The expected integral is twice Z(2t)²−2 Z(4t), with coefficient two
on both terms. This would lower bound the pressure itself on fixed
boxes. Simultaneous growth of t, spatial side and β remains separate.

03:38 UTC. Cent4 checked the compactness estimate and the weighted
triangle inequality for matrix losses. Cent5 verified that for any
endpoints there is a gauge g such that the actual t-step kernel is
at most exp(−β A(u,g v)/t) where A is the temporal action. Cent6 and
Cent7 exposed rewrite mismatches in the determinant integral and
a local definition. Cent8 checked the determinant identity, with
errors in the product Haar translation and the Hilbert space trace.
Cent9 checked the translation via product measurable equivalences.
The spectral identification still needed a real part map and the
correct orientation of the sum over an injective image.

For the shift with 0 ≤ B ≤ ε, one has 5A² ≤ 6(A−B)² + 30ε².
Sum the nonnegative squares over all eight choices and integrate.
The target estimate is 96 Z(4t) ≤ 91 Z(2t)² + 30 exp(−2βδ/t)
for a box-dependent δ > 0. At fixed size a Haar neighborhood of the
trivial configuration has action below δ/(2t), so the error can
be absorbed. [Onset](../lean/ShortSteps/Onset.lean) already supplies
crossings along calibrated sequences. Seeking an estimate for every
sufficiently large β without using the continuum construction.

Further question. Does the largest excited ratio on a fixed box
tend to one? A constant lower bound on the thermal trace for each
fixed t is insufficient since multiplicities could grow. Try a
polynomial Haar lower bound using a finite grid of matrix entries.
This would allow t to grow and control the third trace at the same β.

03:42 UTC. Cent10 passed the spectral identification. Replaced
the attempted omega reductions on projections of a cube by the
explicit common side bound. Replay8 passed, 393 axiom reports.
SHA256

- Check.lean c09f6fb0782cd552d3dd92afa577463896d8822021d0767a4cf90f6eb81cae67
- Check.log 0db14efea2fb13d45dd81d88c4b3d9b6901cd2d2dd3236706616908f7d498197

[Cold](../lean/Thermal/Cold.lean) proves the 96, 91, 30 estimate.
At every fixed positive t and fixed valid R, eventually
Z(2t)² > (21/20) Z(4t). [Crossings](../lean/Thermal/Crossings.lean)
gives S(n) > 1/42 for every fixed n ≥ 3 on each such box at large β.
Consequently each fixed n ≥ 3 eventually has
Pₙ > log(1 + 1/22) for the ordinary Wilson measure. All first
crossings and ordered derivative windows exist unconditionally.
No bound on their growth with n follows here.

Hand check of the determinant normalization by spectral expansion.
With λᵢ the full eigenvalues, the squared Hilbert–Schmidt norm of
the antisymmetrized tensor product of T^t with itself, using I−swap,
is 4 times the sum over i < j of (λᵢ λⱼ)^(2t), which equals
2(Z(2t)² − Z(4t)). The direct term has squared norm Z(2t)².
This also checks the factor 96 = 6 × 8 × 2. Same author, no review.

## One excitation at fixed spatial size

03:44 UTC. Pushed e05caebd74. Grid1 failed on the integrability
transport and an inferred indicator. Grid2 checked the Haar mass
and partition argument. Partition the eight real components of the
SU(2) matrix using bins of width 1/β. Two entries of the same cell
give β times link loss at most 2. Left translates of this loss ball
cover the group. There are at most (2 ceil β + 1)^8 translates, so
each has Haar mass ≥ exp(−40 log β) for log β ≥ 1. On their common
product around the identity each face has β times cost ≤ 32.
With four links and six plaquettes per spacetime site this gives
log Z(t) ≥ −352 V t log β, V the spatial volume. Taking the
long-time limit bounds 1 + S(3) by exp(1056 V log β).

For each r>0 try t≥3 with
(1056 V+64) log β ≤ r t and (1056 V+64) t² log β ≤ δ β.
The time window was checked in Grid2. The first inequality makes
S(2t) small if all ratios are at most exp(−r). The second should
keep S(2t) above 1/42. Testing the combined argument.

03:46 UTC. Grid3 checked the positive lower bound, but failed to
rewrite the logarithm in error_budget since Z was folded. Provided
its type explicitly. Replay9 in progress.

**Relation to earlier work.** git grep for fixed boxes, volume,
side, weak coupling, gap collapse, centre shifts and their variants
in library, parts and lean at 6a02f9ad00 and in the cached
origin/main 8b11ae2bb95e research/mass-gap and lean. An initial broad
regex search was killed, replaced by single-threaded git grep and
a Python filter. In particular

- [SMALL-BOX](../library/gap-avgcurv-max.md) at lines
  224–227 uses decay of the fixed-box gap as a premise.
- [The fixed cube analysis](../library/gap-solve25-astra62.md#the-thermal-traces-of-the-complete-fixed-cube)
  at lines 174–190 gives a much more detailed hand argument for
  a cluster of eight near-vacuum levels. This work uses the dimension
  of the matrix space and the integrated determinant to address
  just the first excited level, including rectangular boxes. It
  neither imports nor verifies the proposed eight-level asymptotics.
- [The hand comparison](../library/gap-strong-edge-astra62.md)
  at lines 13–27 reaches larger β with different bounds. The factor
  of 25 compares only the endpoint of strong_gap with fixed_gap in
  Lean. No best known range or priority claim.

The source search is a comparison of scopes. The proofs for the
ordinary lattice box depend on the explicit Wilson definitions and
Mathlib. No previous physics estimate is treated as an axiom.

03:48 UTC. Replay9 passed on the assembled local source with
Lean 4.33.1, 411 distinct theorem reports, only propext,
Classical.choice and Quot.sound. All 79 warnings inherited as
checked by the replay guard. No external library rebuild or
independent scientific audit. SHA256

- Check.lean a6453180bed3a9e3d586fa29df058de845753628442f75c8fa02f6cbec482337
- Check.log c0d18d2c3e9f98cfda9e1e9a531037c6d8619e25a925ffb8705e826826e780f0

A separate source comparison found all 43 added proof module bodies
in the checked file, each exactly once. They contain 161 theorem
declarations. Corrected the comparison script's tree selection
after the first inventory counted existing modules too.
Checked the local Markdown targets and the numerical margins of
the matching, shift and Haar estimates with rational arithmetic.

[BoxLimit](../lean/Thermal/BoxLimit.lean) proves the following.
On each valid fixed periodic spatial rectangle R, every positive
finite β has a strictly positive ordinary Wilson lattice gap.
For every ε > 0, at all sufficiently large β the gap on R is
less than ε. The key step is
[slow_ratio](../lean/Thermal/Slow.lean), which shows the presence of
an actual positive excited ratio above exp(−ε) by increasing the
time while keeping the volume fixed. No neutral-sector conclusion.

## Tracking the side length

03:51 UTC. Continuing from b8dc78e7c8. A way to quantify the
box-dependent constant is to use the three winding loops at each
vertex. Their holonomies reduce to a one-vertex problem with three
link variables. Its compactness constant is independent of side.
The cost of each comparison is bounded by the length times the sum
of link costs around the loop. Summing over starting vertices should
then cost a second factor of the side. Target on cubes of side L is
δ ≥ c V/L² with c universal and positive. Test whether the resulting
bound gives a quantitative upper bound on the first crossings and
individual gap bounds on growing cubes. The direction needed for a
physical lower bound on the gap is still open.

03:55 UTC. Wind1 exposed natural-number coercion and rewriting
errors. Wind2 verified the quadratic directional cost by translating
the vertex sum. Wind3 still failed on the cast in the return to
the starting vertex and on dependent rewriting at side one. Using
values modulo the side for the former. The three matrices in the
one-vertex argument use only gauge multiplication and trace.
No positive-volume or spectral result is being used at side one.

03:56 UTC. Wind4 checked cube_floor with a single unused simp
argument, removed. At each vertex, the eight comparisons of three
holonomies have total cost ≥ d > 0. Every term uses the same
basepoint for the three directions. The sum over vertices is
≥ d L³ and ≤ L² times the sum of eight temporal actions. At least
one action is ≥ d L/8. Testing this substitution into the pressure
and spectral arguments with the cost δ exposed as a parameter.

03:58 UTC. Wind5 passed growing_trace, but failed at the ceiling
bound in growing_gap. Wind6 passed growing_gap and failed when
log_mul rewrote the outer product a second time in crossing_scale.
Specified the two inner factors. Replay10 in progress.

04:00 UTC. A separate implementation using Q8 in SU(2) checked
103680 directed loop comparisons on sides 1, 2, 3, 4, 5, 7, 8.
Python Random(43032), lexicographic edge order, 4 trials per
side. The first uses equal slices and identity gauges, the other
three use random slices and gauges. All eight shifts each time.
Checked multiplication associativity, the sign and conjugation of
loops, the summed L² bound and positivity at each basepoint. Local
loops.py and loops.log alongside the replay directories. This
checks these finite examples only. A git grep for winding loops,
first crossings and volume powers at b8dc78e7c8 returned varied
contexts. One regex failed, reran without lazy quantifiers. No
assertion of novelty or sharpness.

04:02 UTC. Replay10 passed with Lean 4.33.1 and 432 distinct
axiom reports. Same 79 inherited warnings, no new warnings.
Dependencies only propext, Classical.choice and Quot.sound.
Same trust boundary as Replay9. SHA256

- Check.lean 98a62a658f04f1950ee45fa1101bf7e194cc0c38afff7158022d7c77218fa955
- Check.log 6e85866fb1d843e2e0e68ebc1621a682b98a7f970a868e8c705012766536a4ae

[Growing](../lean/Thermal/Growing.lean) proves the two bounds
below with universal constants A ≥ 1 and K > 0 for L ≥ 3, β > 0,
log β ≥ 1.

- A L² t² log β ≤ β and t ≥ 3 imply S(2t) > 1/42.
- K L⁸ (log β)³ ≤ β r² and 0 < r ≤ 1 imply
  0 < gap(β,L) < r in lattice units.

[FirstBound](../lean/Thermal/FirstBound.lean) proves τₖ ≤ C nₖ⁴ log nₖ
at every ladder size. Here C = (32 A)² works. The earlier existence
theorem ensures that this statement about first times applies.
Compactness in [Holonomy](../lean/Thermal/Holonomy.lean) still
leaves the numerical constants unevaluated.

## Handoff

**Hardest unresolved estimate here.** On one calibrated extraction
show dⱼ/aⱼ ≥ m > 0 infinitely often, or use the slightly weaker
quantifiers in best_gap. The rate concerns the ordinary Wilson
spectrum. The field conclusions would apply only to the scalar
extraction. The common-field and all-group obligations in the
[contract](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
also remain open.

**Assessment of the available steps.**

- The finite-count test still needs bounds on the low-energy levels.
  The new polynomial short trace pays an exponential in V log β.
  At side 2n, even its log grows cubically in n. The allowed slope
  in RankFits is at most n/36. Improving the tail alone leaves the
  first levels uncontrolled.
- The six-cube estimate uses small β. The single-product estimate
  at large β loses powers of the spacing even on side six.
- Shifting the two ends yields a lower bound on the integrated
  squared determinant. The physical trace test needs an upper
  bound. On cubes the shift proof now has a universal constant,
  but the error estimate requires β at least A L² t² log β.
  This misses the inverse-mesh scale.
- The upper bound on crossing locations gives no lower bound
  on the increments.
  [Location](../lean/ShortSteps/Location.lean) identifies the missing
  delay. Taking further algebraic consequences of the thresholds or
  changing the small fixed coupling endpoint leaves this unresolved.

**Next decision.** The most direct new input would be control of the
crossed term at growing size. For t comparable to inverse mesh on side
4t, bound the integral of the squared determinant divided by Z(2t)²
from above. The physical problem is to show that the two ways of
pairing the ends are close for the weighted cylinders, with all
electric sectors present. The identity alone supplies no such
concentration. Before reusing fixed-box arguments test the dependence
of every constant on the side. In particular the fixed-cube hand
estimate (14) cited above has side-dependent constants.
