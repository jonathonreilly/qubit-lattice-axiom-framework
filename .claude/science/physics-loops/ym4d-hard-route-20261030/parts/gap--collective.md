lead: OpenAI/GPT-6/configured collective-20261229
lease_until: 2026-12-29T16:14Z

## State of attack

2026-12-29 16:14 UTC. OPEN. Source through `37ab25b8a1`.
[Verification](../lean/Collective/VERIFICATION.md) records 112
theorem reports from Lean 4.33.1. Hand results awaiting review
are in [Collective](../lean/Collective/README.md). These include
conditional interior forgetting with sparse observed walls,
periodic width-one moments and a signed Gaussian comparison.
The high-noise estimate extends to α < 1/3 for both experiments.
At physical time T=n/2 the new bound on J_T/N still leaves
the factor N=n³ in J_T.

The most direct open test is in
[Threshold.md](../lean/Collective/Threshold.md).
At fixed physical lag take the refinement limit of the first
correlation differences, then bound their ratios at arbitrarily
large lags on a generating family by a common q < 1. The
next decision is whether the joint wall histories can give
this signed estimate. A shorter range of history in the box
weights does not bound correlations on the remaining walls.
The Lean theorem is conditional on the signed estimate and
the convergence and spectral inputs there. No status change.

### Starting point

2026-12-29 14:33 UTC. Campaign base `6759125f680a`, Lean 4.33.1
(`819816b2e0a3`). The local origin serves only `astra/mass-gap-laptop`.
Use its worktree and the procedure at its base. No hosted PR inventory,
live main or execution branch here. The part file is the checkpoint.

Target is clause (G) of [the contract](../library/cmtev-contract-r8.md)
in the same phase as (E), (F) and (S), for every group there.
First test the SU(2) Wilson vacuum transfer P on a periodic n-cube.
At fixed physical side and bounded physical energy the one-step
loss d(f) is O(1/n) on unit vectors. Seek a lower bound of order
one in physical units for centered states, uniform also as the
physical side grows. No new physical premise or chosen mass.

1. Test control of collective means after spatial erasure in
   [the previous comparison](../lean/Separation/Wilson.md), (5)–(7).
   Can two conditionally independent neighbours control the loss
   without side information? Try rare coherent fibres first.
2. Test spatial variation of a low-energy vector via integration
   by parts in the exact Wilson transfer. Look for a sum over
   links with no factor of spatial volume.
3. Compare with the twisted cube and pressure routes if only a
   restatement of the same gap remains. A fixed grid bound alone
   changes no endpoint.

## Obligations

- unchecked: The hand arguments behind (B1), (P1), (S1), (C1)
  and (T1) and the use of the heat channel. Lean scope is in
  the verification record.
- gap: Establish tests 1 and 2 of Threshold.md for actual
  Wilson predictions, or control the full middle interval in
  (G7). For the other trace approach (P3) and flux remain open.
- gap: Construct the common physical theory with (E), (F), (S)
  and (G), including detection and (L1), for every group.

## Requests

Independent checks requested on (B1)'s two boundary layers,
the one-insertion estimate (S3), the signed cubic absorption
(C8) and the treatment of holonomy in (T1). No independent
provider review has occurred. No external request sent.

## Work log

14:35 UTC. Searched the current library, Lean, FINISH and SA index
for erasure, masks, score, gradient, variance and vacuum transfer
in both orders. Also checked cached main tree names and the lane
indexes. No complete PR search possible. The outline hits on
covariant gradients concern a different transfer (chunk 10, 11469).
[Row 1298](../library/gap-solve34-astra62.md), (1)–(6), already
controls averages of gradients for triangular fields. Its (27)–(28)
handles fixed-size erasure for bounded readings and isolates
concentration of the squared state as the problem at exponent two.
Its (29) uses field-dependent flags. The previous (5) uses one bit.

