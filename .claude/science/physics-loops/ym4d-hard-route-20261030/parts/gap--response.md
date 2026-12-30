lead: OpenAI/GPT-6/configured response-20261230
lease_until: 2026-12-30T14:17Z

# Spatially varying Wilson response

## Repo search

Start fd6f20f77795559f6c0e1ac035a5328b3d1f0989, 2026-12-30 13:23 UTC.
The sole advertised branch is astra/mass-gap-mini on a local remote.
No main, planning ref or PR inventory here. Search in parts, library,
FINISH and Lean for annular tests, WilsonTimeSmooth and inhomogeneous
sources led to [mirror](gap--mirror.md#0859-utc--verification-and-open-work).
[Contract §0.1](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
requires E, F, S and G in one theory for each group. All remain open
here. Research only. No endpoint or audit change.

## State of attack

Target the signed correlation of two local marks under the Wilson
measure. Test a spatially varying coupling directly against the
two-scale source. Seek either a scale improvement or a proved new
estimate on this pair with explicit losses. Check the force identities,
boundary terms and normalization on the actual lattice. A change of
criterion alone would leave the main estimate open. Physical field
matching and transfer to the full space are separate obligations.
Use Lean for proof and record failed attempts and independent checks
here. Build logs in /tmp/ym4d-response/log.

## 13:28 UTC · First test

Search at 4930d426a for plaquette contact terms, covariance lower
bounds, score variances, two outgoing links, Ward identities and
arbitrary sources. [Upper chain §3](upper-chain.md#3-the-contact-term-is-a-theorem)
uses six equally weighted staples and gives a large-β bound for scalar
block sums. Those signs and the conditional radial law are special.
[WilsonSingle](../lean/oblique/WilsonSingle.lean) changes a single link.
[WilsonFrame](../lean/oblique/WilsonFrame.lean) gives SU(2) coordinates.
No matching proof seen for arbitrary signed sources. Context only,
[Jaffe and Witten](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
p. 6. No imported physical estimates.

Try an all-β bound on the *entire* plaquette covariance matrix with
no hypothesis on a mean plaquette, on every N⁴ torus, N ≥ 2. For
F = ∑ c_p energy_p and arbitrary real b, seek

    E[(F−b)²] ≥ c (1+|β|)⁻² ∑ c_p²,   c > 0 absolute.

This targets the part of an inhomogeneous source response that can
be subtracted exactly before testing long-range correlations.
First use mixed rotations of both outgoing links of p. The four signs
kill a plaquette that sees at most one of those links. For the shared
face contract against the four real coordinates of its unrotated
holonomy. Require an identity even when its trace vanishes. Next
bound the L² cost of the change of density by the *second* difference
of the action, allowing rotation angle of order 1/√β. Finally check
whether witnesses from separated sites are orthogonal. A successful
test must keep a volume-independent constant for arbitrary c_p,
including alternating signs. Try to extend it to prediction error
from outside a region, then test whether it yields a spatial drop.
A lower bound on local noise alone gives no such drop. Alternative
routes are a mixed Ward identity for the remaining nonlocal response
and a direct attack on the scale comparison by reflection.

Workflow and physics-loop references matched to the starting git
blobs via the local slab-sign snapshot. Main freshness unverifiable.
No registered framework premise from axiom_premise_nodes.json enters
this Wilson problem. No mass input or fit. Campaign branch lease and
local guard, machine and push preflight passed with matched lab_ops,
no model floor or ulimit test passed. Local wrapper limits Lean to
one job and 7000 MB. Repo scripts and vocabulary YAML absent in this
sparse tree. No public posting or PR to this local-only origin.

## Finite difference on SU(2)

[Spin](../lean/oblique/WilsonResponseSpin.lean),
[Corner](../lean/oblique/WilsonResponseCorner.lean) and
[Faces](../lean/oblique/WilsonResponseFaces.lean) compiled, logs
Spin.pJ528e, Corner.yJ7piV, Faces.pOBWiU. Earlier failures involved
a group instance hidden by the gauge model, simplification under a
conditional, signs and rebracketing.

Write τ for the normalized real trace. At the base of p=(z,a,b),
multiply its two outgoing links on the left by x+s y A and x+u y B
respectively, s,u signs, 0 ≤ x ≤ 1 and x²+y²=1. Use (A,B) in
(i,i),(j,k),(k,i),(i,j) in the quaternion frame of WilsonFrame.
For holonomy P, the new trace on p is τ((x−u y B)(x+s y A)P).
The coefficient of su is y² τ(−BA P). The four readings τ(−BA P)
have squares summing to one. Every other face sees at most one
of the signs, since e_a, e_b and zero are distinct for N ≥ 2.
Thus for each coordinate the signed sum of F is exactly −4 y²
times c_p times that coordinate. Simultaneous reversal inverts
the move. The central second difference of the *total action* is
at most 640(1−x) in absolute value, using at most 80 affected faces.
This estimate is pointwise. Next pass to probability and estimate
the response of each local signed change of density.

## Dual observable

[Law](../lean/oblique/WilsonResponseLaw.lean) passed, log Law.qamIuu.
For a move T with inverse S, pull the coordinate through the inverse
and multiply by w(SU)/w(U), w=exp(−β action). This part integrates
against f as the original coordinate against f(TU), by product Haar
invariance. Its second moment is bounded by exp(640|β|(1−x)), since

    w(U)² / w(TU) ≤ exp(640|β|(1−x)) w(SU).

This holds also at β=0. No expansion in powers of β. In
[Probe](../lean/oblique/WilsonResponseProbe.lean) the negative
mixed difference of the parts summed over the four coordinates
gives Q_p. Probe.vZQZmE verifies E[Q_p energy_q]=4 y² δ_pq
and E[Q_p²] ≤ 256 exp(640|β|(1−x)). E[Q_p f]=0 when f ignores
the outgoing links at the base of p. Corrected a measurability
instance mismatch in the first drafts by typing the change of
variables on the fixture field. Cleaning an unused instance warning.
Next combine the Q_p without spending a factor of the volume.

## 13:37 UTC · Uniform lower bound

KERNEL, original finite lemma. [Support](../lean/oblique/WilsonResponseSupport.lean)
uses the action ratio on affected faces. Q_p sees at most the
union of the forward stars of z and z−e_i. Thus Q_p is orthogonal to
every Q_q except for at most 400 q, counting p. By symmetry use the
intersection of the two incidence tests. [Gram](../lean/oblique/WilsonResponseGram.lean)
sums 2〈f_p,f_q〉 ≤ ‖f_p‖²+‖f_q‖² on these pairs and proves the dual bound
by completing the square. [Variance](../lean/oblique/WilsonResponseVariance.lean)
sets x=1−1/(1+640|β|). With any real coefficients a, any continuous b
and any set D of faces such that b ignores the outgoing links at
every base of D,

    ∑_{p∈D} a_p² ≤ 19200 (1+640|β|)² E[(∑_p a_p energy_p − b)²].

Here N ≥ 2, β real. The sum on the right is over *all* faces. This
includes the entire covariance matrix by taking D full and b the
mean. No translation or permutation invariance of the coefficients.
Logs Probe.epgGBl, Support.gw1QEn, Gram.Uij3km, Variance.X264Uo.
Only propext, Classical.choice, Quot.sound. First drafts had
coercions between two presentations of a field and a constant map.
No cross-provider review. Next test this on the stress mark, including
its corner averaging, and separate the exact contact contribution
from the signed pair before trying a scale estimate.

## 13:44 UTC · Independent differential check

Hand calculation only, distinct from the finite rotation and sparse
Gram proof at c732c782e. Condition on all but the four outgoing links
at a site z. For p based there, let X,Y generate left multiplication
by unit imaginary quaternions A,B on the two links of p, respectively.
Let H be the sum of energies with coefficients a, centered under this
conditional law. L is the log density of the conditional Wilson law,
t=|β|. For N≥2 each link occurs just once on each of six faces.
The two links occur jointly only on p. Therefore X and Y commute,

    |X²L|, |Y²L| ≤ 6t,   |XYL| ≤ t,
    W = XYH = a_p τ(BA P),

where P is the holonomy of p. W, XW, YW, YXW are all bounded by
|a_p|. Haar invariance and integration by parts on the compact
group give E[(XL)²] = −E[X²L] ≤ 6t and
E[(XL)⁴] = −3 E[(XL)² X²L] ≤ 108t², likewise for Y.
The conditional adjoints are X* = −X−XL and Y* = −Y−YL. Thus

    E W² = E[H Y*X*W],
    Y*X*W = YXW + (YXL)W + (XL)YW + (YL)XW + (YL)(XL)W,
    ‖Y*X*W‖₂ ≤ |a_p| (1+2√(6t)+(1+√108)t) ≤ |a_p| (2+18t).

Sum over (A,B) = (i,i),(j,k),(k,i),(i,j). The left sides sum to a_p²
by the unit quaternion identity. Hence |a_p| ≤ 4(2+18t) ‖H‖₂.

Color the sites appearing as bases in D such that sites in one
color share no face as outgoing-link sites. At most 25 colors suffice
by greedy coloring, since all conflicts including self are in nbr.
Given the complement of a color its conditional law is a product,
its terms in F add with no joint dependence, and b is constant.
The conditional variance of F−b is the sum of the one-site variances.
Sum the squared bound over at most six faces per site and then the
colors. This yields 9600 (1+9t)² as an alternative penalty. This
also checks predictors b, which need no derivatives. I use only the
larger Lean constant below. The check does not depend on expansions
of the density ratio or a sum of dual observables.

## 13:51 UTC · Two different readings of the rotation

[Mark](../lean/oblique/WilsonResponseMark.lean) passed in Mark.7EfecZ
and was pushed with the differential check in 0a7488c49. For the
actual mark M_x let v_x(p) be its signed coefficient on a face.
It uses four corners in each of the planes 02,03,12,13, with the
last two negative. Its paired response is 4 y² v_x(p). The goal is
to subtract the Gram matrix of the v_x divided by the penalty.
A first verification attempt on its diagonal failed on Fin 4
arithmetic and a simplification of a square.

Try a different use of the rotations for long strings. For T with
inverse S and a test g ignoring the base, define Rg = w(SU)g(U)/w(U).
Its pairing with f is the pairing of g with f∘T. Seek a strict
contraction preserving the pairing with f whenever f∘T+f∘S=2x f,
and iterate on separated sites. In particular a fundamental trace
word visiting an outgoing link only once at each selected site
has this property. Compare the conditional *mean* estimate cited in
[the earlier calculation](../library/gap-ld-adapted-astra62.md#L73)
and the concern about bare observables in upper-chain §10. The
target here is relative to the actual L² norms on both sides.
A local mark does not meet this transformation law at a distant
site. Test what this leaves uncontrolled before using the estimate.

## 14:00 UTC · One step

[Contact](../lean/oblique/WilsonResponseContact.lean) passed in
Contact.mU6rAO, with ∑ v_x(p)² = 1 exactly including period two.
Their Gram entries vanish beyond a depth difference of four for
every admissible Depth. Applied to the angular sum this needs a
matrix expansion. The initial draft used the wrong order of
summation and a different bare in scope.

KERNEL, original finite lemma. [Move](../lean/oblique/WilsonResponseMove.lean)
and [Step](../lean/oblique/WilsonResponseStep.lean) passed individually
in Move.MGg3gv and Step.5OUAoo. Let δ=1/(1+640|β|), x=1−δ. For the
two inverse rotations T,S along the first quaternion axis, write
R₊g=w(SU)g(U)/w(U) and R₋g=w(TU)g(U)/w(U). For exterior g, each
has squared norm at most 3‖g‖². This follows from the pointwise
density inequality by changing variables under Haar. Each can
introduce dependence only in the neighborhood of the base.
For Dg=R₊g+R₋g−2xg,

    〈Dg,g〉 = 2δ ‖g‖²,   ‖Dg‖² ≤ 12 ‖g‖²,
    ‖g−δ Dg/6‖² ≤ (1−δ²/3) ‖g‖².

For f∘T+f∘S=2x f, 〈Dg,f〉=0. This can be tested against a string
along a long straight segment closed by a disjoint return path.
At β=0 one could do better since a single Haar link averages the
word to zero. The iteration must keep the transformation law on f
and the support condition on g separate. Lean caught a multiplication
type mismatch and a power normalization problem on a first draft.

## 14:02 UTC · Application to the signed test

KERNEL. [Residual](../lean/oblique/WilsonResponseResidual.lean),
[Annulus](../lean/oblique/WilsonResponseAnnulus.lean) and
[Local](../lean/oblique/WilsonResponseLocal.lean) passed in
Residual.IOZXYD, Annulus.LzAvC8 and Local.mXIusS. Corrected the
summation and namespace issues and adjusted elaboration of the
finite mesh identity after a heartbeat timeout.

For C(y)=E[M₀ M_y], κ=1/(19200(1+640|β|)²),

    R(x,y) = C(y−x) − κ ∑_p v_x(p) v_y(p)

is positive semidefinite for every N≥2. In particular C(0)≥κ.
Whenever D.r y>4, |C(y)|+κ≤C(0). The shell test Jₖ of
[WilsonTimeGrid](../lean/oblique/WilsonTimeGrid.lean) is exactly
unchanged with C(y) replaced by R(0,y) on every fitting grid. The
strict pair bound applies at every nonzero term. This subtraction
has no volume price. It also has no growth in separation, so the
positive diagonal available for Cauchy–Schwarz is still C(0)−κ at
every scale. The calculation leaves the sign of Jₖ−257 Jₖ₊₁ open.

The direct string trick on M₀ at a distant site fails the required
identity. Indeed M₀ is unchanged when the site's depth exceeds two.
Then D M₀ pairs with M₀ as 2δ C(0)>0. This is the exact scope of
no_remote. It does not address expansions with intermediate
nonlocal observables or rule out a different rotation argument.

## 14:06 UTC · Relative perimeter estimate

KERNEL. [String](../lean/oblique/WilsonResponseString.lean),
[Packing](../lean/oblique/WilsonResponsePacking.lean),
[Path](../lean/oblique/WilsonResponsePath.lean). Logs String.xh1Uj4,
Packing.oZAJT3 and Path.ZLuSX1. Repaired the SU(2) link types,
a conflict-set argument, and proofs about lists and continuity.

For any list of n distinct sites let f be the normalized real trace
of the product of their direction-0 links in list order, followed
by any continuous SU(2)-valued B ignoring all outgoing links at
those sites. Let g be any continuous real function ignoring them
as well. For every N≥2, β real,

    |E[f g]|² ≤ (1−1/(3(1+640|β|)²))^⌊n/25⌋ E[f²] E[g²].

In particular take n consecutive internal origins on a straight
side of a rectangle. The closing path, including the unused part
of that side, uses only other origins. For a simple segment the
trace can be cycled to put any one selected factor first. The
rotations give the required identity by SU(2) linearity. A maximal
separated subcollection covers the origins by neighborhoods of size
at most 25. For each of its elements replace g by the improved test
while keeping f fixed, and at the end apply Cauchy–Schwarz. More
generally decay applies to any joint solution of the averaged
rotation identities. The proof does not use three-dimensional
surface independence or any estimate of the partition function.

This is relative suppression even if the word has small or large
second moment. It is not an area law or a rate in the separation
of fixed local observables. Next verify the predicted power and
the precise refinement statement for the relative estimate.

## 14:09 UTC · Single-link check of the relative estimate

Another hand check, restricted to the word case of b3d8a1378.
Select separated origins, fix all variables except the selected
direction-0 links, and disintegrate the Wilson law. No face has
two selected links so these links are independent conditionally.
On each such link with the others fixed, X²f=−f for the generator
of any one unit quaternion axis. With conditional mean m, density
exp L and t=|β| the integration by parts identities above give

    −m = E[(f−m) ((XL)² + X²L)],
    m² ≤ (√108+6)² t² E[(f−m)²] ≤ 289 t² E[(f−m)²].

Thus m² ≤ [289t²/(1+289t²)] E[f²]. This includes t=0.
Averaging on one selected link preserves X²f=−f on every other
selected link because the conditional measures factor. Apply
successively and integrate the last conditional squared norm
against the law of the fixed variables. Exterior g is unchanged,
so Cauchy–Schwarz gives the relative estimate with this factor
per chosen link. It is no larger than the Lean factor since
1+289t² ≤ 3(1+640t)². This check uses the continuous axis identity
for a trace word. Only the finite rotation proof covers the more
general eigencondition used in String.

## 14:16 UTC · Predictions and varying cutoffs

[Predict](../lean/oblique/WilsonResponsePredict.lean), Predict.A5u7Zl.
KERNEL. For the actual optimal mark predictor from all sites at depth
at least r, 2<r, every admissible D, N≥2 and any β,

    powerAt D β G r + κ ≤ C(0).

Indeed apply regression to M₀ with the predictor as b, and take
all faces with base at depth ≤2. Their squared coefficient sum
is one. Orthogonality identifies the squared error with
C(0)−powerAt. More generally, for f satisfying the averaged
rotation law on m distinct bases, any projection hiding all those
bases has squared norm at most (1−δ²/3)^⌊m/25⌋ ‖f‖². This last
claim is projection_decay. The first bound does not repeat at
the next cut without a new estimate on the intervening predictor.

[Limit](../lean/oblique/WilsonResponseLimit.lean), Limit.GjNGlm.
KERNEL. For the strings above along any filter of periods, couplings
and test functions, the squared uncentered correlation divided by
the two second moments (zero for zero denominator) tends to zero
if ⌊n/25⌋/(3(1+640|β|)²) tends to infinity. The exponential estimate
is pointwise in the cutoff. Corrected a filter lemma name and two
variable warnings. No physical scaling law for β is presumed.

## 14:17 UTC · Verification and open problem

Research through 89d7aa9160dd2d1b6ed9d807fa0116de20544ce9, pushed
to the local astra/mass-gap-mini branch. The 20 new WilsonResponse
sources built individually. Clean grouped rebuild of all 307 files
in lean/heat and lean/oblique, 11 groups. Matched source hashes to
the rebuild manifests, including the committed bytes for all 20.
All 1029 distinct #print axioms reports used only propext,
Classical.choice and Quot.sound. All 75 new reports matched their
individual builds. No warnings in the passing builds. The two new
groups also passed LeanChecker's replayFromImports, using the same
kernel. The two integration by parts checks above remain informal.

Lean 4.33.1, 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, fixture
sa-ym4-lean-3932084a, mathlib 0df444a360eaa60ab8c11dca51a86af692955474.
WilsonDefinitions.lean SHA-256
459555bb5c673a4d395d784b2e563dedcb99747299adee73d13fbe56b723c3f2.
To reproduce individual builds, use the fixture and put a fresh
output directory first in LEAN_PATH. Follow local imports in
topological order in the two directories. For each source f with
basename m excluding the extension use
`lean -R "$(dirname "$f")" -o "$out/$m.olean" "$f"`.
The grouped build collects external imports and closes file-local
noncomputable sections. It reuses the external dependencies.

Logs under /tmp/ym4d-response. The out directory has source manifests
and per-group logs. See log/suite.ASHDOH and log/suite.O0XrL2, with
log/reports.log for individual identities. Stopped leanchecker --help
when it selected a default scan, and stopped a slow command-line scan
for ResponseBatch. A sandbox-denied signal on the first was followed
by a successful session interrupt. Called replayFromImports directly
on each named module. Both passed, log/direct-ResponseBatch.nvfZgV
and log/direct-StressBatch.zITlS3. The first numerical preflight
refused at 35% free memory. The second passed at 59%. All 15
checks/oblique_*.py regressions passed serially under the numeric
lock and RSS guard in log/checks.B3KAV4. OS priority adjustment was
denied despite the preflight. Lock released. No monorepo-wide build
or vocabulary lint in this sparse tree. No separate provider review,
ledger advance or public posting.

### What is missing

1. Even for SU(2), the sign of Jₖ−257 Jₖ₊₁ at arbitrarily fine
   cutoffs for each sufficiently large k is unresolved. The fixed
   loss κ comes from local variation, disappears from separated
   terms and goes to zero as |β| grows. Iterating the first cut
   would require control of a new observable at each layer.
   No estimate here puts that predictor in the joint rotation
   subspace on many sites. A sum over many strings would also
   require control of the sum of the coefficients times the norms,
   including cancellations. A bound for a single trace word
   supplies neither fact.
2. The continuum identification of the same normalized stress
   test at every scale, the heat representation, curl identity
   and rotation bounds of the [conditional theorem](../lean/oblique/WilsonTimeSmoothGap.lean)
   are still missing on a common physical theory.
3. The construction of the continuum theory with the required
   fields, short-distance properties and positive full-space gap
   for each group remains open. These finite estimates prove no
   positive physical mass. No route is closed by this note.