First attempted estimate. The conditional product likelihood after
a random refill has controlled second moment. It directly bounds
the loss for bounded readings. Clipping its large values controls
the squared state on the rejected set, but a large conditional
mean learned on rare passing slices can be assigned to many failing
slices at the same observation. The two-error example in
[the Wilson note](../lean/Separation/Wilson.md) illustrates this.
Test whether the *square* of the one-neighbour partition function
in the true slice law can control these rare fibres. In parallel
consider a direct gradient estimate with no prefix averaging.

14:42 UTC. I could not justify removing the bit by comparing
likelihoods on the completed slice. A uniform bound on the changed
law under a resampling conditional on both neighbours does not
give a bound for the resampling conditional only on the retained slice.
Nor have I replaced the inverse covariance in row 1298 (34) by a
scalar of order beta. The midpoint gradient in row 1290 (3) is
on the arithmetic midpoint. I have no such bound on the slice.

New test of the collective means. Remove a connected ribbon of
parallel spatial links for the length of a time interval. Seek
diameter at most 1 on a block of logarithmic length even for width
a small power of n. Demand this only on a specified event of exterior
alignment. Row 1155 (8) has one column. [Row 1211 on
ribbons](../library/gap-solve22-astra62.md), (1)–(6), gives a
rough exterior with long memory, plus a bound for marked faces
between arbitrary states. Its (7)–(10) concern fixed spatial boxes
or a diagonal limit. On the good exterior, try to force every
bulk spin near its pin by replacing a ball of fixed radius. Then
propagate endpoint influence in the actual conditional law.
A failure on all flat exteriors at logarithmic times would require
a different approach. Use the two-end marked estimate for the
exceptional set. This tests a conditional part of the transfer.
The remaining exterior must still be controlled.

14:43 UTC. Row 1211 is the ribbon reference. I will test a
rectangular array of direction-one links in the (2,3) plane.
At first leave a fixed mesh of lines observed, then make it sparse.
In a window with aligned exterior, use a local replacement of
increasing balls. The gain includes every pin and every link
difference inside. If it stays below the boundary cost, energy must
grow geometrically in radius. A fixed ball then suffices to force a
bulk spin into a cap, uniformly over time endpoints. On inner time
cuts restrict the endpoints to these caps. Use the one-site
spherical transport estimate of row 1155 to bound the response
through the middle, then integrate over the outer cuts. The
two-end mark estimate should pay the cost of rare bad windows.
Key checks are the width dependence, independently integrated
endpoints, and not using a conditional correlation estimate as an
unconditional one.

14:44 UTC. Choose strips of transverse thickness B−1 and length m.
Keep all transverse links and the parallel links just outside.
Rough fields at the two time ends are arbitrary. Inside the strip
use paths in its short direction to a pinned side. For a cube W
of radius r about a site let S(r) sum squared distances to chosen
unit vectors. With alignment error η the path estimate gives
S(r) ≤ 2 B² (D(r+B) + |W|η²), where D counts squared edge defects
with at least one endpoint inside. The same site can be charged by
at most B paths. Replacing the spins at radius r+B by their
reference vectors costs at most 12 times the next shell mass,
plus small errors. Without an improvement this forces geometric
growth in steps of B+1. At the response step try the weight
B²+i(B−i) for the i-th layer, so the sum at six neighbours loses
at least two. Test all signs, thin strips, faces at the time ends,
and integration over two different inner cuts.

14:48 UTC. Lean 4.33.1 checked the five comparisons in
`lean/Collective/Response.lean` (job 1798555628-64980). The
initial ball proof checked the growth contradiction but misapplied
the implicit arguments of the finite sum inequality. Also changed
the requested energy gain from t/(4B²) to t/(8B²). The first choice
left no positive allowance for imperfect pins. Checking the repair
together with restoration of the two interior cuts.

14:50 UTC. Job 1798555723-65354 accepted the corrected four ball
lemmas. The growth and response implications are kernel-checked.
The local Haar integrals and stitching of windows are separate.
A rewrite moved the wrong integral in `pairAverage`. Replaced it
with forward rewrites after applying integral monotonicity. Testing
a second step that symmetrizes two paths at their meeting site.
If two successive positive kernels have four-point ratios at most
1+a and 1+b, the proposed ratio bound is 1+ab/2. This enables a
fixed number of good windows to amplify polynomial accuracy.

14:52 UTC. `7ebfc9bf81` pushed. The corrected `pairAverage`,
`localTail`, and three four-point comparisons passed in
1798555817-65738. The double integral for two consecutive windows
failed to rewrite a pointwise sum of functions. Testing its
expansion together with a direct norm estimate. On the good event
multiply the two conditional means on the exterior. On its
complement use zero. The error bilinear form costs the four-point
error plus the marked **operator** bound on the exceptional set.
For equal readings this also bounds the loss of the good-event
predictors plus half the squared change of their means. This avoids
an estimate on the largest value of the reading.

14:54 UTC. The changed double integral and all four state comparisons
passed in 1798555937-66326, eight reports, standard axioms only.
The covariance estimate on a good exterior uses the product of
the two actual conditional marginals. On a bad exterior we drop
the estimate altogether and charge the true two-end matrix element.
Now testing the passage from individual windows to all panels.
No independence of exterior events is needed.

14:55 UTC. The length need not be fixed. For sufficiently large B
with B^40 ≤ β set F = β/B^34. Aim at lengths up to exp(F/1000)
and windows of order B²F. Use J = B³ in the ball argument,
radius order B⁴, volume order B^12, tolerance 1/(16B) inside,
B^(-9) on the inner cuts and B^(-17) in the exterior. The small
cap price has logarithm O(B^12 log B), below the smaller gain of
order β/B^20. Each failed exterior alignment has a specified face
with squared chord above B^(-34), costing order F in the exponent.
This would allow both transverse lengths to diverge on the
logarithmic bare-coupling schedule.

14:55 UTC. Job 1798556052-66809 passed the four aggregation
bounds. I removed an unused nonnegativity assumption from
`restoredPrice`. Next check the full combined proof, including
the dependence of the final error on elapsed lattice time.

14:57 UTC. Job 1798556174-67290 accepted all seven window
comparisons, including the time rate and the revised statement.
The first two sections of `lean/Collective/README.md` give the
scope and replacement argument. I get a candidate rate
exp(−T/(800 B²)) for the conditional part, with three times the
panel count in front. This is in lattice units, with the entire
complementary history still observed.

15:00 UTC. The hand calculation through the good-exterior
predictors is written. In the first Lean assembly, 1798556341-67878,
a positivity tactic exceeded its recursion limit. I replaced that step
by an explicit product of nonnegative numbers. The test generator
also initially rejected local imports. The new bundle checks
the order of local imports before combining the seven sources.

15:02 UTC. 1798556417-68191 passed the two assembled statements
`conditionalDensity` and `slab`. They assume the panel comparisons
and the estimate on exceptional exteriors. Running the full local
suite generated by `verify.py` in a clean source bundle.

15:05 UTC. Lean accepted all seven sources, 31 reports, in
1798556509-69693. Source and log digests match the runner. Pushed
the five new modules and verifier as `f1a1c83f27`. The pointwise
log-ratio bound in §3 of the hand note needs B^5 in H when m
counts the long side. Corrected the prefactor before publication.
The exponential asymptotic still holds.

The period comparison can use one cut instead of convergence to
a periodic density. Repeat the last h kernels A before the period.
In the open integral interchange the two exits of A. This extracts
its open mass times exactly the closed trace, at the cost of its
four-point ratio. Each open normalizer then needs only h steps
of history. Test this also for *whole spatial boxes*. Fix the
axial gauge to a side wall. The transverse and time links are
then controlled by paths along that axis, and the final axial
links by transverse paths on the far face. A power of the box
size in this coercivity estimate could allow a uniformly convex
middle action, with no restriction to a single orientation.

15:07 UTC. Test a box of sides b to 2b with b^80 ≤ β < (b+1)^80.
Each free transverse or temporal link compares with the near
wall along at most 2b axial faces. The far axial link is an
entire line holonomy. Compare it to a side line across at most
4b² faces. Each face occurs O(b) times. The squared error sum
therefore costs O(b³) times the curvature energy. Use this
also on infinitesimal variations for the Hessian at the origin.
For the middle time interval, restrict the gauge-fixed variables
to a coordinate cube. Differentiate the two-end log kernel by
solving the Neumann equation there. Conjugating its gradient
form by a weight increasing by 1+b^(-2) per layer costs O(b^(-4))
by symmetry. This is below the coercivity bound. Testing the
weighted comparison in Lean.

15:09 UTC. The first Wall.lean run 1798556843-71260 had a
tokenization error where the absolute value touched a product.
In 1798556905-71750 the scalar bound passed but associativity
blocked the sum. Revised the parentheses. The two uses of one
exchange, including the log estimate for a period, passed in
1798556930-71868. The first hand derivation of decay in a
coordinate cube uses a weighted Neumann identity. A second
derivation is shorter. Match each successive conditional quantile
in triangular order. The map and its inverse fix the two faces
in their own coordinate. Two integrations by parts give a
nonpositive cost from 2 minus a derivative minus its reciprocal.
Use the weighted Hessian on the segment between matched points.

15:10 UTC. Job 1798556946-72001 accepted the weighted form.
Testing the transport step, including integration by parts
along one coordinate and the resulting displacement estimate.
For the temporal approximation I can keep strict positivity
even on bad windows. Replace the local normalizer by a lower
bound on the one-step kernel when its h-step past fails.
Open the trace at a passing window if one exists. At each
failure the surrogate factor can only underestimate the true
open increment. With no passing window the whole product is
a lower bound directly. Use the Wilson cost of the union of
failures only for the opposite inequality.

15:12 UTC. 1798557034-72401 failed at the expansion of an
integral of a sum in response. After making the pointwise sum
explicit, 1798557079-72628 accepted all 19 reports in the
Wall, Transport, Comparison and Memory bundle. The first two
sections of the box argument are in lean/Collective/Boxes.md.
Ground-state factors may still couple boxes at one end.
A wall gauge is required only within one box and window.

15:15 UTC. Boxes.md now includes the Neumann derivation as
a separate check of the weighted response. For the period test,
if D is the positive neutral trace at p in vacuum units and E
at 2p, then E ≤ D and E ≤ 1+(D−1)². Thus D²/E < 9/5 implies
D < 3/2. This is sharp for these two moments alone. Job
1798557269-73607 checked the three spectral inequalities with
an unused lower bound in margin. Removed it for the expanded
suite. The strict inequality itself still has to be proved
on Wilson walls at a fixed physical aspect.

15:16 UTC. Full source bundle in 1798557311-73860 returned
zero, 48 theorem reports with only the three standard axioms.
Checked the hashes against the queue and matched each of the
eleven source bodies to the checked input. No placeholders or
native decision procedures found. The wall period construction
includes the eight center seams, with the failed-history cost
bounded against the ordinary trace before neutral averaging.

15:23 UTC. Pushed the box and period arguments at 039cf34e79.
Another route is the positive noise integral of row 1337.
The conditional score of the vacuum after a noisy observation
does not equal the observed conditional mean of the derivative
of a test. It contains a covariance with the vacuum force.
I have no volume-independent estimate on that covariance or
a way to remove the erasure bit by that route.

For the periodic thermal test, try differentiating the observation
*density* in its heat time. Given the entire complement of one
color on the first slice, the link heat scores are centered and
independent. Their individual squared norms cost order β² by
spherical integration by parts. This suggests an O(β√N) speed
in Hellinger distance for the whole experiment, improving the
small-noise region of row 1337 (15). Here N=n³. Check this for
the crossed experiment and for the neutral trace too.

15:25 UTC. For a spin x with density proportional to exp(t),
t=h·x and r=|h|, the score W=r²−t²−3t has mean zero and
E W²=r²+5 E t². The identity comes from a total derivative
in polar angle. An independent route applies symmetry of the
spherical Laplacian to W and the density. The first Lean run
1798557848-76307 exposed unresolved typeclass equality goals
in the derivative comparison. Testing their reduction by
reflexivity together with the aggregation over six colors.

15:28 UTC. 1798557919-76567 exposed pointwise function powers
in the derivative and a missing integral lemma. After expanding
the powers and using a nonnegative square, 1798557972-76813
accepted Sphere and the sum over colors. 1798558022-77062
accepted all Noise statements with an unused simp argument.
I replaced it by the explicit pointwise goal.

At large noise the last result in gap-solve45 uses γ < 1/12
for trees in the Gaussian comparison. Test a bound on the
*mean log density* directly. Each link on an ordered tree gauge
costs a path of O(b) plaquettes, so its fourth moment is
O(b^4/β²) from individual face moments. The action discrepancy
should then cost O(b²/√β) per face. A boundary-restricted Gaussian
trial can give the needed lower bound on the normalizer. This
would allow γ=1/6 for both the ordinary and neutral experiments.

15:30 UTC. For the larger Gaussian boxes the true bootstrap
needs no exceptional chart. Use principal logarithms off a null
set. Their Haar Jacobian is ≤1 after its constant tangent factor.
For the lower bound on normalization, a Gaussian in tree
coordinates with boundary tangents pinned has single-coordinate
variance O(b/β) by the linear version of the same paths. Restrict
to a unit chart on each box only in this trial. This permits
b of order β^(1/6). For the neutral two-slice density put a
uniform center seam in each half before normalizing. Both halves
then have product conditional law given the two cuts and seams.
Testing the mean action error in Lean.

15:32 UTC. 1798558186-77636 passed Noise and found a missing
lemma name for a list norm in Curl. Replaced it with a direct
induction. 1798558247-77931 checked the full 14-source bundle.
All 61 reports use only the three standard axioms. Source and
log digests match the runner, and all source bodies match the
checked input. The Gaussian argument uses an expectation under
the true law in one direction and under a separate boundary
trial in the other. Neither estimate establishes a lower edge
of the physical spectrum.

15:34 UTC. The corrected score and curl sources are at 4c5cb478d8
and the two hand arguments at 8de4f31902. Tested (G1) at fixed
noise. Even its first term grows like N, and the linear small-noise
cost already exceeds one. The charged sector cannot be inferred
from local action arrays, which are exactly unchanged by a flat
center flip as in gap-solve45 after (7). The proof controls only
the two end intervals. I also checked the translation and
normalization for independent seams. No assertion about physical
decay follows.

Return to (B2) for a stronger formal check. Prove the actual
rectangle inequality with ordered edge products in an arbitrary
normed ring, including the sum over all parallel lines and the
pinning on the three observed sides.

15:37 UTC. In 1798558510-79081 a recursive unfolding needed
an explicit equality. Job 1798558552-79236 then accepted the
rectangle and three-sided bounds. Job 1798558565-79382 was a
name lookup with several missing quaternion lemmas. In
1798558602-79596 the ordered products and plaquette action were
checked directly with Quaternion ℝ. The theorem wilsonPlane uses
unit norms and the three side pins. The paths are part of its
formal definition. This discharges the plane geometry, with
the application of the axial gauge still by hand.

15:38 UTC. Full local suite 1798558632-79902 passed with all
17 sources, 71 checked statements. Source and log hashes match
the runner. Every source body occurs once. No new axiom,
placeholder or native decision procedure. The checks were on
the generated bundle with Mathlib.

15:43 UTC. New target from [row 1153](../library/gap-solve6-astra62.md),
(21). Its reversible-chain fourth moment is a vacuum result. At
finite period the bridge drift obstructs that argument. In temporal
gauge the arc chord is a difference of quaternion coordinates. Try
conjugating the positive transfer by exp(r f) on this arc. An
even-kernel perturbation is quadratic in r. A skew perturbation
should also cost only quadratically in the Schatten norm by a
singular-vector inequality. Using the unprojected trace costs a
ratio controlled by row 1145 (17) only on long periods.

New way around that ratio. Insert a projection on degree ≤m in
the two endpoint vertex gauges throughout the tilted arc. It
preserves the first m derivatives from an invariant end. Its kernel
as an average over gauges has a bound exponential in m. Charge
this only once in the Schatten trace via spectral Jensen. For
complex r leave its imaginary part as unitary conjugation before
compressing each term. Test whether this proves moments of every
order uniformly even on short even periods.

15:45 UTC. Job 1798558981-81589 was a lemma lookup with
missing names. Job 1798559064-82234 accepted the three statements
in Skew.lean. For singular vectors u, written as w+z, and v=w−z
of H+B, the squared singular value is at most
‖Hw‖²+4‖Bw‖². Here H is positive and B skew. This follows by
dropping the negative H energy on z, then Cauchy with the two
lengths ‖w‖ and ‖z‖. The midpoints form a contraction frame.
Use the even power n of the actual period. The key is that a
projection C in ‖C T C‖_n costs only one insertion in
Tr(C (T* T)^(n/2)), by spectral Jensen. Testing the coefficient
preservation and Cauchy extraction.

15:49 UTC. 1798559112-82488 and 1798559192-82988 were name
lookups. 1798559164-82793 exposed the order of nsmul_mem arguments.
After fixing this, 1798559220-83120 accepted Degree and Moment.
In 1798559269-83402 periodicMoment also passed but a zero weight
in Frame lacked a type annotation.

Simplification. The unnormalized electric kernel on the embedded
sphere is exactly exp(−β|x−y|²/2). A real linear tilt multiplies
its Fourier Gaussian by a phase and the scalar exp(r²/(2β)).
Thus the tilted step is this scalar times F U F* with U unitary.
The imaginary part is a unitary conjugation. Schatten Hölder
and the one-projection bound now work at *every* period, including
odd. This gives a different check of the skew approach. In the
long-direction regime (17) also yields a joint estimate for any
real linear combination on a whole slice. Test both scopes.

15:51 UTC. 1798559338-83697 accepted the finite frame bounds
and exposed a missing square expansion in the Gaussian integral.
1798559401-83943 accepted Shift, Frame and Trace. The direct
translation of the real Gaussian features also avoids the Fourier
transform. Prior-work correction after searching for P-TG. The
Gaussian feature construction is already [row 1955](../library/gap-gdt-fable.md),
§4.2. [Row 1969](../library/gap-conj-astra62.md) (3a) proves
a sharper result for all sources on sufficiently large even
cubes at each fixed coupling. It also implies the strip fourth
moment there. The contribution sought here is the projection
argument at arbitrary aspect and period with no size threshold,
and its application to (G7). Row 1972 explains why a sharp
general rectangle bound alone would not solve additive return.

15:53 UTC. Full bundle 1798559491-84575 accepted 87 statements
from 24 sources. Checked source and log against the queue, all
bodies and log prefix. No extra axioms or placeholders.

New use of the strip control. Keep the cubic term in the true
minus linear action. In scaled logs X=√β z, it is a pairing
of DX with a local quadratic Q(X), multiplied by 1/√β. Couple
DX to the Gaussian curl G at cost twice the *unknown* relative
entropy. Replacing DX by G costs order b times the square root of
entropy per site. Write Q as a telescoping series of dyadic
piecewise constants along the last tree axis. On intervals of
length h the L² size of the changes is O(√(b h)) by the width-one
strip estimates. A sum of Gaussian curls on that interval has
L² size O(√h) by orthogonal projection. This would cost only
O(√b log b) per site for the pairing, without assuming the two
arrays independent. The error involving the entropy can be
absorbed, and the trial cubic integrates to zero by symmetry.
Aim at b comparable to β^(1/3).

15:57 UTC. Pushed 9bee24b908. In Boxes §2, n=X rows require
a final layer of faces beyond the strip ending at x=X−1. Append
an artificial zero-deficit row with identity rails and a duplicate
horizontal link. No pin is needed on H. Jobs 1798559720-85659 and
1798559778-86050 accepted the dyadic pairing for arbitrary real
Hilbert spaces and the cubic product remainder respectively.
Testing the entropy absorption with the *signed* log normalizer.
This should give a two-sided pressure bound also for short period s
by matching to a Gaussian conditional on each remaining temporal
root holonomy. The wrap rotates its spatial links by Ad(h).

15:59 UTC. Job 1798559828-86648 passed the signed entropy and
pressure implications. The combined local suite 1798559867-86953
accepted all 96 reports in 27 source files. Source and output
SHA-256 values match the queue. Each body occurs exactly once.
No extra axioms, placeholders or native decisions. The signed
entropy estimate retains the term 2(log ZG−log Z). This also
gives the upper pressure bound, by nonnegativity. Wrote the
open-half calculation through α < 1/3. The two couplings are
different. The first pays for the cubic, the second has to be
independent of the other half given the cuts and seam signs.

16:06 UTC. Pushed the arguments and receipts through
58a36bd326. Changed-file checks passed. An empty path list
also invoked the vocabulary lint across the sparse checkout.
It found 30 pre-existing human-review flags in four docs/repo
files and changed none. None of the changed files was flagged.

Rechecked (1), (34) and (35) of row 1298 against (3) of
row 1290. The midpoint gradient controls the arithmetic midpoint,
not the original vacuum slice. Substituting (35) in the integrated
Bochner identity leaves the Hessian-square term, which has no
upper estimate of the needed size here.

Test an exact alternative on a single limiting semigroup step T.
For B=1−T and 0<c<1 ask for ‖Bv‖² ≥ c ⟨v,Bv⟩ on a dense family.
This uses three times and cancels the full fixed space. Try to
derive contraction by 1−c on the closure of the range of B, and
the converse. Then test passage to this inequality from the
two wall predictors under phase-specific correlation convergence.
No unproved covariance bound is used in this test.

16:10 UTC. The right test for the spectral measure formulation
uses q=exp(−m). Require D(k+1)≤q D(k) at arbitrarily large k
for each generating reading, with D(k)=C(k)−C(k+1). It cancels
any mass at energy zero. For x=exp(−E) a successful test implies
k∫(1−x)(x−q)_+² ≤ q μ(total) by a tangent bound. This replaces
the dense-space route by direct integration. A single witness
D(1)>0 then gives an upper bound log(D(0)/D(1)) on the mass.

1798560349-89505 was a lemma lookup. 1798560449-89849 exposed
an incorrect rewrite of a squared positive part and a pointwise
integral mismatch. 1798560471-90050 passed after the repairs.
1798560501-90248 needed an exponential injectivity lemma.
1798560547-90481 then accepted all 12 statements through
physicalThreshold. Testing passage from wall predictors using
only convergence of first differences.

16:12 UTC. 1798560606-90743 accepted the passage from
differences with linter warnings. Cleaned the proofs. A set
simplification in 1798560658-90991 unfolded interval membership
on only one side. Restricting the simplification fixed this.
1798560701-91278 accepted spectrumFromWalls, but the strict
log check caught a deprecated name. Replaced it with ofPred_mem_eq.

The statement uses an actual set S detected by the measures on
open intervals and more generally open sets. It proves exclusion
from (0,m), boundedness of the admissible set, strict positivity
of its real supremum and an upper bound from one nonzero
correlation drop. This is a conditional spectral theorem.
In particular I have not verified the Wilson signed test, or
the common phase required for the inputs.

16:13 UTC. 1798560739-91480 returned zero. The verified
bundle contains all 32 sources, 112 matching axiom reports,
no other diagnostics and only propext, Classical.choice and
Quot.sound. Source and log byte matches, all bodies, log prefix
and placeholder scan passed. Checked with Lean 4.33.1 and the
runner's Mathlib. No independent project build or proof of
the Wilson hypotheses.

16:14 UTC. The adversarial measure with density exp(−E)
on the positive half-line passes a diagonal small absolute
error test and fails the fixed-lag spectral criterion exactly
as it should. Added that scope check to Threshold.md. The
last proof sources are at 37ab25b8a1. All 112 statements have
matching axiom requests. Returning the part for independent
review with the physical estimates open.
