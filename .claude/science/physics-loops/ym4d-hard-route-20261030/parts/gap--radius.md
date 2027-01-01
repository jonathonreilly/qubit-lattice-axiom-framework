lead: OpenAI/GPT-6/configured radius-zsj4Ql
lease_until: 2027-01-01T23:51Z

# A pinned comparison in both directions

## Results and scope at handoff

**The continuum problem remains open.** The calculations below
start from the periodic SU(2) Wilson law. Write C(d) for
[the negative of the ordinary two-point function](../lean/oblique/WilsonShearGram.lean)
of the time-odd [clover](../lean/oblique/WilsonShearClover.lean)
at integer separation d. N is the side length in lattice units.

| Result | Lean entry points | Scope |
| --- | --- | --- |
| Link reflection positivity and log convexity | [positive](../lean/oblique/RadiusLinkPositive.lean), [midpoint](../lean/oblique/RadiusAllTimes.lean) | Even N≥4, β≥0, gauge-invariant tests on internal links for the link cut. The midpoint result concerns gauge-invariant odd slab observables at separations from 8 to N−8. |
| Strictly positive separated clover | [third](../lean/oblique/RadiusWallThird.lean), [lattice_floor](../lean/oblique/RadiusWallRangeAll.lean) | Even N≥8, β>0. C(3)>0 uniformly in volume on each compact positive coupling interval. The same interval admits r>0 with C(d)≥4r^(d−2) and C(d)≥r C(d−1) for 3≤d≤N−6. |
| Local Wilson action fluctuations | [joint_tail](../lean/oblique/RadiusSiteTail.lean) | Exponential bound for the sum over any set of sites at even N and 0≤β≤2·2^N. |
| Ordinary covariance | [spacetime_floor](../lean/oblique/RadiusPinField.lean), [spread](../lean/oblique/RadiusTailSpread.lean) | Variance lower bound for arbitrary real weights, N≥5 and β≥0. With nonzero Smear.Match, the specified spacetime sums fail tightness even after recentering. This leaves separated correlations open. |
| Limits of one temporal correlation | [existence](../lean/oblique/RadiusLawWilson.lean), [uniqueness per profile](../lean/oblique/RadiusLawMatch.lean), [collapse](../lean/oblique/RadiusRelativeZero.lean) | Along a subsequence the normalized limit u has a unique probability law μ on [0,1] with u(1+t)=∫ x^t dμ for t>0. The finite energy part may vanish. At β≤1/64000 the unit-normalized readings vanish in the limit for each fixed time above one. |
| Spectral law at all positive times | [tests](../lean/oblique/RadiusOriginTests.lean), [criterion](../lean/oblique/RadiusOriginCriterion.lean) | Equivalence for a single scalar channel. The family of finite comparisons is unproved on a physical trajectory. |
| Conditional physical gap | [spectral_of_drop](../lean/oblique/RadiusMeetingSingle.lean) | Needs the stated theory, energy-momentum, vacuum, short-distance, rotation, heat and local matching data and a late drop. No such common physical witness constructed. |

### Where the estimates fall short

The ratio bound gives an upper bound on the decay rate **per
lattice step**. At spacing a, a fixed r<1 allows the upper
bound −log(r)/a to diverge. A lower bound for the physical gap
needs an estimate in the other direction at times separated by
order 1/a lattice steps. The local comparison and finite cover
do not give it. Positivity of every finite C(3) is also compatible
with the strong coupling collapse proved above.

For a refining sequence of periodic Wilson lattices, write Cₙ(d)
for C(d) on mesh n and tₙ(s) for the integer lag corresponding
to physical time s. Set Rₙ = tₙ(1) and δᵢ = 1/(i+2).
Seek fixed cᵢ>0 and m>0 such that for each J, arbitrarily late
meshes satisfy **both** comparisons.

1. For all 0≤i≤J, require Cₙ(tₙ(δᵢ))>0 and
   cᵢ Cₙ(tₙ(δᵢ)) ≤ Cₙ(Rₙ).
2. For some k≥J with (k+2)Rₙ at most half the period, require
   Cₙ((k+2)Rₙ) ≤ exp(−m) Cₙ((k+1)Rₙ).

The exact quantifiers are in [tests](../lean/oblique/RadiusOriginTests.lean).
Given all the continuum and matching hypotheses of
spectral_of_drop, the second test alone suffices for a gap. Without those hypotheses, even both tests
leave the mixed fields, Euclidean or Wightman reconstruction,
short-distance predictions and full physical spectrum to be
proved in one phase for each group. See the [target](../library/cmtev-contract-r8.md#01-done-the-clay-contract).

## State of attack

1 January 2027, 16:45 UTC. Started at b6fc8f07a698fc70ee53323d9428b6f6aba0cd91
on astra/mass-gap-mini. No user deadline. Target [G](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
with E, F and S in the same theory for each compact connected group
with simple Lie algebra. This attempt starts with the SU(2) periodic
Wilson lattice. The full construction and gap are open.

## Obligations

- gap: A dynamical estimate for the physical clover, strong enough for
  [OneLag](../lean/oblique/ArmTen.lean) on the matched mesh.
- gap: Construct the theories and establish the common field, short
  distance, heat, rotation and matching hypotheses, including those
  used in [spectral_of_eleven](../lean/oblique/ArmPhysicalScale.lean).

## 16:50 UTC · Plan and first discriminator

The [previous criterion](../lean/oblique/StapleOrigin.lean) uses
a fixed outward comparison and enough additional comparisons on
a return arc. Can the return tests do both jobs? Write N=2B,
u(t)=V(2t), P(A) for the prediction of an odd source on planes
A and Q for its squared norm. At offset i the return test
compares planes B+(i+1)s and B+is with 0 held fixed. For the
other direction translate that pin to H=B+t−is. Interchange
the two predictions. The geometry to test is

    Q(P(t+s)) ≤ r u(t) + (1−r) u(a),   t+s ≤ a ≤ B/2.

For this try screening through t,H and then bounding the prediction
on H by screening through a,B+a. Use a much later fixed dyadic
lag for a, then the short tables and the decrease of the continuum
heat law. Success removes the unpinned comparison whenever one
of the return comparisons has bounded constant. Test first on
small positive transfer kernels including the skew insertion in
[Cycle](../lean/oblique/StapleCycle.lean). A violation triggers
a check of the pin placement and direction of the inequality.
Keep the periodic contribution. No infinite cylinder substitution.

Next allow an additive error on binary decisions, to cover rare
cuts and atypical pin values. Test for contraction toward a common
error floor, so the errors need not be summed over the offsets.
Then seek a Wilson estimate of these errors at positive coupling.
A comparison that assumes decay of the clover itself will not
supply the missing physics.

Searched the current branch with rg for opposed and antipodal
planes, conditional losses, returns, balanced cuts, weak Poincaré
inequalities and information in lean, parts, FINISH, the open
registries, l17c and the SA index. Closest are
[the three planes](gap--staple.md#1158-utc--three-planes-suffice-and-the-return-may-be-sparse)
and [information on slabs](gap--slices.md#2319-utc--reduction-to-ordinary-information-at-large-separation).
[Port map F1](../library/port-map.md#0-four-facts-that-shape-the-map)
quotes CA-I 2706–2710. Its Theorem 0 does not assert the gap.
CA-III 10.7 in the index starts from clustering or a gap.
[Clay statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6)
and searches on boundary mixing and lattice decay for context only.
No literature lemma, fitted data or gap assumption is an input.
The separate Lattice, Qubit, Admissibility and Record framework
and its scale, isotropy and realized-state primitives supply no
input. No priority or status claim.

The local mirror offers only this branch. No main or planning
ref, live PR inventory or vocabulary lint. Direct methodology
retrieval failed. Cached workflow, physics-loop references, registry
and lab tools match Git blob IDs in the starting tree. Branch lock
and machine preflight passed, model floor untested, ulimit
unavailable. Serial Lean 4.33.1 with 7000 MB cap. Scratch and
full logs under /tmp/ym4d-radius.zsj4Ql.

## 16:53 UTC · Exact finite diagnostic

Scratch diagnose.py SHA-256
c535a4029a232d61e757df1e40a3d85ee847c896a06a32e0cb19a166c00d3883.
For three integer transfer matrices on three states (including
the cyclic example above), three skew insertions, N=64, s=1 to
4, i=0 to 3 and 4≤t≤16−s, computed conditional event risks
by exact column minima and predicted squares by direct products
of ordinary and marked matrices. Checked 432 cut risks, 378
opposed identities, 1512 paired screening estimates and 1512
estimates in each direction. Repeated geometries are counted.
No failures. These checks concern the recurrence only. They do
not verify a Wilson hypothesis. Numeric preflight passed. Lock
acquired and released, nice adjustment denied, peak RSS 19415040.
See log/diagnose.log and log/diagnose-lock.log.

For the proof allow the comparison to miss by δ in probability.
For a centered score bounded by 4 the signed square has range
inside [−16,16]. A discrete layer sum should therefore cost
32δ plus arbitrarily little. The desired variance bound is
Q(x) ≤ 16 K² Q(x−y) + 128δ with Q(y) ≤ Q(x).

## 16:55 UTC · Tolerating a small probability of failure

Lean checked [Cuts](../lean/oblique/RadiusCuts.lean),
[Loss](../lean/oblique/RadiusLoss.lean),
[Projection](../lean/oblique/RadiusProjection.lean) and
[Screen](../lean/oblique/RadiusScreen.lean). For times or regions
A,B with common H, the comparison asks for a decision Z from H
with Pr[X≠Z] ≤ K Pr[X≠Y] + δ for every threshold pair on A,B.
It is automatic if the constant minority error for X is at most
δ. Reversing A and B costs K+1 by the triangle inequality.
For |f|≤2 on A set v=Q(P_H f) and q=1−1/(16K²). Then

    Q(P_B f) − v − 128δ ≤ q (Q(f) − v − 128δ).

Apply the signed square argument above to f−P_H f and
P_B f−P_H f. The boundedness persists when f is the prediction
of the clover on both ends of a slab. Screening transfers the
same inequality to the readings on the interior plane and pin.
Logs RadiusCuts.cz0bnnkt, RadiusLoss.3_v4un3k,
RadiusProjection.b2kd9363 and RadiusScreen.dw1w3udq.
Earlier drafts failed on unfolding Decisions, nested absolute
values and an ambiguous name in RadiusCuts.rcljs8m_,
RadiusLoss.h7_54mn3 and RadiusLoss.p39o492v.

## 16:56 UTC · A return offset supplies the outward estimate

Lean verified [around](../lean/oblique/RadiusPin.lean) and
[forward and backward](../lean/oblique/RadiusForward.lean).
For N=2B, |f|≤2, f in oddSlab and s≥2, fix d with
2(d+s)≤B. Use the comparison on 0 and B+d+s versus 0 and
B+d with 0 shared, constant K≥1 and tolerance δ. The outward
estimate above holds with r=1−1/(16(K+1)²), replacing u(a)
by u(a)+128δ. For 4≤t and 2t+6≤B the return estimate
contracts the excess over Q(P(t))+128δ by 1−1/(16K²).
This uses the same comparison. The proof needs no lower bound
on the cut probabilities and δ may be zero. Logs
RadiusPin.fac9cs0i and RadiusForward.hkrt9hse.

Next combine sparse return steps. Use the common floor before
taking a product, and control the distant u(a) using the
matching on a later dyadic lag. No estimate of K on the
physical Wilson sequence has yet been proved.

## 16:57 UTC · Next step after 7a3690ea4

Pushed the two directions. The joint build on index tree
75744a1b527d83777536c3d10e1d8a04bc7fab1a matched 1190 earlier
sources and 3454 saved axiom reports. Six new modules, 16
reports, joint imports and LeanChecker replay passed. Suite log
log/suite-Radius-75744a1b527d83777536c3d10e1d8a04bc7fab1a.txt,
SHA-256 55407970f733ddee4024326b6b91aaebb45c2ad892d87d8901435c7e28a63ef6.
The first script wrote the RadiusBatch replay output under the
previous batch's name in the new log directory. Verified the
replay source and output, then renamed the file replay-RadiusBatch.log.

The pin can stay fixed across a succession of comparisons in
**both** directions. If a succession fits in one physical step,
use the product of its factors as one outward contraction. This
might permit every individual comparison constant to diverge.
Test the claim with adjacent microscopic intervals and skipped
intervals. I will allow arbitrary disjoint intervals up to half
the opposite arc, propagating the same 128δ throughout. A
uniform loss per physical length on an initial part of the arc
should suffice if the entire return product there is small
relative to the signal.

## 17:00 UTC · Varying widths and constants

[Route](../lean/oblique/RadiusRoute.lean) permits concatenating
nonoverlapping comparison intervals [i,i+w] and arbitrary gaps.
Use the larger constant K+1 on each interval in both directions
and multiply its factors. Skips contribute one. For the return
use a route from 0 to l≤B/2. With product p the excess over the
one-plane prediction is at most 128δ+4p for the clover. For the
outward estimate take a route from i≤B/2 to j≤i+s with product
r≤q<1. The remote pin stays fixed at B+t−i across the entire
route. After traversing the selected intervals, screening permits
the remaining distance up to t+s. See [Arc](../lean/oblique/RadiusArc.lean).
No bound on individual constants and no requirement that a
successful interval start at 0.

[Iterate](../lean/oblique/RadiusIterate.lean) proves that if
256δ+4p ≤ ε u(s), 4≤s, (m+1)s≤a and 2a+6≤B, then

    u((m+1)s) ≤ (q^m + m ε) u(s) + u(a).

Monotonicity from [time_mono](../lean/oblique/WilsonShearTimeLoss.lean)
absorbs the replacement r≤q after subtracting u(a).
Logs RadiusRoute.zbjh1ibv, RadiusArc.blirdmxy and
RadiusIterate.st16lgzu. Next fix the two distances, take the
refinement limit and only then remove the remote distance.
Try to extract an explicit lower energy edge for the measured
law, separately from the gap of the target theory.

## 17:05 UTC · Limit and measured edge

[Transfer](../lean/oblique/RadiusTransfer.lean) uses Tests L q.
For each ε>0, arbitrarily fine meshes have the routes and the
error budget above. Take the matching limit at fixed j≤k with
m=2^j−1 and a=2^k s. In [Cooling](../lean/oblique/RadiusCooling.lean)
send k to infinity with ε=1/(k+1). The radial inequality
bounds the last term by 2^(−k) times the reference. Thus

    V(2^j) ≤ q^(2^j−1) V(1).

[Edge](../lean/oblique/RadiusEdge.lean) shows E≥−log q almost
everywhere in the **measured** law. Multiply by q^(1−2^j)
and use the one-unit heat integral of the positive deficit
below −log q. Any strictly positive integral contradicts
boundedness. This is a lower bound, with no assertion that it
is attained. [Gap](../lean/oblique/RadiusGap.lean) yields a
positive gap of the physical spectrum under the additional
theory hypotheses listed there. It does not assign that gap
the value −log q.

The four files passed individually. Logs RadiusTransfer.50merj9g,
RadiusCooling._kjev85i (earlier comment in RadiusCooling.djdlkuka),
RadiusEdge.rxzj9606 and RadiusGap.46yj2wir. The first transfer
draft RadiusTransfer.hxa0r1sg needed height unfolded. Remaining
work includes obtaining the dynamical tests on the refining
Wilson sequence and proving the matching and continuum inputs.

## 17:07 UTC · From resampling to the binary comparisons

Pushed cdd037807. Index 624a6ac47179415b2d11ee15d14628994c79c442
matched 1196 previous sources and 3470 reports. Seven new modules,
14 new reports. Batch, LeanChecker replay and joint import of
all 13 passed, only propext, Classical.choice and Quot.sound.
The first generator invocation failed on quoting a list of
batch names before running Lean. Fixed the generator. Suite log
log/suite-Paths-624a6ac47179415b2d11ee15d14628994c79c442.txt,
SHA-256 a2d4c9dd52fdfa10dc97bbd0eaa2e4639bb850b44d13521f72fc18b1b34beb77.

Next attack the constants. Fix a pin a, b≥a+2 and s≥1. Let
p_i be the mean of a test x on a,b+s given planes a,b+i.
By screening, these are the successive conditional means on
the expanding slabs, so the squared increments telescope.
For F=p_1+...+p_s, resampling plane b+i can change only p_i.
I expect the sum of the squared resampling residuals to be at
most Q(x)−Q(p_0), while the conditional variance of F above a
is at least s² times that of p_0. Thus a weak Poincaré inequality
with constant C s², restricted to sums on the pinned planes,
could yield a width-s test with a fixed constant. Test these
two bounds separately by enumeration. Try the Wilson inequality
directly, keeping the actual volume dependence. Compare
[alternating forces](gap--slices.md#0121-utc--alternating-bound-proved)
and [single-plane noise](../lean/oblique/StapleNoise.lean).
Searched earlier work on pinned planes, Poincaré inequalities
and resampling in the library and attempt logs.

## 17:08 UTC · Exact resampling check

In scratch energy.py (SHA-256
4a0e9511a45245a6191e0a5ce9efe43182b5059beb17bbf917b554407633a542)
enumerated binary periodic paths of lengths 7, 8 and 9 with
four transfer matrices and three tests. Used rational conditional
means grouped by full prefixes for p_i and all sites except one
for the cost of updating F. Both inequalities, the two-plane
identity and telescoping passed in 132 cases. No Wilson rate
inferred. Logs energy-preflight.log, energy-lock.log and energy.log
in the log directory. Priority change denied, lock held and
released, peak RSS 21725184.

## 17:10 UTC · Two unconditional Wilson inequalities

[Predict](../lean/oblique/RadiusPredict.lean) proves the prefix
identity and bounds the i-th resampling cost by Q(p_i)−Q(p_{i−1}).
[Sum](../lean/oblique/RadiusSum.lean) sums the costs and projects
F back on a,b to get s p_0 exactly. No small coupling or rate
assumption. Write D_i(g)=Q(g)−Q(P_rest(i) g) and
W_a(g)=Q(g)−Q(P_a g). For arrays v_i reading a,b+i, |v_i|≤1,
i=1,...,s, [Budget](../lean/oblique/RadiusBudget.lean) asks for

    W_a(Σ v_i) ≤ s² (C Σ D_{b+i}(v_i) + δ).

This yields W_a(x) ≤ (1+C) Q(x−y)+δ for |x|≤1 on a,b+s
and any y on a,b. Logs RadiusPredict.p9x0tm0t, RadiusSum.1bv5c93_
and RadiusBudget.tgp2us2e. Earlier drafts RadiusPredict.dnm3u_ax
and RadiusSum.z_68an8q failed on a reserved word, implicit
continuity evidence and unfolding the forecasts. Next derive
a binary decision by rounding. Then bound the actual Wilson
costs from below.

## 17:14 UTC · Finite volume and thresholds

[Round](../lean/oblique/RadiusRound.lean) uses dominated convergence
for squared disagreement. Rounding a continuous pin prediction z
of an approximate bit v at 1/2 costs at most four times the sum
of the approximation error and Q(v−z).
[Convert](../lean/oblique/RadiusConvert.lean) and
[Intervals](../lean/oblique/RadiusIntervals.lean) give Pin with
K=4(1+C) and error τ for any τ>4δ, and product q^m on m strips,
q=1−1/(16(K+1)²). Logs RadiusRound.hmyleddr,
RadiusConvert.yqdodwo9 and RadiusIntervals.5fctikhz.
Drafts RadiusRound.kz0u5m4r, RadiusRound.6wkskzdw and
RadiusIntervals.ibmsvnje failed on a local definition in a
rewrite, positivity of a product and picking the wrong successor.

For any real β put ρ=exp(−160 |β| N³). For v reading a,j, j≠a,
[Refresh](../lean/oblique/RadiusRefresh.lean) and
[Uniform](../lean/oblique/RadiusUniform.lean) give D_j(v)≥ρ W_a(v).
After subtracting the pin mean, project v onto the remaining
planes and call this g. Project g back onto a,j to get h.
The Haar refresh gives Q(h)≤(1−ρ)Q(g). Since the pairing of v
and h equals Q(g), Cauchy gives Q(g)≤(1−ρ)Q(v).
Consequently Budget holds at C=1/(sρ), δ=0. This finite estimate
cannot supply a bounded C for β bounded away from zero as N grows.
Passing logs RadiusRefresh.l3jmj8gr and RadiusUniform.cezq12x_.
An insert rewrite missed a singleton in RadiusRefresh.4_ucrw6c
and field simplification left a zero term in RadiusUniform.wgzano28.
Next give the precise refinement condition and test this price
under the same hypotheses.

## 17:16 UTC · What refinement requires

[Limit](../lean/oblique/RadiusLimit.lean) assumes polynomial
visibility, meaning u(s)≥s^(−d) eventually for some fixed
natural d, and 2s²≤B eventually. For one C≥0 and each η>0,
require arbitrarily fine cutoffs with Budget on the first s
successive strips of width s at a=3 opposite the pin, defect
δ=η u(s). The first strip does the outward work. Use all s for
the return, where 4q^s/u(s) tends to zero. This implies Tests.

[Price](../lean/oblique/RadiusPrice.lean) shows that under matching
and visibility, |β|>1/64000 eventually by the
[small coefficient estimate](../lean/oblique/StapleCollapse.lean).
The explicit C from the Haar argument is then at least N/400,
so that choice escapes every bound. The optimal C is unknown.
[Witness](../lean/oblique/RadiusWitness.lean) proves that given
these theory, room and visibility hypotheses, failure of the gap
would force for every C≥0 some η>0 and at every sufficiently
fine cutoff one strip with bounded tests v_i violating

    W_a(Σ v_i) ≤ s² (C Σ D_{b+i}(v_i) + η u(s)).

Here the v_i read only the pin and a single time plane each.
Logs RadiusLimit.uo26i3a_, RadiusPrice.9z3xuvh8 and
RadiusWitness.uk99gcb4. Removed a colliding variable in
RadiusWitness.73_9r68e. Visibility and the required bounds have
not been established physically.

## 17:18 UTC · Combined build

The first combined build at 4a2e11e6eb0e9ca0390a22706099ec6704eca4e5
failed on three resolutions of off. See log/first-Sweep.txt and
log/first-SweepBatch.log. Qualified Strip.off in Predict, Refresh
and Uniform and rebuilt the affected chain. Passing logs in order,
prefix Radius in log/ below the scratch directory.

    Predict.09qnt7rb Sum.oligl76a Budget.2gj9hvjs Round.t9gchsui
    Convert.utghkd17 Intervals.sd_cv7sl Refresh.mlocwne5
    Uniform.o08f57ei Limit.8zfa8119 Price.nn0jgdwh Witness.8431zi_9

## 17:19 UTC · Avoid paying for the volume of a plane

Pushed 17639394b. Suite log
log/suite-Sweep-6ffa655ec5c887ce8e4bbcb474601373a7fe430f.txt,
SHA-256 4ca192034d5f5c8979f772b6ff08b58d5c98d3591c72737f13ae93f97855652c.
Matched 1203 earlier sources and 3484 reports, 11 new modules,
24 new reports. LeanChecker replay and joint import with 54
signatures passed with the same three axioms.

Try a static test using just the joint law of the pin and
one time plane. Choose separated sites on the plane, one
[calibrated rotation](../lean/oblique/WilsonScreenSix.lean) T_i
per site. Write Δ_i=1−T_i acting on functions and let u_i be
the Wilson adjoint difference applied to an arbitrary continuous
test h_i reading the two planes. Each u_i pairs to zero against
the exterior. For different sites I expect the identity

    ⟨u_i,u_j⟩ = ⟨Δ_j h_i, Δ_i h_j⟩.

This retains the sign and includes zero if earlier h_i omit
later sites. For the diagonal try the full
[density bound](../lean/oblique/WilsonResponseLaw.lean) with
a nonconstant multiplier to get

    Q(u_i) ≤ Q(Δ_i h_i) + 2 Q(T_i h_i).

If both hold, Cauchy will give a lower bound on D_j(v) using
only data in the two-plane marginal. Compare
[the earlier mixed difference](../lean/oblique/WilsonScreenCross.lean)
for accepted jumps and the
[exterior multiplier](../lean/oblique/WilsonResponseMove.lean)
for unaccepted jumps. Here test i can read its own changed site,
and there should be no acceptance factors from the other planes.
Search covered ordered removals, marginal Hessian bounds,
Bochner, prefixes and dual forces. Check the sign, the direction
of T_i in the price and the separation condition independently.

## 17:20 UTC · Tests of separation and rotation direction

Exact rational calculation in rotation.py SHA-256
10c1c279516545a5b0c79973806cbfb8d94f4f323100b9f9acb7a9602900ceba.
Three ternary variables conditionally independent given a hidden
fourth variable. Sixty-six cases passed with 186 positive and
210 negative ordered cross terms. Adding a direct interaction
between sites 1 and 2 broke the mixed identity in 132 ordered
pairs. Keep separation. For a right cyclic shift T on three
points with weights (2,3,3), take h=1 at point 2 indexed from
zero and zero elsewhere. With the sharp density coefficient
3/2, replacing Q(T h) by Q(T⁻¹ h) only in the correction would
require 9/2≤3+1. This is false. Use the forward shift there.
There were 99 failures of that variant in the integer scan.
No Wilson inference from these diagnostics. Numeric preflight
and lock passed, priority change denied, RSS 19169280. Logs
rotation-preflight.log, rotation-lock.log and rotation.log.

## 17:22 UTC · A volume independent Wilson comparison

[Adjoint](../lean/oblique/RadiusAdjoint.lean),
[Mixed](../lean/oblique/RadiusMixed.lean),
[Gram](../lean/oblique/RadiusGram.lean) and
[Response](../lean/oblique/RadiusResponse.lean) prove the formulas
above. In particular the diagonal coefficient two holds for all β
with the angle chosen by Response.choose. With
G=Σ⟨h_i,Δ_i v⟩ and M the sum of the displayed diagonal bounds
and the mixed entries for ordered pairs, at any N≥2,

    0 ≤ M,    G² ≤ M D_j(v),    2G−M ≤ D_j(v).

For v and all h_i on a,j this is purely a two-plane measurement
on the left. The action enters the proof through a second
difference. No factor exponential in the plane volume.
Logs RadiusAdjoint.jxx0zkf7, RadiusMixed.psa07ijh,
RadiusGram.k6qvnnr8 and RadiusResponse._quepxs1. Fixed symmetry
of a negated equality in RadiusGram.oau2kk13.

Next restrict the tests. In the interior, conditioning x on
a,b+i gives a gauge invariant function at the moving plane
even for an arbitrary endpoint question. If b+i is two or
more steps from both ends, gauge transformations at the next
sites should remove its outgoing temporal links. Seek a
static bound on that spatial sector. The fixed rotations
may have blind directions. Check this before relying on them.

## 17:25 UTC · Static tests and gauge symmetry

[Gauge](../lean/oblique/RadiusGauge.lean) verifies the two
symmetries. Gauge changes supported at times j,j+1 fix the
conditional mean p_{j−b} when j≥a+2 and j+2≤b+s. In particular
one can change all the links in direction 2 at j arbitrarily.
Thus the tests v on a,j only need the spatial links at j and
must be gauge invariant there. The shared pin a can still be
read arbitrarily.

[Static](../lean/oblique/RadiusStatic.lean) asks, whenever
|v|≤1 in that sector and W_a(v)>δ, for a trial reading
the same two planes with r_j (W_a(v)−δ) ≤ 2G−M.
[Strength](../lean/oblique/RadiusStrength.lean) shows that if
C Σ r_j ≥ 1 with nonnegative rates over interior times
b<j≤b+s−2 (zero skips that time), this implies the
width-s comparison with coefficient 1+C and defect δ.
The proof uses monotonicity W_a(p_i)≥W_a(p_0), followed
by the resampling telescope. No three-plane law in this
hypothesis, and only one common pin. Logs RadiusGauge.9b68e9m3,
RadiusStatic.0kb4wilt and RadiusStrength.8llli5gj.
Qualified two ambiguous names in RadiusStatic.z3xq_p5p.

## 17:27 UTC · Physical consequence and an unconditional subproblem

[Return](../lean/oblique/RadiusReturn.lean) and
[Spectrum](../lean/oblique/RadiusSpectrum.lean) passed,
RadiusReturn.zxxn0as_ and RadiusSpectrum.fqhzmif1. It suffices
to find C≥0 such that for each ε>0, arbitrarily fine cutoffs
admit m≥1 consecutive strips with the above supply, 2ms≤B and

    1024δ + 4q^m < ε u(s),    q=1−1/(16(4(C+1)+1)²).

This gives the measured edge and, under the full theory
assumptions there, the gap. No separate signal bound if this
relative estimate is proved. I have no proof of it for general
spatial Wilson tests.

Next consider v=f_p+g_p for each of many separated sites p
where T_p and its inverse sum to 2x times the identity on f_p,
and g_p is independent of the p links. This includes offsets
outside each changed site. For each pair assume only that
one of the active pieces omits the other site. Use h_p=Δ_p v.
The mixed entries should vanish. The rotation recurrence
might keep the cost comparable to the sum of the squared
first differences, without any volume factor. Check both
signs before choosing the moves.

## 17:30 UTC · Polynomial loss for many active sites

[Rotation](../lean/oblique/RadiusRotation.lean) through
[Modes](../lean/oblique/RadiusModes.lean) give a case of the
static test. At each separated p on the plane j let v=F_p+g_p
where g_p ignores the links at p, and
(T_p+T_p⁻¹)F_p=2x F_p for one chosen quaternion direction,
x=1−1/(1+640|β|). For each pair require one of the active
functions F_p to omit the other site. The result is

    (Σ Q(F_p)) / (24 (1+640|β|)²) ≤ 2G−M ≤ D_j(v).

There is no volume factor. Select the sign maximizing
K_p=Q(Δ_p F_p). Then K_p≥(1−x)²Q(F_p). Because
T Δ F=2x Δ F+(1−T⁻¹)F, the cost of Δ F is at most
24 K_p. Take h_p=Δ_p v/24 and use the vanishing mixed terms.
This addresses a restricted class. General gauge invariant
functions need not have those rotation or support properties.

Logs RadiusRotation.hf9zzywx, RadiusSigns.yiaxn4e2,
RadiusSparse.ax4d24rp and RadiusModes.z7wuo0s5. Fixed order
of the parallelogram identity and an unused instance in
RadiusRotation.rlmra231. RadiusModes.rlah1bq4 needed an explicit
rotated value. Removed the linter warning in RadiusModes.rho6o3x7.
Next check stability in mean square and test the sector limits.

## 17:31 UTC · Approximation

[Stable](../lean/oblique/RadiusStable.lean) shows that a trial
for u can be used on v by halving all its multipliers. The
resulting 2G−M is at least half the earlier lower bound minus
Q(u−v). The Wilson cost majorizes the squared norm of the
adjoint sum, so completing the square pays for the error.
Log RadiusStable.x886bqod.

Next remove the rotation law for a different lower bound.
Order separated sites, and allow each multiplier to depend on
its own link and any earlier sites, as well as the pin.
The signed mixed entries then drop out. Can the sum of squares
of conditional mean absolute responses be bounded by a constant
times D_j(v), independent of the order, β and N? Test both
the conditioning and its omission on product measures.

## 17:32 UTC · Order matters

Checks in prefix.py SHA-256
a03633201ec2f5423753522aa85e0049c16f8c5f6d6f509f6883fbe9e5884a1a
on six-state rings with x=1/2, three coordinates independent
given a hidden binary variable, all rational. Four mode bounds,
12 approximation bounds and 72 ordered tests of the squared
mean absolute conditional changes passed. On three independent
fair bits the sign of parity has variance 1. Omitting conditioning
would give 3·2²≤6·1 for the three flips, which fails. Thus
cannot use such an argument for general product measures.
Preflight passed. Priority change denied and peak RSS 20086784.
Logs prefix-preflight.log, prefix-lock.log and prefix.log.

Stronger version to test in Lean. Condition Δ_i v on A_i (the
prefix including i), take its absolute value and then the
conditional mean e_i on B_i (the prefix without i). Try
Σ Q(e_i) ≤ 6 D_j(v). This retains contributions localized to
rare earlier values. Use a continuous approximation to the sign
multiplied by e_i/6.

## 17:34 UTC · Ordered bound for arbitrary observables

[Envelope](../lean/oblique/RadiusEnvelope.lean),
[Readout](../lean/oblique/RadiusReadout.lean) and
[Ordered](../lean/oblique/RadiusOrdered.lean) prove, with no
rotation law for v and no small coupling assumption,

    Σ Q(P_{B_i} |P_{A_i} Δ_i v|) ≤ 6 D_j(v).

Take B_i⊆A_i omitting site i. For each pair, at least one
A_i must omit the other site. In particular the tests may
include the pin and successive prefixes of the plane. The
sites are separated as in Gram. With e_i the expression
inside Q and y_i=P_{A_i} Δ_i v, take
h_i=e_i y_i/(6(|y_i|+ε)). Then |h_i|≤e_i/6, with the same
bound after T_i because e_i omits i. The diagonal is at most
Q(e_i)/6. Summing first and sending the error to zero proves
the claim, with no bound on the number of sites.

Logs RadiusEnvelope.8ejbb93o, RadiusReadout.6wixwjm8 and
RadiusOrdered.vphnrwn1. Removed an unused binder warning in
RadiusEnvelope.kpcw9yji. Next seek necessary properties of a
hypothetical failure, including how many time planes would
have to retain information and the size of their signal.

## 17:37 UTC · Coherent forecasts

Pushed e05414a99. log/suite-Spatial-4ed64e659214882f9e772c361d8072d07f8bafbf.txt,
SHA-256 131c80642a4f7f8e5cbc51d59dbbed6c0d9862dddc903dfc90bc2e4ebd7bad9a.
Matched 1214 earlier sources and 3508 reports. The 17 new
modules gave 50 reports. LeanChecker replay and joint import
with 104 signatures passed with the same three axioms.

Use failure of the estimate for bounded functions on the two
ends of one strip. This is stronger information than failure
of the static tests separately on the moving planes. If the
physical gap fails under the earlier hypotheses, try to find a
single question x with nearly the same answer on every plane
of a strip, with variance over the pin above a fixed fraction
of u(s). The total squared loss over the strip should be
arbitrarily small relative to that variance. Then many interior
planes simultaneously have gauge invariant forecasts with small
actual resampling errors, which also makes all of the ordered
and mode tests small. Keep track of which constants can depend
on the chosen relative error.

## 17:39 UTC · One common question

[Slow](../lean/oblique/RadiusSlow.lean) and
[Signal](../lean/oblique/RadiusSignal.lean) passed, logs
RadiusSlow.7rl8_33g and RadiusSignal.zmdu45kw.
Failure of Estimate with K=C+1 yields |f|≤1 on a,b+s.
With p_i=P_{a,b+i} f, W=W_a(p_0) and L=Q(f)−Q(p_0),

    C L + δ < W,    L=Σ Q(p_{i+1}−p_i),
    Q(f−p_i)≤L,      W≤W_a(p_i).

These are predictions for a common endpoint function of the
Wilson field. The function need not equal the clover insertion.
Each step also bounds the full cost of resampling its new plane.
Count the steps smaller than 2(W−δ)/(C s) and exclude the last
two to retain the gauge symmetry.

## 17:40 UTC · A count and a sharper target

[Count](../lean/oblique/RadiusCount.lean) proves at least
(s−3)/2 interior predictions are Quiet. On each such plane j,

    δ<W_a(v),   D_j(v)<2(W_a(v)−δ)/(C s).

[Detect](../lean/oblique/RadiusDetect.lean) then bounds the
signed trials, ordered sums and mode approximations for each
of those very same v. Logs RadiusCount.mwgnbdjd and
RadiusDetect.19_nmt07.

It should cost only logarithmically many exceptional strips.
For any m consecutive strips fitting in the arc, form the chain
that skips a strip whenever it has a Slow witness. If k strips
lack such a witness then the product is q^k and any one of
them works for the outward direction. Thus a gapless theory
should force η u(s) ≤ 4 q^k for fixed η>0 eventually at every m,
without assuming visibility or quadratic room. At polynomial
visibility this would leave only O(log s) exceptions.

## 17:42 UTC · Necessary pattern for gaplessness

[Skip](../lean/oblique/RadiusSkip.lean),
[Threshold](../lean/oblique/RadiusThreshold.lean),
[Scarcity](../lean/oblique/RadiusScarcity.lean),
[Exceptions](../lean/oblique/RadiusExceptions.lean) and
[Obstruction](../lean/oblique/RadiusObstruction.lean) passed.
Fix C>0. Under all the theory hypotheses of RadiusGap,
if E has no spectral gap there exists η>0 such that eventually
for every m with 2ms≤B, with B=L.B(n)+1,

    η u(s) ≤ 4 q^k,     q=rateAt C.

Here k counts the strips with no Slow endpoint at defect
δ=η u(s), among the m consecutive width-s strips beginning at
3+B with pin 3. No visibility assumption in that statement.
Indeed each successful strip contributes q to the return product,
any one gives the outward comparison and if the displayed
inequality fails then k>0 since η can be chosen ≤1. The tolerance
5δ in Cuts gives the control test with ε=2048η.

Under polynomial visibility with power d, all except at most

    (log(4/η)+d log s)/(−log q)

of those m strips therefore have a Slow endpoint and many Quiet
forecasts. This is meaningful when m is large enough compared
with log s. No assertion here that meshes grow that fast. The
question can differ between strips. The parameter η can shrink
as C increases. No conclusion that these functions are an
eigenmode of a continuum Hamiltonian.

Logs RadiusSkip.86c8_l1r, RadiusThreshold.h54cjrc1,
RadiusScarcity.uvy_2o4j, RadiusExceptions.p08vq2mm and
RadiusObstruction.wp172q5m. Fixed a let binding and the classical
filter instance in RadiusScarcity.h2tdt27l and
RadiusExceptions.2xzx4euj respectively. Next look for Wilson
input on the new obstruction, including whether the fixed
rotations can detect general spatial functions.

## 17:44 UTC · Full squared changes and rare sets

Pushed baaeaf9ef. log/suite-Obstacles-52e9bedef106052f352dd2398f0acef3e7eadeb5.txt,
SHA-256 a7fa3ca321b66a7aa34c6f97dbd714e3ae44c05e8dae603c25834038b2017ee2.
Matched 1231 earlier sources and 3558 reports, nine new modules
and 20 new reports. LeanChecker replay and joint import with
124 signatures passed with the same three axioms.

Try to avoid loss of rare events from the conditional L¹ test.
For ordered A_i let g_i=P_{A_i} Δ_i v and let
ρ_i=P_{A_i} [w(T_i⁻¹ U)/w(U)]. Try the trial
h_i=g_i/(4(1+ρ_i)). Its diagonal costs at most
4∫(1+ρ_i) h_i². This suggests

    Σ ∫ g_i²/(1+ρ_i) ≤ 4 D_j(v).

Can the tail price of dropping the denominator be made smaller
than any required negative power of the step, for a polynomial
number of tested sites? The Wilson bound on second differences
of log w is uniform at the chosen angle. Try to bound the kth
moment of each ratio by exp(k(k−1)/2) using rotations k steps
apart. This would handle unbounded orders of interaction and
arbitrary coupling. Exact generation by conjugate rotations
would still be separate from a bound on the variance they see.

## 17:46 UTC · Power moments

[Tails](../lean/oblique/RadiusTails.lean) verifies a short
recurrence. With z=w(T⁻¹ U)/w(U) and N≥2, z(T U)≤3z(U).
Then ∫z^(k+1)=∫(z∘T)^k≤3^k∫z^k. Thus ∫z^k≤3^(k(k−1)/2)
at any β. Logs RadiusTails.7dxpcmlc, after exposing the
integral in RadiusTails.4fgrwmf0. Use this slightly larger
base for simplicity.

## 17:47 UTC · Weighted estimate and a counterexample

[Tilt](../lean/oblique/RadiusTilt.lean),
[Weight](../lean/oblique/RadiusWeight.lean) and
[Weighted](../lean/oblique/RadiusWeighted.lean) passed,
RadiusTilt.30k2u6e9, RadiusWeight.983kw_vd and
RadiusWeighted.o6ixtucv. Used the projection identity directly
after a failed rewrite in RadiusTilt.otzw6a6f.
For y_i=g_i/(1+ρ_i), the gain per site is

    ∫g_i²/(1+ρ_i)=Q(y_i)+Q(T_i y_i).

The cost is at most four times this, so the sum is at most
4 D_j(v). The tests may include the pin. The coefficient is
independent of β and the number of separated sites.

Independent finite distribution checks in weighted.py
SHA-256 fd7e03bd97f6b9a12d07d32cd228a212849b6b7cc7f45fd3c395865974cd1141.
36 prefix cases with five states per site and a shared binary
hidden variable. The weighted and proposed tail bounds held.
The unrestricted unweighted analogue fails with just the
second difference hypothesis. On the ring −L,…,L with weights
2^(−x(x+1)/2) and T(x)=x+1, take v the indicator at L. Then
Q(v−Tv)/Var(v)>2^L, while z(Tx)≤3z(x) still holds. Checked
L=4,8,16,24 and moments through order eight. The example
uses a different law from the Wilson measure.
Preflight passed, priority change denied, peak RSS 16072704.
Logs weighted-preflight.log, weighted-lock.log and weighted.log.

## 17:48 UTC · Unweighted sums

[Clip](../lean/oblique/RadiusClip.lean) and
[Square](../lean/oblique/RadiusSquare.lean) passed. For all
|v|≤1, R>0 and integer k≥0, with n tested sites,

    Σ Q(g_i) ≤ 4(1+R) D_j(v) + 4n·3^(k(k+1)/2)/R^k.

Write g_i²=(1+ρ_i)y_i g_i, use the projection identity to
replace ρ_i by z_i in the integral and use 0≤y_i g_i≤4.
Logs RadiusClip.jpz01xnr and RadiusSquare.o1tw5yo_, after
expanding pointwise addition in RadiusClip.ttuhx4ze.

Another way to drop the denominator should work even for
unbounded input, with no additive error. For a rotation
repeated m times, the total action change is still at most
160 as it only changes one site. Test whether iterating the
ratio bound gives z^m≤3^(m(m−1)/2) exp(160|β|). That would
cost exp(O(√|β|)) with unrestricted number of sites.

## 17:50 UTC · A bound for all sites

[Slope](../lean/oblique/RadiusSlope.lean) through
[Direct](../lean/oblique/RadiusDirect.lean) passed. Write a_k
for the log weight after k inverse rotations. Its second
difference is at least −1. Then a_k−a_0 ≥ k x−k(k−1)/2
with x=a_1−a_0, and a_k−a_0≤160|β| since only one site changed.
Take k=⌈x⌉ for x>0. Thus z≤exp(√(320|β|)), yielding

    Σ Q(g_i) ≤ 4(1+exp(√(320|β|))) D_j(v).

There is no cardinality or sup norm factor here. For example
if |β|≤C log s then the coefficient is eventually smaller
than any fixed positive power of s, by squaring the inequality
between the exponents. No logarithmic growth law assumed of
the actual mesh. The same estimate multiplied by
2(W_a(v)−δ)/(Cs) is a strict upper bound for Quiet predictions
with that step threshold. Logs RadiusSlope._cm1ozca,
RadiusOrbit.h2n21b28 and RadiusDirect.jtf94pc4. Fixed
tokenization and inverse cancellation in RadiusOrbit.9tpbmvf6.

Next test for exact blindness. A face with one temporal leg
moves a single spatial link as far as a spatial observable is
concerned. Gauge invariance permits conjugating the other move
by arbitrary SU(2) elements. This suggests that even when the
six fixed rotations alone generate a finite subgroup there
are no exactly blind modes with positive spread. A qualitative
answer would leave the quantitative rate open.

## 17:51 UTC · Conjugacy

Pushed 03956b6af. log/suite-Densities-1a94d416920930eb4b97b958bdf47642597b111e.txt,
SHA-256 78f66102630b3e9511574e5e1501a9699ec5f9f157ea51fa8f0b532134793b65.
Matched 1240 earlier sources and 3578 reports. Nine new modules
and 28 new reports. LeanChecker replay and joint import with
152 signatures passed with the same three axioms.

If s,t in SU(2) have equal real trace, then s−t⁻¹ intertwines
them. Either this matrix vanishes or it can be normalized to
an SU(2) conjugator. From the class with normalized trace
x<1, products of two elements should cover all traces from
2x²−1 to 1. Iterate until this contains zero, then one more
product covers everything. This would handle the exceptional
angles in the same argument.

## 17:53 UTC · Trace classes

[Matrix](../lean/oblique/RadiusMatrix.lean),
[Conjugate](../lean/oblique/RadiusConjugate.lean) and
[Class](../lean/oblique/RadiusClass.lean) prove the
intertwiner and trace interval claims, including x=0.
Logs RadiusMatrix.qzb7rpe8, RadiusConjugate.5ca4dyla,
RadiusClass.wjnx91s7. Earlier logs RadiusMatrix.pkl7quqt,
RadiusConjugate.vnl23e_7, RadiusClass.yi_xcek9 for a determinant
coercion, a linter warning and a namespace ambiguity.

For a word with 2^n letters try the lower endpoint
max(0,(1−z)/(1+z)) with z=4^n(1−x)/(1+x). If this is
reachable, a single extra doubling covers SU(2) once
4^n≥2(1+640|β|). This would let us keep the word length
of order √(1+|β|).

## 17:55 UTC · A length bound and the variance target

[Double](../lean/oblique/RadiusDouble.lean) and
[Generate](../lean/oblique/RadiusGenerate.lean) give a common
word length l with l²<32(1+640|β|) for every element. Logs
RadiusDouble.6ncoyae_ and RadiusGenerate.8n083qv4. Fixed a
division rewrite from RadiusGenerate.oxqnz4y_.

Target a rate for Strength at every finite β, independent of
the observable. For a deterministic translation of a single
spatial link write its cost as Q(v−v∘T). Gauge invariance
should make the cost constant on conjugacy classes. For a
translation supported on a set of k sites a bound on the
intermediate Wilson density of exp(160k|β|) should be paid
only once, by applying the whole argument with a common
arbitrary starting translation. This yields a test for small
supports as well as an expensive rate on a full plane.

## 17:58 UTC · Single link reduction

[Link](../lean/oblique/RadiusLink.lean),
[Single](../lean/oblique/RadiusSingle.lean) and
[Offer](../lean/oblique/RadiusOffer.lean) give a two-plane
trial for each link translation of the prescribed trace.
Its score 2G−M is at least the squared change divided by
4(1+exp(√(320|β|))). A gauge transformation conjugates the
rotation, and the two possible signs cover the inverse.
This uses the spatial and gauge hypotheses on v.
Logs RadiusLink.9z3nodos, RadiusSingle.rj84kvvi and
RadiusOffer.be_yxff0. Earlier logs RadiusLink.ynxnqggs,
RadiusLink.h0mr17xn, RadiusLink.oyoqwwzo, RadiusSingle.xxxx2kxt,
RadiusSingle.zx7t4pmc and RadiusSingle.5xw0r_te. Resolved
the SU(2) multiplication instances in the site function,
the direction ordering and ambiguity of the turn map.

## 18:00 UTC · One density factor

[Sites](../lean/oblique/RadiusSites.lean),
[Metric](../lean/oblique/RadiusMetric.lean) and
[Path](../lean/oblique/RadiusPath.lean) prove the estimate
for any k sites of the moving plane. Let M bound Q(Δ_i v)
for every calibrated move on that plane. For a deterministic
left translation R on the k sites,

    Q(v−v∘R) ≤ (4k)²·32(1+640|β|)·exp(160k|β|) M.

Use the Wilson norm at the original starting field for every
segment, then bound each by the common translated density
factor and combine by the L² triangle inequality. This handles
all spatial gauge invariant observables with a pin elsewhere.
Logs RadiusSites.nn8gk8u3, RadiusMetric.revlh9zy and
RadiusPath.31fbf34m. Earlier RadiusSites.5gyi0e77,
RadiusSites.tgevfl2y, RadiusMetric.e0d_73gl contain fixes to
the implicit dimensions and the integral and group rewrites.

Next average R against the inverse of an independent Haar field
on the chosen k sites. This should bound variance conditional on
any region containing the pin and the remaining moving sites.

## 18:02 UTC · No exact blindness on the spatial sector

[Mask](../lean/oblique/RadiusMask.lean),
[Jensen](../lean/oblique/RadiusJensen.lean),
[Maximum](../lean/oblique/RadiusMaximum.lean) and
[Separation](../lean/oblique/RadiusSeparation.lean) passed.
Logs RadiusMask.f5cerlig (factored the common mask argument
after RadiusMask.slqfg8lt), RadiusJensen.bhn7gj3j,
RadiusMaximum.qi_x1ukg, RadiusSeparation.gk44y2nq.

At N≥2, a≠j and any real β, every spatial gauge invariant
test v on the two planes admits a trial on those planes with

    W_a(v) ≤ K(k) (2G−M),
    K(k) = [4(k+1)]²·32(1+640|β|)·exp(160k|β|)·4(1+exp(√(320|β|))).

Take k the full number of sites on j, or any subset there whose
Haar average of v depends only on the pin. Thus Strength holds
unconditionally with the reciprocal full-plane price and any
nonnegative defect. Select the largest response over a finite
set of rotations, then average the deterministic translation
estimate on the chosen sites by Jensen. The same trial works
for all subsets in the average estimate of Maximum.

Next apply this to the mandatory slow forecasts, including
approximation by functions of small subsets. Also check the
size of the proved rate against the required sum on a strip.

## 18:05 UTC · Approximation and quantitative shortfall

[Locality](../lean/oblique/RadiusLocality.lean) and
[Spread](../lean/oblique/RadiusSpread.lean) give for u using
the pin and any k sites on j,

    W_a(v) ≤ 2 K(k) D_j(v) + 2 exp(160k|β|) Q(v−u).

Thus a Quiet forecast at rate r and nonnegative defect
satisfies W_a(v)<4 exp(160k|β|) Q(v−u) if 4K(k)r≤1.
For the many forecasts at rate 2/(Cs), this requires
8K(k)≤Cs. It can be vacuous for k≥1. Used the same
Jensen lemma for the two averages. Final logs
RadiusJensen.gd6enwfo, RadiusMaximum.yv60o3p1,
RadiusSeparation.0gzqvuij, RadiusLocality.n_q_9o5v and
RadiusSpread.3zqjs9rg. First version before factoring the
average bound in RadiusLocality.w40kv8q_.

[Shortfall](../lean/oblique/RadiusShortfall.lean) proves the
full-plane rate 1/K(N³) is at most 1/N⁶. For any 0≤C<N
and s≤N even assigning that amount on every one of s
planes gives C Σ r_i < 1. The proved rate fails the
sufficient criterion on expanding meshes even before
counting the exponential. This leaves open whether the
optimal rate suffices. Log RadiusShortfall.6c1lpt2_,
after unfolding the plane and adding positivity of N
in RadiusShortfall.sfgp76_n.

## 18:06 UTC · A direct test on the clover

Pushed 00074dc84. log/suite-Coverage-a502159dcaad6ab8b43359ccbc0388c00eb11923.txt,
SHA-256 c4dbffadcdd490ff42710922f3e0ce4c256765fe0f264ebe4a971cc15ddde1f9.
Matched 1249 earlier sources and 3606 reports. The 18 new
modules gave 56 reports. LeanChecker replay and joint import
with 208 signatures passed with the same three axioms.

A different attack on the actual prediction. If gaplessness
forces a fixed physical window with u(t+s) close to u(t)
and well above u(a) at a much later lag, split on whether
the single-plane prediction at t+s already accounts for most
of u(t+s). If it does, all predictions on {t+i,B+t} should
lose very little as i varies from 0 to s. Otherwise

    W(d) = Q(P_{t+s,B+t+s+d} f) − Q(P_{t+s} f)

starts above a fixed fraction of u(s), increases, and ends
at most 4. Therefore it can grow by a fixed factor only
logarithmically many times. Elsewhere the total resampling loss
should be small relative to W on the actual clover predictions.
Use the clock of the same lattice and keep all torus paths.
This may narrow the unresolved estimate to one operator
instead of a supremum over arbitrary questions.

## 18:10 UTC · Fixing the moving step

[Drop](../lean/oblique/RadiusDrop.lean) passed in RadiusDrop.o93a0k5w.
The existing ArmPhysicalScale.spectral_of_eleven and ArmLag.relax
would give a gap from OneLag. Negate OneLag. For every fixed
0<q<1, at every sufficiently late fixed dyadic index j and
then on all sufficiently fine meshes,

    lag(1) < R(j)^10 lag(2^j),    q lag(2^j−1) < lag(2^j).

A single failure of the strict ratio would propagate all the
way back to 1 by Probe.chain. Strip.late rules that out.
This fixes the time r=2^j s in advance. No subsequence chosen
after measuring the clover is necessary. The radial estimate
in WilsonShearUltraviolet also gives a fixed pin control
at 2r since 20 V(2R) ≤ V(R) for the continuum law.

## 18:12 UTC · Normalization and resampling

[Clock](../lean/oblique/RadiusClock.lean) gives the identity
lag(k)=(Zβ)²u(ks) at all ticks. The radial estimate gives
4u(2r)<u(r) for each fixed j, r=2^j s, eventually in the
mesh. [Plateau](../lean/oblique/RadiusPlateau.lean) combines
these with u(r)>u(s)/R(j)^10 and q u(r−s)<u(r).
Logs RadiusClock.2zg0yfan and RadiusPlateau.3092i4h5
after normalizing the successor in RadiusPlateau.606qi_ju.
[Peel](../lean/oblique/RadiusPeel.lean) bounds the resampling
cost at a deleted wall by the loss of the two-plane reading
on any subinterval omitting that wall. Use the tower identity
through the complement of the deleted wall, then screening
through the original pair. Log RadiusPeel.azfvrfay.

## 18:12 UTC · Forward direction and a stronger return target

[Ends](../lean/oblique/RadiusEnds.lean) in RadiusEnds.rm369nxm
and [Near](../lean/oblique/RadiusNear.lean) in RadiusNear.u1z4arw5.
Write ε=1−q≤1/8 and δ=u(s)/R(j)^10. If
u(r)−Q(P_r f)≤εu(r−s), the sum of the s costs on
{r−s+i,y} is less than 4ε times every variance over the
pin y for 2r≤y≤B+r−s. Each variance exceeds εδ.

For the other case use D_i/W_i ≤ 1−W_{i−1}/W_i
≤ log W_i − log W_{i−1}. This would control the full
sum of relative costs along the entire return path,
without choosing strips, a growth threshold or a
polynomial lower bound on the bare signal.

## 18:14 UTC · Actual clover and the whole path

[Relative](../lean/oblique/RadiusRelative.lean) in RadiusRelative.8aelt5br,
[Length](../lean/oblique/RadiusLength.lean) in RadiusLength.rmszqc28,
[mass-gap obstruction](../lean/oblique/RadiusFork.lean) in
RadiusFork.doxltc81. Fixed a missing subtraction lemma, a shadowed
binder and an implicit real parameter after RadiusLength.8sr6m0pt,
RadiusFork.e7_j005j and RadiusFork.1av7h0sy.

Under the matched theory hypotheses, failure of SpectralGap gives
for every 0<ε≤1/8, every sufficiently late fixed j and every
sufficiently fine mesh the following disjunction. Put δ=εu(s)/R(j)^10.

- Every 2r≤y≤B+r−s gives ∑ D/W < 4ε on the s steps ending
  at r with y pinned.
- With r pinned, every prefix on B+r through N−3 gives
  ∑ D/W < log(4/δ).

Here W is the predicted variance remaining over the pin at
the moving endpoint in that summand. It exceeds δ on the
entire selected path. All D and W refer to predictions of
the original clover. The obstruction still requires a
dynamical estimate to rule out both alternatives.

Next check both branches with exact finite transfer kernels.
In particular a skew mark that kills the stationary vector
can leave almost all the signal hidden from either single
plane. Test this before trying to remove the return.

## 18:16 UTC · Independent finite conditional sums

Scratch clover.py SHA-256
ee16d99c0f333654605dd8b737ba7fa97fa4670cc519e999efe5b0d81af1a357,
logs clover-preflight.log, clover-lock.log and clover.log.
Preflight passed with ulimit unavailable and no named model test.
nice denied, process monitored peak RSS 23576576 bytes, lock released.
Integer matrix with rows (99,3,1), (3,99,1), (1,1,101),
N=320, s=1, r=32, ε=1/8. Insert the skew matrix W
in place of two transfers, i.e. a bounded mark W_ij/(T²)_ij.
Use upper triangular entries (0,1,1) or (1,−1,1).
Form conditional means by matrix products. Compute D directly
using two independent draws between immediate neighbors,
summing over the neighbors and pin. Exact Fraction checks of
128 forward and 125 return costs for each mark, including the
stepwise bound by 1−W_previous/W_current in the return case.

Both marks meet the inequalities of Flat. Q(P_r f)/u(r)
rounded to six significant figures is 0.995435 for the first
and 0.0000389803 for the second, whose matrix kills the
constant vector. A one-plane lower bound of 1/2 would fail
already for a positive definite reversible transfer matrix.
This is a finite diagnostic, outside the Wilson theory. It
does not establish the asymptotic occurrence of either case.

## 18:18 UTC · Remove the arithmetic assumption

Pushed bc0fe2b94. log/suite-Clover-501e1d084499847ea974134b36ed8bd4d41c34d3.txt
SHA-256 09a777ecc96ebe26beb1d459d672f69cd4bcb99cc59a7a3eda5c90dcaced9d02.
Nine additional sources, 19 reports, 1276 and 3681 cumulative.
Kernel replay and joint import of 86 modules with 227 signatures passed.

The Aligned hypothesis used by Recovery.dyadic ties integer
lattice ticks to exact multiples of the unit lag. Mesh.scale
only provides convergence. Look at RecoveryOrder.short. Its
degree is at most 2kR³ for fixed additional time k. Thus on
grid j+1 only indices 32i for i≤2kR(j)³ should be needed.
They lie within the available width for 2k≤R(j). Index 32i
has the desired physical time on grid j, with even lattice
offset even for an odd clock. The skipped entries include
all odd samples. Positivity can be applied with increment
16 times the finer clock. Need to control the difference
of the resulting long lag from the desired one. Try convexity
of the even Wilson correlations to show that two heights that
converge to the same physical time above 1 have a difference
negligible relative to the unit signal. Target the full gap
implication without Aligned from sparse trimmed short tables.

## 18:20 UTC · A relative modulus independent of the rate of refinement

[Modulus](../lean/oblique/RadiusModulus.lean),
[Locate](../lean/oblique/RadiusLocate.lean) and
[Retiming](../lean/oblique/RadiusRetiming.lean). For any block
symmetric in its time indices let f(a) be the pair at lag 2a.
For s≤a≤b within the box and s+2^m(b−a)≤b,

    2^m (f(a)−f(b)) ≤ f(s).

Apply the Gram inequality 2f(a)≤f(2a−b)+f(b) recursively.
If both physical limits are equal and greater than 1 the
arithmetic condition holds eventually for every fixed m.
Hence for positive reference, the normalized difference
goes to zero with no convergence rate. Fitting a+b in the
box is needed for monotonicity and follows from the
physical limit of the sum. Logs RadiusModulus.mx_7__73,
RadiusLocate.87qegckg, RadiusRetiming.zjcbnn3q after
unfolding the height and associating the product in
RadiusModulus.ixwz8l52, then adding the sum condition
after RadiusRetiming.zf3mrj5j.

## 18:22 UTC · Thinning the observations

[Thin](../lean/oblique/RadiusThin.lean) defines Thin and
proves it follows from Tables. At every fixed integer k≥1,
for arbitrarily large j, use just i=0,…,2kR(j)³ at
lag 2s+2il with 2al→tick(j), total extra physical span
k/R(j)². Neither l nor the normalization has to agree
between orders. For Tables use l=16 times the tick on
grid j+1. [Trim](../lean/oblique/RadiusTrim.lean)
recovers the normalized second difference and the full
polynomial from this prefix. Logs RadiusThin.n13oj3uy
and initial elaboration RadiusSparse.ym4fshgi after resolving width and time
in RadiusThin.90j_hrkc.

## 18:26 UTC · Import failure and recovery

I used the existing name RadiusSparse for the new prefix proof
in the worktree. It elaborated with the earlier compiled
dependencies but created a cycle through RadiusModes on the
next import. Interrupted the blocked builds RadiusReach.8g38cssd
and RadiusReach.6kqb2pof and probes TrialReach.1zun74gz,
ProbeReach.5myqv7cf and Sanity.ml8e9d0j. The process and
load queries via ps and sysctl and direct SIGTERM were denied.
Open file inspection and the session interrupt worked.
Restored RadiusSparse.lean byte for byte from the index.
The new proof now uses RadiusTrim. No published code affected.
Checked all 93 Radius imports by topological sort. New module
creation now refuses existing filenames. Rebuilding the replaced
object and rechecking the new proof with its distinct name.

## 18:28 UTC · Recovery and physical test with a freely rounded clock

Logs RadiusSparse.9dgkcdqv for the restored file and
RadiusTrim.ormc2ze9 for the new one. [Reach](../lean/oblique/RadiusReach.lean)
gives the finite inequality at s+2R(j)^5 k l. The reading
at twice the additional offset is bounded by the unit
reading using reversal. [Recover](../lean/oblique/RadiusRecover.lean)
proves convergence at every fixed positive integer on the
original clock. Choose cost J, then the grid j, then the
mesh. Retiming absorbs the displacement. Logs RadiusReach.4ssvjryt
and RadiusRecover.njqf_upq after supplying positivity of J and R(j)
in RadiusRecover.vww9mh3b.

[Passage](../lean/oblique/RadiusPassage.lean) in RadiusPassage.l_tb9f67
and [Physical](../lean/oblique/RadiusPhysical.lean) in RadiusPhysical.x0jf8qt9.
Under the same Wightman, nontriviality, short distance,
translation, rotation and heat comparison hypotheses and any
symmetric block with Thin, Occasional at any 1≤r≤D+6 implies
the physical gap. With support of the measured law in the
physical spectrum the converse holds. No clock alignment or
full short grid is used. This does not supply Thin, construct
the field theory or prove Occasional for Wilson.

## 18:30 UTC · From integrated time samples to a physical test

Thin still asks for pointwise lattice readings at the selected
times. Investigate a different hypothesis on the single clover.
For every small interval inside an arbitrarily narrow band
around time one, suppose one positive time average inside the
interval has a scaled limit between the endpoint heat values.
Use consecutive lags with half weights at the endpoints.
At start 2a with 2m increments this sum can group into

    C(2t) + 2C(2t+1) + C(2t+2),   a≤t<a+m.

These are exactly the even pairs of the time-symmetric
block with two identical time labels. They are monotone via
reflection positivity despite the odd terms in the measurement.
Try a squeeze between two fixed physical windows. Then Thin
for this block should follow. This would use neither exact
pointwise matching nor any assumption ruling out negative
one-step transfer modes. It would concern the two-label block.
Do not infer pointwise matching of the raw clover by this method.

## 18:31 UTC · Combined width collision

The first combined check hit an ambiguity of width with
Wave.width, recorded in log/Drift-width.log and
log/suite-Drift-35c18c3f96ee0da98227dc5e798b08c544b05443.txt.
Qualified LocalTime.width. New logs RadiusThin.82jfzu5j,
RadiusTrim._6muk59a, RadiusReach.m267geet, RadiusRecover.iczs2z56,
RadiusPassage.rtoi70u6 and RadiusPhysical.gch18bzm.

## 18:32 UTC · Consecutive raw time samples

Pushed d08ce13b5. log/suite-Drift-26f8c250fbbf963e579bef7eee6deaffff2a88ee.txt
SHA-256 b820556c2fedb77a0996abf1ed9c1d24f5e6863446b59d3c99a91ff1a4648d96.
Nine new modules, 27 reports. Replay and import of all 95
Radius modules with 254 signatures passed on 1285 sources
and 3708 cumulative reports.

[Twin](../lean/oblique/RadiusTwin.lean) groups the raw
trapezoidal mean into an ordinary mean of reflected pairs
divided by 4. The two copies have no Z or β multiplier.
[Trap](../lean/oblique/RadiusTrap.lean) brackets this by
the two enclosing readings of that block. Continuity of
the hypothesized continuum signal follows from convexity
using FaceRay.support at zero. Logs RadiusTwin.g3jk7c6r and
RadiusTrap.1i1zqf0p after fixing two stale names in
RadiusTwin._66tf95y.

## 18:34 UTC · Local averages imply Thin for the two-slice block

[Enclose](../lean/oblique/RadiusEnclose.lean),
[Squeeze](../lean/oblique/RadiusSqueeze.lean),
[Band](../lean/oblique/RadiusBand.lean).
Actually no limit is needed for an individual trapezoid.
Take one nonnegative scale w_n for all raw clover pairs.
For any x<y in a fixed positive open band containing 1
and any ε>0, eventually in n allow a window inside (x,y)
with w_n times its trapezoidal mean strictly between
V(y)−ε and V(x)+ε, in continuum notation. Two disjoint
such windows give convergence at each prescribed interior
time for the two-slice block at scale w_n/4. Thin follows
because its required upper times approach 1. Logs
RadiusEnclose.onftzwp4, RadiusSqueeze.3f7el1in,
RadiusBand.dde6fu4w. RadiusEnclose.9i9b7v4g needed a
multiline tactic indentation fix.

Next take a whole dyadic interval from r through 2r, and
the reference interval from s through 2s in the same units.
Can the long-time test use their two raw averages directly,
including a converse under spectral support?

## 18:39 UTC · Interval test with matching on an open band

[Octave](../lean/oblique/RadiusOctave.lean) bounds the change in
the price from j to j+1 by 1024 for r≥1. The raw mean is
bracketed by a quarter of the two-slice readings at the two
endpoints. [Interval](../lean/oblique/RadiusInterval.lean)
uses the later endpoint for sufficiency and the earlier for
necessity. [Averages](../lean/oblique/RadiusAverages.lean) gives
the physical criterion. Under Local and the listed continuum
inputs, if r is between 1 and D+6 it suffices that for some C>0,
arbitrarily late dyadic intervals on arbitrarily fine lattices
have mean at most C times the reference mean divided by
4^⌊j/r⌋ 2^(8j). With spectral support this is necessary.
The edge, matching and common theory remain open. Logs
RadiusOctave.nhodu12l after Nat.succ_mul in RadiusOctave.0vlkfr_v,
RadiusInterval.70yinlnw and RadiusAverages.pdoh8tys.

Independent finite diagnostic interval.py SHA-256
914c551807a6f35fcf0b51392a56ad240e03331c3170a914e6108fbdb610bc0e.
Log interval.log. Exact rationals for T with diagonal d, off
diagonal e and insertion W=(T²)₀₁ times the skew unit on two
states. For (d,e) in (101,1), (1,101), (2,1), (1,1), N=80,128,192,
per matrix 391 direct traces −Tr(W T^(k−2) W T^(N−k−2))/Tr(T^N)
agreed with the formula using eigenvalues d±e. All 1359 raw
trapezoids per matrix matched the grouped mean and brackets.
13375 drift comparisons per matrix passed. The memory monitor
passed, the OS denied nice after the preflight allowed it.
For (1,101) the odd reading at 11 is negative and the grouped
reading at 5 divided by the raw one at 10 is about 0.00009624
at N=192. This is a check on the algebra and a warning about
negative modes on general transfers. It gives no Wilson bound.

## 18:40 UTC · Seek link reflection for the Wilson action

Pushed 64be71afe. Combined suite log
suite-Averages-80be38c2d7932a90a6021d73dea65b215fe1d09b.txt
SHA-256 cedb7eb604dfd9020317296105a034e42f7ac250ac022d3a456bf6147e5c11c7.
1293 sources, 3728 cumulative reports. The eight new modules
passed as a group, with 20 reports and kernel replay. Joint
import passed for all 103 Radius modules with 274 signatures.

The [site reflection](../lean/oblique/WilsonShearSplit.lean)
does not control the sign at odd time separation by itself.
See also [the earlier calculation](gap--shear.md#L177) and
the negative example above. Aim for a proof at β≥0 for the
actual periodic SU(2) law. Reflect t to N−1−t. For gauge
invariant sources try setting only the two families of
crossing links to the identity using a change of variables
in product Haar. Each crossing face should then have energy
1 minus a dot product of four coordinates of the meeting
spatial links. An expansion with nonnegative coefficients
would give a sum of squares. Test both orientations and
both seams. The intended use is pointwise control from raw
averages without filtering the clover. No decay rate follows
from a sign alone.

## 18:41 UTC · Gauge reduction on both cuts

[Splicing](../lean/oblique/RadiusSplicing.lean) proves a
Haar identity for every fixed set of links using a surjective
homomorphism. [Seams](../lean/oblique/RadiusSeams.lean)
implements the gauge argument for any continuous invariant
integrand. At each target of a crossing link put the gauge
equal to that link in an independent field. Its source has
unit gauge. Fubini and vary_int then give the claimed identity
with only the two crossing families fixed to 1. Logs
RadiusSplicing.vorm97h6 after uncurry and integral_prod_symm
in RadiusSplicing.89j1ggg7, RadiusSeams.ud6kgaiz.
Failed #check probes are exploratory only, starting with
Probe.k_xfr8he.

## 18:42 UTC · Product Haar square between time slices

[Between](../lean/oblique/RadiusBetween.lean) implements
the cut reflection J as an existing reflection and a shift.
[LinkSquare](../lean/oblique/RadiusLinkSquare.lean) shows
∫F(U)F(JU)=(∫F)² for any continuous observable on links with
both endpoints in 0,…,B−1, at zero coupling. Here the two
families are disjoint. This differs from the site cut where
both copies can read the same spatial links on the wall.
Logs RadiusBetween.0egasyw2 and RadiusLinkSquare.6oa15kux.
Fixed the name of a ZMod zero lemma and a lambda reduction
in RadiusBetween.ottxtakc and RadiusLinkSquare.srca1qe3.

## 18:43 UTC · Exponential of a Gram coupling

[LinkPowers](../lean/oblique/RadiusLinkPowers.lean)
and [LinkSeries](../lean/oblique/RadiusLinkSeries.lean),
logs RadiusLinkPowers.bec9nrb5 and RadiusLinkSeries.lawgayf3.
If K(U)=∑ Xᵢ(U)Xᵢ(JU) with continuous Xᵢ on the first half,
every integral of K^n F(U)F(JU) is nonnegative by induction
absorbing each coordinate into F. Taylor expansion at β≥0
preserves this for exp(βK) by dominated convergence with
majorant exp(β|K|)|F(U)F(JU)|. This uses positivity of the
integrals, even though the integrands can change sign. Next
verify the exact Wilson action decomposition, including both
cuts in the periodic box.

## 18:45 UTC · Faces on the periodic box

[ReflectLinks](../lean/oblique/RadiusReflectLinks.lean)
commutes J past the fixed links and proves the exchange of
the two ends at both cuts. [ReflectFaces](../lean/oblique/RadiusReflectFaces.lean)
reindexes the action by an involution. Every noncrossing
plaquette and its image are based in complementary halves.
[Interiors](../lean/oblique/RadiusInteriors.lean) assigns
the internal plaquettes and half the constant 1 at each
cut to one half. This is continuous and reads only internal
links. Logs RadiusReflectLinks.ojs8sbzh, RadiusReflectFaces.ur6irffm,
RadiusInteriors.3hwbb21o after changing the order of unfolding
in RadiusReflectLinks.ubxv5dh7 and the proof of the involution
in RadiusReflectFaces.10v9_cjk.

## 18:46 UTC · Coordinates of the crossing plaquettes

[Crossings](../lean/oblique/RadiusCrossings.lean) evaluates
the energy at fixed links as 1 minus the SU(2) inner product
of the spatial links at x and the reflected site. This holds
whether time is the first or second direction in the ordered
face. [SeamField](../lean/oblique/RadiusSeamField.lean)
uses the four real coordinates of the link on the first side
for each crossing face. At the wrap the choice switches to
the reflected site. Continuity, support and the dot formula
passed. Logs RadiusCrossings.zvu4o3vy and RadiusSeamField.401o12of
after addressing transparency between the SU subtype and
G.Carrier in RadiusCrossings.gr50ytp5 and RadiusSeamField.dkr_5u49.

## 18:47 UTC · Finite periodic link reflection positivity

[LinkAction](../lean/oblique/RadiusLinkAction.lean) and
[LinkPositive](../lean/oblique/RadiusLinkPositive.lean).
For N=2B, B≥2, with the seam links fixed, the Wilson action
is half(U)+half(JU)−K(U). J intertwines a gauge change with
the gauge at the reflected sites. Therefore for all β≥0 and
every continuous gauge invariant F on links fully internal
to times 0 through B−1,

    0 ≤ ∫ F(U) F(JU) d law(G,N,β).

This is a finite volume theorem in Lean for G=SU(2), without
a continuum premise. Logs RadiusLinkAction.hy27ldg8 and
RadiusLinkPositive.lghlpnnt after using congrArg on the
exponential in RadiusLinkAction._f2fxvis and commuting J
in the right direction in RadiusLinkPositive.f2pmhl61.
Next check the two cuts numerically on a noncommutative
subgroup and apply this result to odd time separation.

## 18:48 UTC · Independent quaternion subgroup check

Scratch quaternion.py SHA-256
b4dd505f80a326b185c2414a40386b8be4f6186d78c789ab8cb36a35e5deece0.
Log quaternion.log. Q₈ in SU(2), 4 times and one spatial site.
Summed all 8⁸ configurations by doing the four temporal sums
at fixed spatial links. Compared all 25×25 entries for pairs
of conjugacy class indicators on the two time layers and
their reflections, with and without fixing the two cuts.
Exact equality at β=0, log 2, log 5, −log 2. Symmetric
elimination over the rationals gave 1,25,25,17 positive
pivots and 0,0,0,8 negative pivots respectively. This negative
control detects the sign of the coupling. No extension of
the theorem to negative β. Also tested 12 periodic 4⁴
fields of Q₈ links with seed 27761. All 18432 plaquettes
kept their action after the gauge change. Total action
equaled the sum of both interiors plus the direct crossing
terms in every case. Preflight allowed nice, OS denied it
again. Memory monitor passed. These finite checks do not
approximate the Wilson continuum limit.

## 18:49 UTC · From link reflection to all lags

Pushed da0862459. Log
suite-LinkPositive-d661df542d01ad3af3901bcd3417aedf0aa530f4.txt
SHA-256 c84037fd161687bb71986efeee687a7f58bd763f0ae6d408e27bd3fb204eeabf.
13 new sources and 45 reports passed together with kernel
replay. 1306 cumulative sources, 3773 reports, 116 Radius
modules and 319 signatures checked in the joint import.

For an odd three-slice source f write C(k)=−cross(f,f,k).
Site reflection gives positive Gram matrices with entries
C(i+j). Seek the same with entries C(i+j+1) from link
reflection. Adjacent differences would then show convexity
at every interior lag. Use the periodic symmetry to get
monotonicity to the midpoint and squeeze arbitrary single
readings between filtered ones.

## 18:51 UTC · No parity restriction on the raw order bound

[OddShift](../lean/oblique/RadiusOddShift.lean) translates
an odd three-slice source to a height 1≤i≤B−3 and reflects it
to minus its copy at −1−i. [ShiftedForm](../lean/oblique/RadiusShiftedForm.lean)
gives the 2×2 form with entries C(i+j+1) for every pair of
heights there. [AllTimes](../lean/oblique/RadiusAllTimes.lean)
uses this and the site Gram identity on C(i+j). At β≥0 for
an odd gauge invariant source, C(a)≥0 on 8≤a≤N−8 and

    C(b)² ≤ C(a) C(2b−a)   if 8≤a≤b and 2b−a≤N−8.

[Unfiltered](../lean/oblique/RadiusUnfiltered.lean) then gives
C(b)≤C(a) for 8≤a≤b, a+b≤N. Choose a maximum on [a,N−a]
and reflect it into the first half. This handles a zero
boundary value too. Logs RadiusOddShift.e0dj744i after the
slide rewrite in RadiusOddShift.cbi0awjd, RadiusShiftedForm.pybkayr7,
RadiusAllTimes.uo48_rc8 after a zeta reduction fix in RadiusAllTimes.l0tqwvmg
and RadiusUnfiltered.a6t_24s_.
The mesh already requires β≥0. Next recover C at any mesh
clock approaching a time interior to the matched band, then
use that for a one-clover test with no field factor in it.

## 18:53 UTC · Band averages determine the unfiltered clover

[RawClock](../lean/oblique/RadiusRawClock.lean) encloses
a raw reading at k by the filtered readings at ⌊k/2⌋±1,
a displacement of at most four time steps.
[RawLimit](../lean/oblique/RadiusRawLimit.lean) recovers the
point at any t in the band for any k_n with a_n k_n→t.
[RawTables](../lean/oblique/RadiusRawTables.lean) gives Tables
for the unscaled singleton and, when V(1)>0, convergence of
the reference-normalized raw readings at every fixed dyadic
time. No alignment and no β or Z factors in the measurement.
Logs RadiusRawClock.b2718n1o, RadiusRawLimit.2y8nv0kt,
RadiusRawTables.mawbued3 after unfolding LocalTime.time
in RadiusRawTables.g30r2t7d. Next revisit the dynamical
obstruction directly on this raw clover.

## 18:55 UTC · Try macroscopic strips at many scales

The earlier Fork uses a fixed physical width s and a small
error parameter. Instead take h=2^j s and r=2h. Split at
pinQ(r) ≥ u(r)/2, where u(t)=C(2t). If true, the excess W
along [h,r] with any pin y between 2r and B+h should exceed
u(r)/4 by pinQ(y)≤u(2r)<u(r)/4. Therefore ∑D/W should cost
at most log(4u(h)/u(r)) by a telescoping logarithm. Otherwise
use the return arc from B+r with W>u(r)/2. No shrinkage of
the near strip relative to the measurement distance.

If the physical theory is gapless, failure of OneLag for
the unfiltered singleton implies 2^(10J)u(2^J s)>u(s)
for every sufficiently large fixed J on all fine meshes.
By monotonicity, fewer than J/2 of the first J ratios can
cost 2^20 or more. Thus the strip dichotomy with a uniform
near sum bound should hold simultaneously on over half
the scales for that same box. Test the quantifiers explicitly.
This would also make the far denominator proportional to the
actual signal. Still need dynamics to exclude either outcome.

## 18:57 UTC · Finite strip alternative

[LogStrip](../lean/oblique/RadiusLogStrip.lean) sums on a
strip from t to 2t by logarithmic differences.
[LongStrip](../lean/oblique/RadiusLongStrip.lean) proves
the announced dichotomy if u(t)<C u(2t), 4u(4t)<u(2t)
and 0<u(2t). At pinQ(2t)≥u(2t)/2, all allowed distant
pins give W>u(2t)/4 and ∑D/W<log(4C) across all t steps.
Otherwise the return arc has W>u(2t)/2 and each prefix has
∑D/W<log(8/u(2t)). Logs RadiusLogStrip.a7yg41dd after
unfolding the local name in RadiusLogStrip.8bab_u2i,
RadiusLongStrip.nfeodx23. For the count use that the
factor 4 is already paid by every step. Aim for r times
the number of exceptions less than J with C=4·2^(8r).

## 18:59 UTC · Many scales on the same box

[CountDrops](../lean/oblique/RadiusCountDrops.lean),
[StripScales](../lean/oblique/RadiusStripScales.lean) and
[ManyScales](../lean/oblique/RadiusManyScales.lean). With
Local p L and the continuum assumptions displayed in many,
if the physical gap is absent then for each integer r≥1, all
large enough m and all fine enough n depending on m,

    r · #{j<m missing the alternative} < m.

Here t=2^j s, u(2t)>0 is required, C=4·2^(8r).
Over the first m scales the factor 4 in each drop uses
2m powers of two. Each missing alternative uses at least
8r more. The strict overall budget is 10m. Both the
exception set and the branch of the alternative can vary
with the box. For r=2 more than half the scales therefore
have either the near bound 20 log 2 across the full
dyadic interval or the return bound above. To conclude
the physical gap it suffices to rule out both branches
on enough scales of arbitrarily fine lattices for
arbitrarily large m. No such dynamical bound proved.
Logs RadiusCountDrops.dx612yfu after fixing the exponent
and strict index in RadiusCountDrops.icia2_e2,
RadiusStripScales.5_0nfm9n, RadiusManyScales.dctjswrf.

Independent diagnostic many.py SHA-256
530aa13b2b01655b59c0842340cd262915d405d8f3f61c763e2522232b0fd3ef.
Log many.log. On a 144-cycle with three states and transfer
eigenvalues 20,17,11, used a skew insertion with and without
constant-mode coupling. Direct traces satisfied all order and
midpoint tests on the first half away from contact. Computed
the resampling loss by subtracting the squared conditional
mean given both neighbors and the pin. Exact rational tests
on t=4,8 included 636 near costs for all pins and 114 return
costs for all prefixes. The log comparisons also passed in
floating point. Tested the strict count for steps 2,3,9,10,18,26
in log base two, m=1,…,7 and r=1,…,4. All 452872 admissible
cases passed. Memory monitor passed. The OS denied nice.
These small models do not check the continuum hypotheses.

## 19:01 UTC · Combined build

ManyScales-slide.log and
suite-ManyScales-4fd8cdad58af983fe76d403de32da34c32144355.txt
record the failed combined rewrite with slide. Qualified
Columns.slide in OddShift. Rebuilt the chain. New logs
RadiusOddShift.vms2hohr, RadiusShiftedForm.1iym42tf,
RadiusAllTimes.0yzq5jv3, RadiusUnfiltered.rl2sd39b,
RadiusRawClock.u0r1_o5w, RadiusRawLimit.1tl2s0ww,
RadiusRawTables.je9xs3ff, RadiusLogStrip.eev2pp8_,
RadiusLongStrip.u3k7gt_0, RadiusCountDrops.kkmgf780,
RadiusStripScales.f82gn945, RadiusManyScales.ac5rvvxr.

## 19:04 UTC · Retain the coupling in the far bound

Pushed 168308df6. Combined log
suite-ManyScales-762df3b4430ddfe7a85bfe8dff048df37f54d424.txt
SHA-256 832493c7dee709b8c45a24211503353e31086614a92a54474b6c8081c65f4a66.
12 sources and 34 reports passed together with kernel replay.
1318 cumulative sources, 3807 reports. Joint import passed on
128 sources with 353 signatures.

[Previous small coupling calculation](gap--staple.md#L157)
excludes a witness bounded below at lag ten, with alignment
and table matching. Such a witness faces an immediate problem
at β approaching zero. Seek instead to exclude every fixed
power of β as a lower bound. Recover the first two readings
from the band alone. For the far path keep the rejection
factor proportional to |β| in the one-site Wilson update.
An update at x charges origins of links on the same face.
Their depths differ by at most one by Depth.face, improving
the distance two bound for this neighborhood. Aim for one
factor p of attenuation per layer when 16000·|β|·p≤1. A
volume power in front is affordable on the long arc. This
suggests a direct covariance estimate with the pin erased,
bypassing a separate Hilbert space angle estimate at variable
rate. Check β=0 separately. This handles the small coupling
branch only. No claim on the large-β trajectory.

## 19:11 UTC · Local estimate

[Rejection](../lean/oblique/RadiusRejection.lean) through
[LayerCharge](../lean/oblique/RadiusLayerCharge.lean) passed.
Individual logs RadiusRejection.9cdfrgel, RadiusProposal.p7zodmv1,
RadiusDescent.y5l4nagt, RadiusPinnedCost.so2_m2pa and
RadiusLayerCharge.8krneiwv. The exclusive writer declined
the in-use name RadiusRefresh. Used RadiusProposal.

Rejecting a complete site proposal costs at most 160|β| times
its oscillation. Thus two proposals leave at most 320|β| times
that oscillation at each of at most 25 neighbors, including the
site being erased. Other influences do not increase. Applied
the cost argument of StapleExtend with weight zero on H and
p^−max(depth−1,0) off H. Hold the pairing fixed. Each update
outside the source and the pin is allowed, so near the infimum
the oscillations outside both sets are small. Erase off-pin
oscillations using pairing_error and the vanishing of all pin
pairings. This proves pinned_cost even with zero absolute first
moment. Next apply it to the difference of two predictions.

## 19:14 UTC · Uniform return bound

Individual passes RadiusBackArc.v_pcgge6, RadiusFarPrice.ts33usxa,
RadiusVolumeLoss.wktz4ddb, RadiusTwoValues.yi3szu3z,
RadiusAnyRate.hwo5ntox and RadiusEarlySite.rwm8n0jk.
For N=2B, β in the small range and 2≤q with 16000|β|q≤1,
the clover satisfies

    C(2t) ≤ 4^(r−t) C(2r) + 16 N^4 / q^(B−t−1)

when 4≤r≤t and 2t≤B. Combining this with raw_dyadic at j=1
gives, for each fixed integer K, eventually

    q^(Ks) C(2s) < 1

uniformly in such q, where s is the first physical step.
Used only Local matching and positive V at 1 and 2. Half of
B−1 suffices to absorb the polynomial volume. Taking q
arbitrarily large rules out β=0 eventually. Next use the site
midpoint inequality from lag two onward. The first Cauchy
inequality also bounds the absolute value at lag three. The
aim is to expose a fixed-distance unnormalized test even on
sequences with β going to zero.

## 19:16 UTC · Power exclusion

[EarlyRetention](../lean/oblique/RadiusEarlyRetention.lean)
through [FlatSignal](../lean/oblique/RadiusFlatSignal.lean)
passed individually. Logs RadiusEarlyRetention.u8dpt0hd,
RadiusEarlySignal.5nnc93xo and RadiusFlatSignal.i5m8tr0z.
Site reflection gives |C(r)|² ≤ 4 C(2(r−1)). Starting at
r−1, a lower bound of 4/c on C(2(r−1)) propagates to
4/c^s on C(2s), c≥1. Thus for each K and M, eventually on
the small-β branch, simultaneously for 3≤r≤s+1,

    0 < β,    2^K |C(r)| < 4 β^M.

Here q=1/(16000β) gives q^15 β≥1. A fixed power witness
anywhere in the interval, even at a moving lag, would force
β>1/64000 eventually. No witness is assumed in flat. No
proof yet of Local, signal positivity for the physical theory,
or the witness in exclude_power.

Independent diagnostic rates.py SHA-256
2944b8309629ebbcbef4db5c50d4394fc564b869a908586b7d141292c5a5ec1a
in scratch, log rates.log. Periodic two-state chain, weight
1+u x y with u=1/(32000q), q in {4,8,32,10000}, so
0<atanh(u)≤2u. Used the difference of neighboring spins
as odd insertion. Exact conditional summation over four marked
spins agreed with 420 values from the two eigenvalues.
164 return, 812 near and 4000 propagation checks passed.
Strict increase with the second plane at N=32, t=8, q=10000.
Memory check passed. The OS declined nice. This is a check
of finite identities in a different model.

## 19:19 UTC · A candidate local lower bound

Pushed cbdbef686. Lean batch PowerReturn passed with kernel
replay, 14 modules and 29 reports, 1332 and 3836 cumulative.
142 modules imported together with 382 signatures. Log
suite-PowerReturn-0ce9b84332f216366902df82549908666c293d98.txt
SHA-256 cff103fc84368f35e4bcc8dff5780b7383ff2d5bb1d615b4379f2cd435eb7a82.

Proposed route for excluding β→0. Take f at height one.
Use the spatial 01 plaquette at height zero, denoting its
trace by χ. Only its fourth link occurs in f. Suppress the
seam couplings behind a fixed spatial neighborhood of χ
by extracting terms from the positive reflection expansion.
Seek control of pairings of f with boundary polynomials in
the suppressed box at polynomial cost in 1/β. Use the cubic
Taylor approximation to exp(β times the sum of spatial
energies at the three unused links). The aim is to cancel
those spatial interactions through order three. The three
links then see just their temporal plaquettes to height one.
Center flips require all three temporal factors. Their first
powers give the candidate β³ pairing coefficient.

Diagnostic cloverloop.py SHA-256
e6764e244c291b5f455a542fa1775b05204eaa5fcae70858f4d82a28302b5e04,
log cloverloop.log. Enumerated 8^5 assignments of quaternion
units on the four bottom links and the upper 1-link at +0
(direction zero displacement). Direct edge walks on an
8-periodic lattice in three seeded backgrounds. Averaged fχ
times the three temporal traces. Of 32 signed terms just
b=1, s backward, t,u,v forward survived. Each background
gave −96/524288 = −3/16384. Memory check passed and nice
was denied. This finite calculation motivates a direct SU(2)
proof by a signed frame average. It does not yet prove a
lower bound for an interacting measure.

## 19:25 UTC · Frame calculation in progress

A separate job has the one-job Lean lock since about
19:20 UTC. I interrupted four compile attempts before
discovering that even the version check was queued. Logs
RadiusFrameMean.ksj120h1, TrialFrameMean.pqsduvgx,
TrialFrameMean.fm7qsx2c, ExtractFrameMean.f9vxbiuo.
The sandbox denied ps. Used lsof on the lock. No action on
the other job. Drafted FrameMean through FrameCoefficient.
They still require checking.

Use coordinates transported to the height-one frames. In
cyclic order on the bottom face let U,V,Y,Z denote its four
positive links after transport. Write P,Q,R,S for the links
on the top face. Lower trace is τ(U V Y⁻¹ Z⁻¹). The three
temporal traces are τ(U⁻¹P), τ(V⁻¹Q), τ(Y⁻¹R). The signed
average over U,V,Y should give τ(P Q R⁻¹ Z⁻¹)/64. Set
E=Z S⁻¹ and M=P Q R⁻¹ S⁻¹. The resulting trace is τ(E⁻¹ M).
Contraction with E in the observable and averaging over Z
should therefore give contraction with M divided by four.
Only the s backward, b=1, t forward term of f depends on Z.
Only the u,v forward choice in that term depends on Q.
Average over Q to get 3/4 and zero for the unwanted terms.
The coefficient sought is −(1/64)(1/16)(1/4)(3/4).

## 19:26 UTC · How to turn the coefficient into a witness

Proposed derivation below. The analytic steps are unverified.
It targets sufficiently small positive β with a uniform threshold,
which may be much smaller than 1/64000.

Let f be the height-one clover. Gauge fix the two seams as
in LinkPositive. Let S contain the boundary links of χ and
of all bottom spatial plaquettes meeting its three unused
links. Its cardinality is bounded independent of N. Select
all four real coordinates for each such link. Write K for the
sum of products of these coordinates with their reflected
values. Set D to the fixed Wilson density with e^(βK) removed.
Denote the partition integrals by Z and Z_D. Since |K|≤|S|
for S counted in links, Z_D ≤ exp(β|S|) Z. Reflection positivity
still holds for D by the same expansion over the remaining
coordinates. Write I(g,h)=∫D g h∘J against product Haar.
This form is symmetric and positive on the upper functions.
For any word P in d selected coordinates,

    Z C(3) ≥ (β^d/d!) I(fP,fP)
           ≥ (β^d/d!) (∫D fP)² / Z_D.

Indeed the Taylor series in K has nonnegative contributions
term by term after integration. For a fixed d expand K^d and
keep one word. This step needs no gauge invariance for P after
fixing. Gauge invariance was needed to identify the original
correlation C(3).

Write Y for the sum of spatial energies meeting the three
unused bottom links. Then D exp(βY) retains only one face
per such link, namely its temporal plaquette up to layer one.
With T₁,T₂,T₃ their normalized traces put

    D₀ = D exp(βY−β(T₁+T₂+T₃)).

D₀ is invariant under independent rotations of the three
unused links. In ∫D exp(βY) fχ, substitute D₀ and replace
each exp(βTᵢ) by exp(βTᵢ)−1. The subtracted terms integrate
to zero by the center flip of an unused link. For 0<β≤1
this gives

    (1/Z) ∫D exp(βY) fχ = (β³/Z) ∫D₀ fχ T₁T₂T₃ + O(β⁴).

Only finitely many factors change. Each exponent is bounded
by a constant times β pointwise, so the remainder constant
is uniform. Remove all faces hitting the five varied links
in the last integral, changing it after division by Z by
O(β). The remaining density does not depend on any of the five
links. Left multiplication by each signed frame preserves Haar.
The background-independent average should give −3/16384
times the remaining integral of the density, whose ratio to
Z is 1+O(β). Careful with the fifth link. Before integration
over Z (the fourth link, unrelated to the partition function),
the terms of f independent of the four lower links may still
depend on the fifth one. Use an arbitrary function h(t) in
FrameCoefficient. Its contribution disappears at the fourth
average for every fixed fifth rotation t.

Finally replace exp(βY) with its cubic Taylor polynomial for
another uniform error O(β⁴). Multiplying by χ gives a polynomial
in selected coordinates of degree at most 16 with uniformly
bounded coefficient sum for β≤1. Each trace is multilinear in
the four real coordinate vectors by the SU(2) matrix formula.
At least one word must have |∫D fP|/Z ≥ c β³ for some fixed c>0
at all sufficiently small β. The reflection inequality would
then give C(3) ≥ c' β^22, enough by flat to keep β bounded away
from zero. This would still leave the continuum trajectory
at large β and its mass gap open.

## 19:29 UTC · Signed frame result

The shared queue cleared. The scratch trace attempt
TrialFrameMean.7jizqzik used an unavailable helper.
The uninstrumented sources passed individually after qualifying
Tangent.contraction. Logs RadiusFrameMean.g05shaqx,
RadiusSpinRules.rlrg849b, RadiusFrameContraction.i8d68bl_,
RadiusFrameTransport.3yh07akf, RadiusFrameElectric.lhlqk2ol
and RadiusFrameCoefficient.tnh68lyu. The identity
[coefficient](../lean/oblique/RadiusFrameCoefficient.lean)
holds for any h(t), with arbitrary fixed SU(2) matrices.
Next verify the substitution into the periodic observable.
FiveLinks passed individually in RadiusFiveLinks.dkkihw6a.

## 19:35 UTC · Four Wilson traces and one clover

Individual passes RadiusSteadyEdges.uiuibq2z,
RadiusSharedEdges.5tdlndnz, RadiusSquarePaths.fgumuch1,
RadiusOrientedClover.ry04pe5h, RadiusTemporalFaces.01nte_xv,
RadiusFrameSubstitution.dlklb5ys, RadiusLatticeCoefficient.6zci619c,
RadiusLeftFrame.h9bc0x0z, RadiusHaarCoefficient.4ytrojik,
RadiusEraseOrigins.ohm1h843, RadiusReferenceDensity.uip4m712 and
RadiusWilsonCoefficient.y6m225lc. The first temporal trace
calculation tried a conjugation using the vertical link alone.
The order failed. Include the upper spatial link as well.
The resulting cyclic permutation has the required trace.

For the actual Wilson observable fχ T₁T₂T₃, with conventions
in [TemporalFaces](../lean/oblique/RadiusTemporalFaces.lean),
Lean proved the five-link frame average for every configuration
and N≥4. This implies the exact integral with any continuous
density independent of the five links. Erasing the four origins
of these links costs at most 640 in action. Consequently
[local_error](../lean/oblique/RadiusWilsonCoefficient.lean)
bounds the error from −3/16384 in the full Wilson expectation
by 3840|β| for 640|β|≤1. This proves the uniform upper bound
−1/8192 if |β|≤10⁻⁸. It is an expectation of a product with
four auxiliary traces. The step from this to the unmodified
two-clover correlation remains open.

## 19:36 UTC · Reflection estimate

Pushed 6cfd7d536. Log
suite-FiveLink-dd8d7fff11796158ad1ebcff044e60bfccf1c0d9.txt
SHA-256 ff350c145bce5b65a81655bc87f170d01937516fb63ec01304c48b32a56ad29b.
Kernel replay passed on 19 modules with 57 reports.
1351 cumulative sources and 3893 reports. Joint import
passed on 161 modules and 439 signatures.

Next bound an individual Taylor contribution using arbitrary
subsets of the seam coordinates. Keep the exponential of all
remaining coordinates inside the positive form to avoid a
factor exponential in the boundary area. Then control a
polynomial multiplier by induction on its expression.

## 19:45 UTC · Degree bound at lag three

Individual Lean logs RadiusRetainTerm.5ii0rp8c,
RadiusReflectionForm.gntqwham, RadiusFeatureStep.adwnkuq8,
RadiusFeatureSeries.yj4oncrt, RadiusFeaturePrice.olipoali,
RadiusFeatureSum.jpg308zr, RadiusTraceLetters.be5wm5th,
RadiusTraceFactors.jy5cnan3, RadiusMomentPrice.g7z3un1z,
RadiusSelectedKernel.ncdtqsqb, RadiusFixedRatio.vewg3j3z,
RadiusKernelRatio.aocm_9wk and RadiusLagThree._wlt1r2k.

For N=2B, B≥4, 0≤β≤1 and any s selected seam coordinates
with β|s|≤1, [lag_three](../lean/oblique/RadiusLagThree.lean)
gives

    β^16 pairing(P)^2 ≤ 16! · 3 · C · C(3).

Here pairing(P)=∫D fP/Z and C is the squared multiplier cost
in Price. For a degree-d multiplier this bounds its squared
reflection form by C times the form with K^d inserted. Products
add degrees by iteration. Sums of equal degree follow from the
parallelogram inequality. Each selected spatial trace has degree
four and cost 4^28. Extract the single Taylor degree d≤16
after integration. The discarded coordinates are all retained
in the density D except the selected ones. Cauchy with the
constant function and Z_D≤3Z finish the estimate. The new
proof permits the use of the true pairing without an additional
sum over monomials. Use Y equal to minus the sum of traces in
place of the sum of energies to keep Y homogeneous. Its
exponential differs by a fixed positive scalar. The next
obligation is to bound pairing(χ Y^k) below by a multiple
of β³ for at least one k from 0 to 3.

Independent diagnostic seamcost.py SHA-256
e116b3c7031575a58e79f52830f345eb3d1e314b8a6007d3c97e1be2b73bf70f.
Log seamcost.log. Exhaustive sums over two copies of five
binary spins, selecting four coordinates and retaining one.
Checked the constant test, single word, Taylor lower estimate,
normalization and normalized estimate on 16 cases with a
floating point tolerance. All passed. Negative-β odd spin
control gave a negative form. Memory check passed. The OS
declined nice.

## 19:48 UTC · Scope of the boundary test

Pushed 323df5821. Log
suite-SeamPrice-e7f4456047f4f324d49be6a67a61164f7c82b4a9.txt
SHA-256 332786b837c977e5b5e23265ad7c5c71ae6de7f3b60407fdeedf64631d10ab86.
Kernel replay passed on 13 modules with 44 reports.
1364 cumulative sources and 3937 reports. Joint import
passed on 174 modules and 483 signatures.

Use the spatial faces at time zero based at the three
origins or at one backward step from them. Select all seam
coordinates with reflected origin within a forward step of
this set. Overcounting costs only a fixed factor. In what
follows Y denotes the sum of traces with positive sign, and
the compensating weight is exp(−βY).

## 19:53 UTC · One-link compensation

Individual checks passed in RadiusPatch._gomlqg6,
RadiusPatchCover.5nyktd25, RadiusPatchPrice.2banc3i9,
RadiusPatchTouch.nb7_y12q, RadiusPatchAction.rbjycwfr,
RadiusPatchKernel.axpeml5p. The test uses ≤240 faces and
≤4800 marked slots. In [single_reduced](../lean/oblique/RadiusPatchKernel.lean),
D exp(−β(Y+Tᵢ)) is invariant under arbitrary modification of
the corresponding bottom link. This uses the period in both
branches of the seam condition. Omitting it in single_unmarked
failed at N=1 in RadiusPatchKernel.4g6jcvqp. The lower
bound 4≤B applies throughout the combined argument.

Simplify the planned subtraction. With E = D exp(−βY),
multiply E fχ in the integral by 1−exp(−βTᵢ) one factor at
a time. The extra term is odd under the center flip of link i.
Only previous factors need to stay fixed. The same cubic
leading term survives and the comparison E/W drops three
terms.

## 19:57 UTC · Exact subtraction

Individual logs RadiusCenterFlip.p4lttetj,
RadiusCenterSupport.x1zcook8, RadiusCenterRemoval.yqhn9uio,
RadiusTripleCut.tjvwxhtj and RadiusFixedInsertion.lpujg4ie
passed. [triple_cut](../lean/oblique/RadiusTripleCut.lean)
gives ∫E fχ = ∫E fχ ∏ᵢ(1−exp(−βTᵢ)) for β≥0.
The insertion is unchanged by fixing the seams and its
integral under W is at most −Z/8192 at |β|≤10⁻⁸.
Next quantify the O(β⁴) error. The mathlib bound Real.exp_bound
applies at n=4 for |βY|≤1.

Diagnostic centercheck.py SHA-256
fd5a21cd8f637668cf3138c1cea66824c817a09e7777cd4b223e983535042c52,
log centercheck.log. Used the edge walk from cloverloop.py.
Recomputed 24471 retained face traces for each of the
eight center choices on three backgrounds at side 8 with
time-seam links set to one. Used e^β=5/4 so that the weights
at these quaternion group points are rational. Conditioned on
unit vertical and bottom traces at the identity choice and
nonzero clover. All four successive sums agreed exactly in
each case, with a common background factor removed. Removing
the first vertical trace from the action gave zero as expected.
The absolute-value control disagreed. This checks the
subtraction on finite configurations only. Memory check
passed. The OS declined nice.

## 19:58 UTC · Batch correction

The combined import exposed a collision of share in
RadiusPatchAction. Log CancelLocal-ambiguous.log. Qualified
LinkMirror.share and rebuilt the dependent chain. Passing
logs RadiusPatchAction.3483mi8l, RadiusPatchKernel.sjpgy5fa,
RadiusCenterFlip.whs6eukn, RadiusCenterSupport.uaclp30m,
RadiusCenterRemoval.digeh30c, RadiusTripleCut.ecm8d_uj
and RadiusFixedInsertion._0ebdb7h.

The first retry correctly rejected a draft outside the
staged set. Moved RadiusThreeDifferences.lean to scratch
for the duration of this check.

## 19:59 UTC · Integral identity verified

Pushed 14cf25226. Log
suite-CancelLocal-c6551af6758981c8ca307f9878934a3845727548.txt
SHA-256 3bedd2d49f9cce233725daf0489dc625ebf35cf877b678e768e134a6b678619b.
Kernel replay passed on 11 modules with 41 reports.
1375 cumulative sources and 3978 reports. Joint import
passed on 185 modules and 524 signatures.

Use β≤10⁻²⁰ as a sufficient bound. The intended error
estimate for the three differences is 7β⁴. Replacing the
density ratio costs at most 10080β times the leading
insertion. Taylor through degree three on the remaining
spatial patch should cost at most 6·240⁴β⁴ after normalization.

## 20:04 UTC · No approach to β = 0

Individual Lean logs RadiusThreeDifferences.dpcpkcz0,
RadiusCutError.vm5ivq43, RadiusCubicWeight.ae1gp8rx,
RadiusCompensatedSign.nxcxmafe, RadiusCubicSign.bzq7olrv,
RadiusCubicTerms.k1m2_p8t, RadiusDegreeSaving.iybi7yt2,
RadiusLagWitness.ftn8kf0j and RadiusExcludeZero.e7zn5ec5.
All passed. [lag_witness](../lean/oblique/RadiusLagWitness.lean)
gives, at N=2B, B≥4, 0≤β≤10⁻²⁰,

    C(3) ≥ c β^16
    c = (1/131072)² / (16! · 3 · 4^28 · (4^240 · 4^28)³) > 0.

The compensated integral divided by Z is ≤−β³/16384.
Taylor through degree three gives a normalized sum of four
terms ≤−β³/32768. One term has magnitude ≥β³/131072.
Use 10+2k ≥ 4+4k to charge its full squared coefficient
with only β^10. This improves the proposed exponent 22 to 16.
No assumption about a continuum limit enters this estimate.

[away_from_zero](../lean/oblique/RadiusExcludeZero.lean)
uses flat to show L.β n > 10⁻²⁰ eventually for any
Averages.Local p L with (p.u 1).V and (p.u 2).V positive.
No upper bound on the common normalization is needed.
This does not exclude the rest of the interval up to
1/64000, prove β grows, or give a gap for large β.

Independent arithmetic check powercheck.py SHA-256
70a1b1ddfe74156c3e636f89b7243ccaf2ceb38fddc8089fc3de632c8b25957a,
log powercheck.log. Used the geometric tail majorant starting
at each omitted power. Retained margin per β³ exceeds 1/32768
at 10⁻²⁰, 10⁻²² and 10⁻⁴⁰. Failed margin control at 1/64000.
Cauchy on the sum of four individually weighted terms gives
the same sufficient exponent 16. An attempted 15 leaves a
negative power in this comparison. This is a limitation of
the argument. Rational exponential intervals passed all
3125 scalar cases at the stated threshold. Memory check
passed. The OS declined nice.

## 20:08 UTC · Attempt to cover the full flat estimate

The ExcludeZero check matched the staged source hashes and
individual records. Its batch is queued behind another Lean job.
Proposed improvement, pending verification. Put

    H = E exp(−β(T₁+T₂+T₃)).

The three bottom rotations leave H unchanged. The fourth
rotation changes the effective action by at most 2. The fifth
leaves both the selected kernel and the spatial compensation
unchanged. It can change at most eight plaquettes, plus the
three displayed traces. Thus the total action change is ≤24,
giving relative error ≤1/1024 at β≤1/64000. In the five-link
average first sum out the three bottom rotations. By transport,
the remaining factor (excluding H) is bounded by 2/64.
Then replace H by its unrotated value for an absolute error
≤1/32768 times H. The signed coefficient −3/16384 leaves
a margin of 5/32768 in units of H.

The triple difference identity uses H times the product
of exp(βTᵢ)−1. With β≤1/64000, the quadratic remainder
in each factor gives a total error at most 8β⁴ including
the clover bound. This is small enough. Use H ≥ D/2
and Taylor through degree eight in the spatial traces.
Retaining degree ≤36 in the positive form should give
a power witness on the full interval, hence eventual
β>1/64000 for nonzero local matching by exclude_power.

Exact finite check spincost.py SHA-256
744f901d8acdc6a2f6b2bbe19724d802f7aadc56d004d3af9783e7e646e65357,
log spincost.log. Used the centercheck.py lattice walk and
all 8⁵ signed unit choices at each of three backgrounds.
Only six residual faces met the two outer links. At
exp(β)=64001/64000 all three relative weighted means
were ≤−5/32768. The proposed lower margin in D units at
β=1/64000 is above 1/131072. Keeping the same coarse
estimates, truncating at order seven or extending β
to 1/50000 failed the margin check. Memory check passed.
The OS declined nice.

## 20:11 UTC · Haar limit result replayed

Shared queue cleared. Pushed d853d59d2. Log
suite-ExcludeZero-6842c92505a71cab99e16e53f5cff3026ac37d40.txt
SHA-256 bd9ba1c2357ab868b27cb458e33bc73a89aadb76f6c5b2112033ecd15037a1ad.
Kernel replay passed on 9 modules with 28 reports.
1384 cumulative sources and 4006 reports. Joint import
passed on 194 modules and 552 signatures.

## 20:13 UTC · Sharper coefficient

The proposed residual estimate now passes individually.
Logs RadiusSingleCost.kn_3uao6, RadiusResidualAction.6j3j80aw,
RadiusResidualLinks.h_agagyy, RadiusRaisedCost.cv6fui61,
RadiusTwistCost.58ucpt4p, RadiusInnerAverage.521i0dgt,
RadiusOuterAverage._1csfmai, RadiusFineLoss.pr68m0dc,
RadiusBoostBound.bplx_sde and RadiusResidualMass.tveabzju.

[residual_bound](../lean/oblique/RadiusOuterAverage.lean)
bounds the insertion mean with density H by −5/32768
times the mass of H. [medium_sign](../lean/oblique/RadiusResidualMass.lean)
gives ∫E fχ ≤ −β³Z/80000 at 0≤β≤1/64000.
Here compare H to W directly to get the mass lower
bound. The remaining series will use the old bound
on the mass of D from above.

## 20:15 UTC · Full explicit strong coupling exclusion

Individual logs RadiusPolynomialSum.166lhvxs,
RadiusNinthError.jqvi4xq4, RadiusAnyDegree.6cla3gm7,
RadiusUniformThird.4eyslmgy and RadiusExcludeSmall.3_8a8p86
passed. [uniform_third](../lean/oblique/RadiusUniformThird.lean)
gives the following at every N=2B, B≥4 and 0≤β≤1/64000.

    C(3) ≥ c β^26
    c = (1/900000)² / (36! · 3 · 4^28 · (4^240 · 4^28)^8).

For truncation order m, the controlling degree is ≤4+4m,
and charging the coefficients requires β^(4+2m).
The ninth-order remainder for m=8 is at most β³/10⁷.
One normalized term has magnitude ≥β³/900000. This
costs another six powers upon squaring.

[exclude_small](../lean/oblique/RadiusExcludeSmall.lean)
now gives 1/64000 < β eventually under Averages.Local and
the two positive physical values. A real subsequential limit
must be ≥1/64000, without a strict inequality at the endpoint.
The previous β^16 result remains stronger near zero. This
covers the region of the existing flat theorem. It gives
no upper bound on the physical correlation length as β
increases. The large-β regime and construction remain open.

## 20:15 UTC · Verification of the improved sign and witness

Pushed 5d72e5691. Log
suite-UniformThird-7d001df63e75171bfb542f3e41bc7cfccaa1ad6a.txt
SHA-256 66b9b21d7004c960d0cc85645bcaf60e9ee4170e6cc2b81123e0420069819018.
Kernel replay passed on 15 modules with 51 reports.
1399 cumulative sources and 4057 reports. Joint import
passed on 209 modules and 603 signatures.

## 20:19 UTC · Large β and the actual Wilson pressure

The local change estimate against product Haar uses an
expensive density ratio over a whole spatial slice. The
[earlier large-β estimate](../lean/oblique/WilsonTimeWeakSU.lean)
has a log β loss even for a single expectation.
[FacePrice](../lean/heat/FacePrice.lean) gives the entropy
comparison but explicitly leaves the chain and gauge
integrations open. Try to close those in Lean, starting
with SU(2) and the original periodic lattice.

Write w_b(g)=exp(−b(1−τ(g))), I(b)=∫w_b against normalized
Haar, V=N⁴ and F=N⁴−N³. Try to bound b times the weighted
mean of 1−τ by an absolute constant via six left translations
through angle of order 1/√b, using Response.linear. Then
I(2b)≥exp(−C) I(b) by the tangent inequality. Use a random
gauge, with an extra product of w on the F time links except
the closing links, to get

    Z(β) I(kβ)^F ≥ I(2kβ)^(4V).

Indeed the action is bounded by k times the sum of link
energies for a fixed k. After a gauge change the auxiliary
integrals are triangular on the open time lines. For the
upper bound retain the 3F time faces away from the closing
links. A second triangular integration should give
Z(β/2) ≤ I(β/2)^(3F). Thus log(Z(β/2)/Z(β)) ≤ C'V for
0≤β≤2^N. This would control the mean action without a log
loss. It would not in itself control the relative physical
decay. No input from unproved tree or chain estimates.

## 20:21 UTC · Uniform scalar bound

Individual logs RadiusOneWeight.l6sxx8l0,
RadiusPressureSpin.0xn_wonw, RadiusPressurePoint.qfn8ezca
and RadiusPressureDoubling._u47p2_p. For b≥1, take the
Step with x=1−1/(2b). The two opposite rotations for
each imaginary axis bound b·coord²·w_b by 16 times
the sum of the two rotated weights. The central rotation
pays for the negative half of the scalar trace. Integrating
by Haar invariance gives b∫(1−τ)w_b ≤97 I(b), also
immediate when b≤1. [double_I](../lean/oblique/RadiusPressureDoubling.lean)
then gives I(b) ≤ exp(97) I(2b) by the supporting tangent.

Use the fourth coordinate for the open chains so that
all three time plaquettes start with the positive spatial
link. Integrate the earliest remaining origin by left
rotation of that link. The gauge integrals have the
same triangular order with the source gauge as variable.

## 20:25 UTC · Open time integration

RadiusPressurePowers.fjfrd82g, RadiusOriginAverage.v636l14p,
RadiusTriangular.bq5uqnsn and RadiusOpenChains.90_j_73k pass.
The scalar bound iterates in dyadic steps. The field
integral of a product indexed by links is I(β) raised to
their count if at each earliest remaining link, left
translation acts just on its own factor by a left
translation. There are exactly F=N⁴−N³ nonclosing time
links and 3F spatial links at the same origins. The
next check is that actual plaquettes satisfy this rule.

## 20:26 UTC · The closing links

[upper_chain](../lean/oblique/RadiusTimeUpper.lean) proves
Z(β) ≤ I(β)^(3F) for nonnegative coupling. Embed the
retained plaquettes into the face sum, bound the weight
and integrate. [gauge_integral](../lean/oblique/RadiusGaugeChain.lean)
integrates the product on the nonclosing time links of a
gauge transform at fixed field. It gives exactly I(β)^F.
Logs RadiusTimeProduct.ckquco9o, RadiusTimeUpper.kjrnr6rk
and RadiusGaugeChain.fp7iythz. The last proof needed
explicit unfolding of the changed field for simplification.

## 20:28 UTC · A link comparison at all side lengths

[defect_four](../lean/oblique/RadiusLinkTriangle.lean)
compares the plaquette energy with four times the sum of
its four link defects via the squared chord identity.
Enlarging the face sum to every ordered pair of axes and
using translation for each shifted corner gives
[action_links](../lean/oblique/RadiusLinkCount.lean) with
k=64. This proof never requires four distinct links.
Logs RadiusLinkTriangle.v_gisybj and RadiusLinkCount._nvjzjvr.
Use 128β, so the scalar comparison relative to β/2
costs eight doublings.

## 20:30 UTC · Uniform one-face estimate on the SU(2) torus

[lower_chain](../lean/oblique/RadiusGaugeLower.lean)
proves I(128β)^(4N⁴) ≤ Z(β) I(64β)^F via Fubini,
gauge invariance and the link comparison. For β≥0,
β/2≤2^n, [log_ratio](../lean/oblique/RadiusGaugeRatio.lean)
bounds log(Z(β/2)/Z(β)) by
3104 N⁴ + (8 + 388 n) N³. At n=N this is at most
3500 N⁴. The entropy inequality in FacePrice gives
[β E S ≤ 7000 N⁴](../lean/oblique/RadiusGaugeMean.lean).
By translation, [GaugeLocal](../lean/oblique/RadiusGaugeLocal.lean)
gives β times the expectation of each plaquette energy,
of the absolute energy contrast mark and the absolute value of the
pair expectation at any separation bounded by 7000,
28000, 112000 respectively. No logarithmic dependence
on β in that window. The constants have large slack.
This does not give any decay with separation.

Logs RadiusGaugeAll.gwpargto, RadiusGaugeLower.fc5hg7_u,
RadiusGaugeRatio.cm8lgjvk, RadiusGaugeMean.ebfpw3m9 and
RadiusGaugeLocal.mco1o3pe. Fixed a definitional equality
rewrite, an inference timeout and name shadowing in drafts.

Separate finite diagnostic chaincheck.py
SHA-256 9abbd10a291db3dbcc779cb1f2c4ba105e261af8f987f07f12e0e6913141c49f.
Logs chaincheck-preflight.log, chaincheck-lock.log and
chaincheck.log. With Q8 links, fixed transverse data and
1 to 4 time sites, enumerating either open map gives eight
preimages per tuple. With identity time links and all four
steps retained the count is 512 possible tuples out of 4096,
a counterexample to simply extending the integration rule.
Direct polar quadrature at seven couplings through 100000
gave log doubling costs from 0 to 1.040 rounded up. Checks
only. The OS denied lowering priority, the job completed.

## 20:31 UTC · Check and next estimate

Pushed d5cdf5c0f. Log
suite-TimeChain-c4e9b872aa98d700aa22619a01e0e7c765e1d5ad.txt
SHA-256 8068dc447f2a77751e3e2aaba113a963117b7992e0faf9738dba305b72034cab.
18 modules, 66 reports. Replay and joint import passed.
1417 cumulative sources, 4123 reports. 227 joint modules
and 669 signatures.

The pressure ratio controls the exponential moment of
the total action. On even N=2B try to localize this by
site reflection. Use a sum X_t of translates of oriented
faces in a single slice t. Pair it with an identical sum
if its direction includes the slicing axis, and the
adjacent sum X_(t+1) otherwise. Thus the paired Y_t
reflects to Y_(-t-1). If A(m) is the mean exponential
of the first m paired sums, the wall inequality should
give A(a+b)^2 ≤ A(2a)A(2b) for a,b≤B. Use the convexity
of log A on even lengths to bound A(1)^N by A(N), then
apply this in each coordinate. Aim for a uniform
exponential moment of β times the local action and
consequently a uniform β² bound on the absolute pair.

## 20:33 UTC · A whole line from one cell

[mirror_cost](../lean/oblique/RadiusStripMirror.lean)
follows by applying Wall.positive to the difference of
two fitted strings with a real multiplier. A translated
reflected interval abuts its partner. The even lengths
have increasing differences of log costs. Pairing with
the empty interval also controls the one-cell value.
[along_line](../lean/oblique/RadiusStripBound.lean)
proves N log E exp(Y_0) ≤ log E exp(∑ Y_t) for any
fitted family, on every even side.
Logs RadiusStripCost.ko8wnq9l, RadiusStripMirror.75cip9wg
and RadiusStripBound._u2vrmhg. Used the natural residue
bijection explicitly after a coercion mismatch in a draft.

## 20:35 UTC · Orientation and the wall

[StripFace](../lean/oblique/RadiusStripFace.lean) fits
each pair into the actual half torus including wall
links. Add these inequalities over families by applying
the reflection argument to the sum in the exponent.
[axis_bound](../lean/oblique/RadiusStripAxis.lean)
holds for any chosen axis and any finite list of face
orientations whose origins are in its zero plane. The
cost doubles in the exponent when the list is spread
over that axis. Logs RadiusStripFace.h6aerp5o,
RadiusStripPlane.ss8dfowr and RadiusStripAxis.q97po_tw.

## 20:37 UTC · A single exponential moment

The product bijection in StripBox and induction in
StripFour show that a single exponential at β/32
is controlled after four axes by the pressure at β/2.
[face_exp](../lean/oblique/RadiusFaceExponential.lean)
proves E exp(β·energy p/32) ≤ exp(3500) when N is
even and β≥0 with β/2≤2^N. Logs RadiusStripBox.9vejf3jo,
RadiusStripFour.adhzu_66 and RadiusFaceExponential._402q0ms.
Use convexity to cover the signed energy contrast, then
apply the tail shift at 3500 for a polynomial bound.

## 20:40 UTC · Separate the two sources

Terminology correction. WilsonMarks defines mark as a
difference of four plane energy averages. ObliqueWilson.pair
uses that source. It is distinct from the off-diagonal
Shear.clover entering V and Averages.raw. Corrected the
GaugeLocal comment and the descriptions above to specify
the first observable. The proof statements are unchanged.
The old pressure batch will be checked as part of the
next batch because the source hash changed.

RadiusFaceTail.6xcyfgey gives a bound on E exp |f| stable
under signed averages. This directly applies to the
energy contrast scaled by β/128. For shear, the existing
WilsonShearEnergy.coupling_bound already proves a sharper
second moment uniformly, without the pressure condition.
The new target there is exponential integrability, including
a bound on the discarded part after truncation.

## 20:41 UTC · Signed averages and the loop orientation

Logs RadiusGaugeLocal.f2lqcb2t, RadiusMarkTail.ais1vxoh,
RadiusShiftSquare.mk53eymr and RadiusColdPair.cyl0d71y.
The mark tail probability beyond 128(3500+r)/β at
positive β is at most exp(−r). Shifting the scalar
square at 3500 gives a second moment ≤3502² in these
units and an absolute product bound by the same argument.
[flip_plaquette](../lean/oblique/RadiusOrientedEnergy.lean)
turns the first edge by exchanging its axis with time,
reflecting, and exchanging back. Reversing the loop
covers the other edge. Log RadiusOrientedEnergy.wgq22j8l.

## 20:43 UTC · Exponential moment for the shear itself

[OrientedTail](../lean/oblique/RadiusOrientedTail.lean)
covers all choices of forward and backward edges.
[dot_defect](../lean/oblique/RadiusShearDominate.lean)
bounds |contraction x y| by defect x + defect y using
the SU(2) norm identity. Pass through the two alternating
averages for each term, then sum the two terms. Thus,
on the original N=2B Wilson law if 0≤β and β/2≤2^N,

    E exp(|β·Shear.clover/128|) ≤ exp(3500),
    P(β |Shear.clover| ≥ 128(3500+r)) ≤ exp(−r).

[ShearTail](../lean/oblique/RadiusShearTail.lean).
Logs RadiusOrientedTail.i5u0ntil, RadiusShearDominate.wm7wr2kn
and RadiusShearTail.pu1y_8g7. In particular this controls
the large local values in units of 1/β. There is no
estimate of their signed response to a far insertion yet.

Independent check with integer transfer matrices via
tr(T^m A^(N−m)), without using lattice reflection code.
boardcheck.py SHA-256 73a2a3c27589dcfb50feb6a1e3dc13d48644341239e00ad5f63f5f7a5b99d678.
Logs boardcheck-preflight.log, boardcheck-lock.log,
boardcheck.log. All 12400 inequalities through N=50 passed
for two noncommuting symmetric choices of T against A.
For the one-sided weight T=diag(2,3,5) A, B=1,
A=[[2,4,1],[4,1,7],[1,7,3]], the split 0,1 would require
286225 ≤ 282072. Pairing the adjacent copies avoids this
failure. This is a diagnostic for general reflection,
not a counterexample on the Wilson law. Lowering process
priority was denied again, the diagnostic completed.

## 20:44 UTC · Replay of pressure and local moments

Pushed f6097706f. Log
suite-CellMoment-d2a6664d50ece184722ad1b1c2e34d5361aeef94.txt
SHA-256 261356be1a8815a5c89ee8950cd581a7aec30dd328f098c8d8f8bc2fcda240ed.
35 modules, 127 reports including the pressure batch
with the source description correction. Lean kernel
replay passed, 1434 cumulative sources and 4184 reports.
Joint import on 244 modules with 730 signatures passed.

Try to control the change of the correlation at any
separation after clipping both scaled insertions at
2(3500+r). This can isolate a bounded-observable
mixing question, but still needs a dynamical estimate.

## 20:47 UTC · Weighted clipping loss

[ClipMoment](../lean/oblique/RadiusClipMoment.lean)
sets X=(β/128) Shear.clover, Y=Band.clip(3500+2r,X)
with r≥0. The residual obeys Q(X−Y) ≤ 4 exp(−2r)
and Y stays in oddSlab. The generic oddness proof
avoids a timeout from expanding the concrete clover.
Polarize V with (X+Y) ± z(X−Y) at z=16 exp(r).
Both observables are odd, so their two diagonal costs
can be controlled by the inverse distance estimate in
WilsonShearDecay. The other term costs Q(X+Y)≤1016
by WilsonShearEnergy. [clip_distance](../lean/oblique/RadiusClipDistance.lean)
gives

    D(t) |(β/128)² V(clover,t) − V(Y,t)| ≤ 510 exp(−r),

where D(t)=t−7 on 8≤t≤B and 1 elsewhere. Same even
torus, β≥0, β/2≤2^N. Logs RadiusClipMoment.2tqz17jy,
RadiusClipIdentity.6j6dizkh, RadiusClipWeighted.tm13vlf7
and RadiusClipDistance.engt8tnw. The bound is absolute.
The clip is identically the identity if β/64≤3500+2r
by WilsonShearContact.bounded. In particular a threshold
chosen to pay for field normalization may be vacuous.

## 20:48 UTC · Check of the clipping estimate

Independent diagnostic clipcheck.py SHA-256
dd8b3a7ece9340e1ce4be00ad923fdd570da41028f20ffb2f7011a5604fe96ab.
Logs clipcheck-preflight.log, clipcheck-lock.log and
clipcheck.log. Summed exact two-state Markov probabilities
on a circle with a signed rare increment of size 3540.
All 3402 comparisons passed, using 3 as an upper bound on
e in the direction that strengthens the diagnostic. Both
active and inactive clips. A check on the inequality in
a toy model only. Lowering priority denied, job completed.

## 20:48 UTC · Replay and many sites

Pushed effab6243. Log
suite-ClipDecay-157ef6718082f326c3dffabaf4d31060ddfdb46b.txt
SHA-256 b18303745d8ee2f8018471649e63801ffc88004916ebba3cb3dd710bbcfd9910.
Kernel replay passed for four modules with 14 reports.
1438 cumulative sources, 4198 reports. Joint import passed
for 248 modules with 744 signatures.

A union bound on single-site tails does not control many
bad sites on a connected set. Try a full chessboard
inequality for arbitrary patterns along each axis. Use
the moment for any list of slice labels minus the sum of
the log moment per slice for each constant list. At a
maximizer over lists, either reflection doubles a half
while retaining the maximum. Thus any run of equal labels
can be extended by shifting a reflected list, until a
constant list attains the maximum. Apply this to the full
energy of six plaquettes at each chosen origin. The aim
is a cost per site, with no independence assumption.

## 20:50 UTC · Maximum under reflection

[fold_max](../lean/oblique/RadiusLabelFold.lean)
uses only reflection positivity applied to a difference,
after absorbing the penalty for each label into that
cell's exponent. The integral for the original pattern
is at most the arithmetic mean after copying the upper
or lower half to the other. A maximizing pattern stays
maximal after copying. Logs RadiusLabelHalves.k7n2s4lf,
RadiusLabelMoment.7zpneoe4 and RadiusLabelFold.wx93uwed.

## 20:53 UTC · A joint tail for arbitrary adjacent sites

[label_bound](../lean/oblique/RadiusLabelMaximum.lean)
follows by extending a constant run to half the period
and reflecting. Each copied half then has the same label.
One slice selection enters each label and the six face
energies at an origin are charged together. Freezing four
successive coordinates in [selected](../lean/oblique/RadiusSiteBound.lean)
reduces to the pressure inequality. For every finite set
S of sites in the even Wilson torus under the pressure
condition, write A_S for the sum of the positive
plaquette energies with origins in S. Then

    E exp(β A_S / 32) ≤ exp(3500 |S|),
    P(β A_S ≥ 32 (3500+r) |S|) ≤ exp(−r |S|).

In particular the second bound applies if every one of
these sites is above the local threshold. No separation,
decoupling or change of boundary law is required.
[SiteTail](../lean/oblique/RadiusSiteTail.lean). Logs
RadiusLabelMaximum.2i24m6b3, RadiusSiteBill.xmsyay1d,
RadiusSiteCell.depdk3f3, RadiusSitePattern.f2qujib_ and
RadiusSiteBound.bnnou9kr, RadiusSiteTail.cq6lw1yc.

## 20:55 UTC · Walks of high action

Logs RadiusActionRoute.4xp_2d2u and RadiusLongRoutes.eupeg2_q.
Encode a k-step nearest-neighbor walk from a fixed origin
by its eight choices at each step. Even with loops,
the probability there is such a walk visiting at least
m distinct sites, with β times the average local action
on those sites at least 32(3500+r), is at most
exp(3k−rm) for r≥0. [hot_path](../lean/oblique/RadiusLongRoutes.lean)
gives exp(−r(k+1)) at threshold 32(3503+r) for simple
paths all of whose sites have high local action. To
compare with the observable, bound the absolute product
of two scaled shears restricted to this event.

## 20:57 UTC · Price of deleting events

[rare_product](../lean/oblique/RadiusRareSquare.lean)
and [delete_event](../lean/oblique/RadiusRareShear.lean)
pay at most (2(3500+u)²+8) exp(−u) for deleting any
measurable event of probability ≤exp(−u) from the signed
pair of X=(β/128) Shear.clover. Integrate the shifted
square on the restricted measure first. These are
unnormalized retained integrals. No assumption on the
locations or dependence of the event. Logs
RadiusRareSquare.bxt93pv8 and RadiusRareShear.3x34c53_.
Compare to the scaled lag at time one, since the
continuum normalization is not bounded here.

## 21:01 UTC · Comparing to the physical reference

Logs RadiusRareScale.kcm5vwlb, RadiusRareRoutes.rryt8znt,
RadiusRareCompare.kx_2kw9_. For the actual scaled
correlation s at the reference separation, assume
exp(−u) ≤ s and event probability ≤ exp(−2u), u → ∞.
The two normalized readings differ by at most
(2(3500+2u)² + 8)exp(−u) uniformly in lattice distance.
[kept_limit](../lean/oblique/RadiusRareCompare.lean)
retains every fixed dyadic limit under Local and a
positive continuum reading. [routes_negligible](../lean/oblique/RadiusRareRoutes.lean)
works with u=k+1 for simple k-step paths anywhere at
mean threshold β A ≥ 32·3506 per distinct site,
provided N⁴ ≤ exp(k+1) in addition to the pressure
and reference conditions. This union bound may be
vacuous if k ≥ N⁴. No claim of an unconditional lower
bound on s or of retained reflection positivity.

## 21:02 UTC · Gap test on the retained fields

[kept_iff](../lean/oblique/RadiusRareLag.lean) transfers
the cofinal dyadic price both ways via equality of
physical limits, allowing an increase of the constant by
one. [gapless_paths](../lean/oblique/RadiusRarePhysical.lean)
forces violation at all sufficiently large dyadic indices
and then all sufficiently fine meshes for every constant,
even after removing fields with any such long path.
It requires the same physical hypotheses as the sparse
test plus Visible L k. The converse uses spectral support.
This leaves the price on the remaining configurations open.
Logs RadiusRarePassage.wn7paktu, RadiusRareLag.uu_grgvy
and RadiusRarePhysical.763txbxq.

Independent check of the combinatorial inequality only.
Exact matrix products for every three-label string,
periods 2,4,6,8, gave no failures among 7380 cases with
symmetric positive-entry integer matrices that need not
be positive semidefinite. Replacing two by a nonsymmetric
matrix and its transpose gave 6,78,726,6558 violations
respectively. Scratch labelcheck.py SHA256
e17553e4fd400017375fdb877f9027cd69f6c3776d115271344a14cd03fc94c8,
log/labelcheck.log. Priority adjustment denied, memory
guard and numeric lock used. This does not test Wilson
matching or construct a physical theory.

## 21:03 UTC · Combined check

The first combined build failed where the simplifier
elaborated slide differently. See log/HotPathBatch.failed1.log
and suite-HotPath-4696f979ab654b20492dd9d8e48322bba16856bb.txt.
Apply translation invariance directly. The changed file and
its dependents passed individually. New log suffixes for
RareShear through RarePhysical in dependency order
2cng5165, 27z3sxbe, __ybn882, heoukjjf, 17iznymn,
04bqvd_6, iie97fwu.

## 21:06 UTC · Local fluctuation at weak coupling

Pushed 71b162ea0. Log
suite-HotPath-91a29fe49bbf668f170e13399b4ef5da14ad5ded.txt,
SHA-256 9d65ca75e629e21b9bb54749af1c0b02aef118b29f89e3c23254cde9bb1108bc.
19 modules, 63 reports, kernel replay and joint imports
passed. 1457 cumulative sources with 4261 reports.

A one-sided exponential tail on β clover permits a
vanishing observable. Test whether there is a Wilson
lower bound at this normalization for the actual
off-diagonal clover, even conditional on the other
links. Prior single-link variance in the search recorded
in gap-mech-carry-astra62, and the operator upper bound
of WilsonShearPlane, do not directly give this mixed
response. Vary precisely the lower and upper links u,t
of RadiusOrientedClover, each by a spin of sine of order
β^(−1/2). A mixed difference kills every nuisance term
depending on at most one of the two links. The nine
possible remaining contractions should have squared
sum at least one after removing the common sine factors.
Transfer the resulting 36 alternatives to the original
Wilson law using the log-density second difference on
one link at a time. This would control short fluctuations
only, without a long-distance conclusion.

## 21:08 UTC · Independent check of the two spins

Scratch dualcheck.py SHA-256
d972fc61ab709923991a4d42fa20459da2ff795b904dabcfc4407f419cb463c5.
Multiplied integer quaternions along the elementary
loops of the actual clover. In common denominator D
for the links, the unnormalized sum of dot products
is 16 D⁸ times the observable. For N=4,5,7, sines
2k/(k²+1) with k=3,20,50, 14 fields per case including
the identity, computed the nine double differences.
All 126 squared sums divided by sin⁴/16 were in [1,3].
No equality at the lower endpoint in these samples.
No sampling of the Wilson law. Preflight, memory guard
and lock used. Priority request denied. Output
log/dualcheck.log. The individual Lean checks are
queued behind a shared-machine build.

## 21:12 UTC · Consumer for the conditional floor

Aim to turn the pointwise estimate into a lower bound
on every signed combination along one temporal line at
even spacing. For the mark at time four project onto
the planes at three and five. [screen](../lean/oblique/StapleWalls.lean)
would make its residual orthogonal to the entire
complement of that open slab, including all other
even translates and their plane forecasts. A prediction
from those planes does not use the time-four link. The
two-link floor should force a positive residual norm.
Translate that one decomposition and use orthogonality
to retain the sum of squared coefficients. In particular
the even susceptibility chi should stay positive in
these units. Finite local noise alone still permits a
slow reflected component.

## 21:13 UTC · Quaternion frames

[resolve](../lean/oblique/RadiusNoiseFrame.lean) rewrites
a trace pairing as a real four-coordinate dot product.
Sum the squared contractions between two such frames
to get three. Dropping one row and column costs at most
two in total. [nine](../lean/oblique/RadiusNoiseRows.lean)
and [mixed_signed](../lean/oblique/RadiusNoiseMixed.lean)
therefore bound the response to nine mixed differences
from below. Logs RadiusNoiseFrame.b5txc4_f, RadiusNoiseRows.ue4nymkd,
RadiusNoiseTurn.da2htzsx and RadiusNoiseMixed.2tbiauno.
Checking substitution in the full Wilson observable.

## 21:18 UTC · Cost of changing the links

[cover](../lean/oblique/RadiusNoiseCover.lean) passes.
Take L=max(1,β) and sine y with 80 L y²=1. For any
measurable prediction with vanishing mixed differences,
each field is sent by at least one of the 36 moves to
an error of magnitude ≥1/(3840 L). For the single-link
rotations R, the product of forward and backward weight
ratios is at least exp(−2) ≥ 1/9. For S contained in a
measurable invariant K, [preimage](../lean/oblique/RadiusNoisePreimage.lean)
bounds P(R⁻¹ S) by 9t P(S) + P(K)/t at any t>0. Logs
RadiusNoiseSource.3n3ddoza, RadiusNoiseCover.mgqiyold,
RadiusNoiseLikelihood.m53udbl_, RadiusNoisePreimage.e17dk8nr
and RadiusNoiseMoves.10omuhb7.

## 21:18 UTC · Conditional prediction error

[conditional](../lean/oblique/RadiusNoiseFloor.lean) and
[cost](../lean/oblique/RadiusNoiseSquare.lean) hold for
every β≥0 and N≥4. For the clover based at e₂, fix the
two links in direction one based at 0 and e₂+e₀. A
prediction F with zero mixed differences in those two
links may depend arbitrarily on every other link.
On any measurable event invariant under the two link
rotations, the fraction with

    max(1,β) |clover(e₂) − F| ≥ 1/3840

is at least 10⁻¹¹ if the conditioning event has positive
probability. Use t=100 and 100000 in the two preimages.
Their additive errors are 19/1000 together before
multiplying by 36. Thus for continuous predictions the
unconditional mean squared error in the same scaled
units is at least c = 10⁻¹¹/3840². Taking F=0 gives
a nonvanishing local second moment at weak coupling.
Logs RadiusNoiseProbability.to2fk8v8, RadiusNoiseFloor.ice0qtyv
and RadiusNoiseSquare.bnu1tngd.

## 21:21 UTC · Orthogonal errors

The combined check at tree 020a163c7df45f687bc1e4104a693e35e6e1db4e
stopped before Lean. Three follow-up source files were
on disk outside the index. Check the entire group together.
The cell proof hit a reduction timeout. Separating the
geometric membership statement from the generic three-slice
support proof fixed it without a larger budget.
[error_outer](../lean/oblique/RadiusNoiseCell.lean) gives
orthogonality to every exterior function. On the even
time line both the observable and the forecast error pair
with the translated errors by the same diagonal matrix.
Logs RadiusNoisePrivate.sna9_8xl, RadiusNoiseCell.590fmfgh,
RadiusNoiseOutside.1j8nkv83, RadiusNoiseSpacing.ydih20_w
and RadiusNoiseDiagonal.00us86y2.

## 21:23 UTC · Two-sided bound on the even time line

Let N=2B≥8, β≥0 and X_i = max(1,β) clover(2i).
[centered and variance_bounds](../lean/oblique/RadiusNoiseLine.lean)
give, for every real coefficient vector a of length B,

    E Σ a_i X_i = 0,
    (10⁻¹¹/3840²) Σ a_i² ≤ E (Σ a_i X_i)² ≤ 132710400 Σ a_i².

Use the two-plane error as an orthogonal component
at each site along this time line. Translate the whole
sum back by four. For the upper bound extend by zero
on the odd times then use the previously established
row and coupling estimates. The normalized susceptibility
[Noise.susceptibility](../lean/oblique/RadiusNoiseTime.lean)
inherits the same positive lower bound. These are
bounds for the ordinary covariance matrix. They
do not supply a spectral gap of the transfer operator.
Long noncontact correlations are those of the forecasts.
Logs RadiusNoiseSum.6szqiqt6, RadiusNoiseTime.rt6lo1ld,
RadiusNoiseCeiling.e773ymuo and RadiusNoiseLine.llglvxv2.

Independent check in finite chains, scratch gridcheck.py
SHA-256 563607540aad4275c349aec50fb812f0fc9b61f487fdb7aa17591fc431f65a0d,
log/gridcheck.log. For three binary transfer matrices
and periods 8,10,12, enumerated every configuration.
Subtracted the exact conditional mean of the observable
(right−left)(1+2·center) given its neighbors. In all
nine cases the residual row paired with itself and
with the original row gave the same strictly positive
diagonal, zero off that diagonal at even spacing and a
nonzero nearest residual product in expectation.
The squared sum bound passed with alternating unequal
coefficients. Preflight, memory guard and lock used.
Lowering priority denied. A check on the projection
mechanism only.

## 21:26 UTC · Back toward shorter times

Pushed 579214b89. Log
suite-NoisePair-2ea1ebc40885c5663498721ff48d420afa534e45.txt,
SHA-256 d2065fbd66a14e20a0522258603ca64271ff2b9dd4da8b7ead80f4ee7cfacc1c.
Kernel replay passed, 21 new modules with 61 reports,
1478 cumulative with 4322. Joint import passed for
288 modules and 868 signatures.

The ordinary variance contains a contact contribution.
Does it dominate even the variance of a full unit-time
average at the normalization required by the match?
Earlier.earlier assumes aligned clocks. ArmShrink
uses that input with a stronger lower bound. For each
fixed k back up by Earlier.offset k i times the actual
thin row spacing. The resulting integer need only land
at tick k in the physical limit. The polynomial
minorant should give a one-sided estimate there, with
no exact spacing assumption or measurements earlier
than the short band. Use the continuum shell growth
and the inverse-distance bound for the scaled clover
to test whether the reference is little-o of 1/step.

## 21:27 UTC · A one-sided estimate without alignment

[Drift.earlier](../lean/oblique/RadiusBackLimit.lean)
holds for every fixed k under Thin. If c V(1) is
strictly below V(tick k), there is an integer half-lag
a_n with 2 a_n times the mesh spacing tending to
tick k, whose lattice correlation eventually exceeds
c times the reference. No rate for this convergence
is used. The order i is chosen using Earlier.prior
and the cofinal grids. Only coefficients numbered
through 2i+1 are needed. Clock identity
Earlier.offset k i · tick(k+i) = 1 − tick k
makes the backed-up position positive for large n.
The exact identity of lattice indices then holds in
the selected row. Logs RadiusBackClock.f5u_8lj7,
RadiusBackOrder.h_yb71x4, RadiusBackLimit.sscg93sh.

## 21:31 UTC · Reference loss

For every fixed k the shell estimate gives growth
at least tick(k)⁻⁴. Use a strict tick(k)⁻² lower
target to pass through the finite minorant. At the
resulting integer a_n the even-time estimate gives
a_n times max(1,β)² times the raw reading ≤ 33177600.
Eventually tick(k) step < 2a_n. Consequently step
times the scaled reference at time one tends to zero.
This holds with Local and positive continuum V(1),
without knowing the field normalization or its rate.
[negligible_ref](../lean/oblique/RadiusBackDecay.lean).
Logs RadiusBackGrowth._c9wn4_l, RadiusBackBound.0mfj24dt,
RadiusBackDecay.i41aohkv. Finite signed weights whose
sum on any subset of cardinality ≤ M step is one
satisfy M step times ordinary variance ≥ floorCost.
RadiusBackVariance.o3v0kctr. The variance here includes
the same-time terms.

## 21:33 UTC · Normalized variance diverges

[variance_escape](../lean/oblique/RadiusBackEscape.lean)
shows Q(assembled)/ref → +∞ for any such sequence with
fixed positive M. This includes equal weights over one
unit of physical time at one spatial point
([line_escape](../lean/oblique/RadiusBackMean.lean)).
It precludes a uniformly bounded ordinary variance
argument for that normalization. It says nothing
adverse about the separated reflection norm, the
mass gap, or averages smeared also in space.
Lean logs RadiusBackEscape.n0uk6yck (ambiguous step),
RadiusBackEscape.d6_3t43q (qualified),
RadiusBackMean.rph7whb8 (summand inference),
RadiusBackMean.hzosjg4d (explicit function).

Independent integer calculation in backClock.py under
the session scratch root, SHA-256
5cf87d6e5b036881935ba5d78bfb964529b3f0b39e9774d751177ae1e399a2f8.
Direct binomial expansion with common denominators on
99 periodic data rows x^t + x^(N−t) with half-step
not divisible by the continuum grid denominator
passed the lower test. Among 48 scalar cases including
x > 1, 16 odd minorants were negative and increasing
degree by one to even failed 15 times. Model checks
only. Logs backClock-preflight.log, backClock-lock.log,
backClock.log. nice denied the priority change.

## 21:33 UTC · Projection onto neighboring slices

Pushed 6791d31b0. Log
suite-BackPrice-fea89952442bfbed2db1ce1439ba06755a028513.txt,
SHA-256 b5f551a7cca2d0a0ca23fca2ebf39236fff64d29087ea39acbf5addbfc56ef6f.
Kernel replay passed for nine new modules, 20 reports,
1487 cumulative with 4342. Joint import of 297 modules
passed with 888 signatures. Next test whether projecting
out the diagonal noise leaves *every* separated reading
unchanged and what the retained variance must satisfy.

## 21:35 UTC · Consecutive time slices

[kept](../lean/oblique/RadiusPredictOff.lean) proves
the separated identity, including odd displacements.
[drop](../lean/oblique/RadiusPredictDrop.lean) gives
the exact variance difference for signed even trains,
with a uniform lower bound after scaling. Lean logs
RadiusPredictOff.brcq_7tb and RadiusPredictDrop.3gpkw2pd.

A difficulty with using even residuals on consecutive
times is a contact with each adjacent clover. A possible
resolution is to split each adjacent clover at its base
time. The half pointing inward reads just that plane and
the central one. Its electric loop does not move along
axis zero. Its magnetic loop never leaves the adjacent
plane. Thus it misses the central private link at spatial
offset e₀. Include those halves in the local variable
before conditioning. This should allow arbitrary odd
coefficients in the even lower estimate, and then the
reverse by translation.

## 21:38 UTC · Neighbor geometry

[petals](../lean/oblique/RadiusConsecutiveSplit.lean)
and [petal_agree](../lean/oblique/RadiusConsecutivePatch.lean)
are verified, including the sign and factor of four.
The exact support is bounded by the union of the base
plane and the part of the neighboring plane with
coordinate zero in direction 0.
[inward_private](../lean/oblique/RadiusConsecutiveInside.lean)
now confirms that the mixed rotation test vanishes
for both inward halves. Logs RadiusConsecutiveSplit.drwqc4yl,
RadiusConsecutivePatch.hucr1ued (edge name collision),
.yzrxq0_y (qualified), RadiusConsecutiveInside.k4iu5oa8,
.vg9y8ea2, .d6dognwz, .rscnyv4s (failed simplification
with two definitionally equal types of link values),
.5if4xtu2 (specialized the identity from G.Carrier,
unused NeZero), .f300uaf7 (clean).

## 21:40 UTC · Sum of cell residuals

[bundle_cost](../lean/oblique/RadiusConsecutiveCell.lean)
holds for all three coefficients and every predictor
reading outside the center plane. Errors after
conditioning each such bundle on the neighboring
planes are orthogonal to all other even translates,
including when they share a plane. The sum of the
individual error variances is at most the variance
of the full sum. Thus
[packed_floor](../lean/oblique/RadiusConsecutiveLower.lean)
controls the sum of the squares of the central
coefficients with *no* restriction on the other
two trains. Logs RadiusConsecutiveCell.gt1i24rx,
RadiusConsecutiveResidual.dqa618wm, RadiusConsecutivePack.7yr8ianr,
RadiusConsecutiveLower.jkpxemw9 (unused instance),
._tv8ocxv (clean).

## 21:43 UTC · Independent check and a four-dimensional candidate

The seam permutations pass in RadiusConsecutiveCycle.skrn_5rs.
The next compile waits behind a shared Lean job. Direct
signed path enumeration in parity.py, SHA-256
51e3f9e0223ac5a6f1da0fde1bf47a9a34a33e9137701d2eec906f132644dfb5,
uses exact Hurwitz unit quaternions and all four plaquette
orientations. On sides 8, 10, 12, both parity assemblies
agree with the full sum. Each of 180 changes agrees
with the change of its single cell, 147 nonzero. Logs
parity-preflight.log, parity-lock.log, parity.log. nice
denied lowering priority.

A different link pair may isolate a clover even among
all four-dimensional translates. Choose outgoing
direction 2 at +e₁ and direction 0 at −e₁. Only a
direction-1 term can contain both. That requires the
base to have time and coordinate 0 both zero and
transverse coordinate 1 within one step of both +1
and −1. On side 4 there is another candidate at 2.
All sites checked explicitly for sides 4 to 8, unique
on the last four volumes only. Eighteen mixed frame
tests passed at the origin. Next prove uniqueness and
obtain a lower bound for the conditional variance from
refreshing one of these sites given all the others.
Summing the inequalities will require controlling the
overlap of conditional residuals. Local.delta_local
should make distinct ones orthogonal beyond finite range
for a sum of local clovers, regardless of the background
correlation length.

## 21:46 UTC · Period seam

[turn_twin](../lean/oblique/RadiusConsecutiveParity.lean)
is verified, as is the grouping of all inward halves
with their centers. The second parity estimate follows
by translating one step and rotating one train through
the seam. Lean log RadiusConsecutiveParity.fy6iwmry.
During the wait I drafted the four-dimensional mixed
difference calculation. For the selected pair the
term at the origin has orientations (+,+,+,−),
electric and magnetic plaquettes both traverse their
selected edge backward. Predicted signed coefficient
−1/16 to check by Lean.

## 21:47 UTC · Entire temporal covariance

[full_floor and full_ceiling](../lean/oblique/RadiusConsecutiveBounds.lean)
are verified. On every periodic SU(2) Wilson lattice
of side N = 2B ≥ 8, β ≥ 0, the linear combination
with arbitrary real coefficients aᵢ at times 4+2i
and dᵢ at times 3+2i, 0 ≤ i < B, of max(1,β) times
the off-diagonal clover has zero mean. Its ordinary
variance is between (floorCost/2) and 265420800
times the sum of all squared coefficients. Here
floorCost = 10⁻¹¹/3840². This is a uniform contact
bound and does not estimate the separated spectrum.
Logs RadiusConsecutiveBounds.k9hompt1 (unused instance),
.ev979tjn (clean).

## 21:49 UTC · Consecutive batch verified

Pushed 934cc72d0. Kernel replay passed for 12 modules
and 36 reports. The cumulative scoped check covers
1499 modules with 4378 reports, joint import 309
modules with 924 signatures. Log
suite-AllParity-3e09885a0723a30824c7f919093b84767fed7b94.txt,
SHA-256 63638a6a240eba757a01eee2148183995cd3d8601f23cdfc90a92e9f00dedbf8.

## 21:50 UTC · Uniqueness in four dimensions

[only_one](../lean/oblique/RadiusPinUnique.lean)
now gives exactly the base site, both directions and
all four signs, on side N ≥ 5. Subtracting transverse
coordinates forces the two offsets to be +1 and −1.
No nonzero positive integer ≤ 4 is zero mod N.
The other two edge directions then fix the signs of
the starting edges, and the base is determined. Logs
RadiusPinGeometry.au7fk2u5 (branch syntax), .4wjdr2kq,
RadiusPinUnique.t6xcsecl and RadiusPinLinks.pk9dphkg.
A single outgoing site should suffice to bound the
mean square if the other selected link varies freely
inside the pointwise mixed test.

## 21:54 UTC · Counting nearby residuals

A single translated projection can use Patch.mask at
the origin, which is invariant under Fold.mirror.
For an insertion at x translate its projection test to
the site x+e₁. For a clover with coefficient c(x) the
two-link difference of that residual should be c(x)
times the single-clover difference. For the sum, a
change of a distant site leaves the conditional
density at an omitted origin unchanged when it lies
outside Local.nbr 0. If the same two sites cannot
enter a common clover either, the residuals should be
orthogonal. Retain a finite multiplicity in Bessel's
estimate even when all requested coefficients are
nonzero.

Independent test for the overlap argument while the
Lean worker is occupied. Exact enumeration on three
inhomogeneous binary cycles of lengths 7, 9, 11 with
nearest-neighbor interactions and signed three-site
terms. All 58 unordered pairs of errors at distances
above two were orthogonal. Every distance-two pair was
nonorthogonal. The sum of conditional variances divided
by the raw second moment exceeded one on each cycle,
but was below five as required by the overlap estimate.
This is a check on the general Hilbert space argument
only. Script condfour.py, SHA-256
d14da7cefae4932880772fde68e0f5fcf0857078d3998b3e8d825e1c06af97cf.
Logs condfour-preflight.log, condfour-lock.log, condfour.log.
Memory guard used, nice denied.

## 21:55 UTC · Draft for the full field

Nineteen modules from RadiusPinGeometry through
RadiusPinField on disk. Only the first three are
individually verified as of this entry. For the overlap
set use the union of Local.nbr 0 with differences
of the radius-one coordinate box. Cardinality at most
25 + 81² = 6586. The candidate cost per squared
coefficient of the scaled shear is floorCost/6586.
Next use WilsonShearTorus.spacetime for the other
direction when β ≥ 1 and WilsonShearRefinement.escapes
to test the consequences at the smeared normalization.

## 21:57 UTC · One term survives

[remote and single_piece](../lean/oblique/RadiusPinExact.lean)
are now verified. The two rotations annihilate every
other translate in the mixed difference. Exactly
−1/16 times the mixed difference of the (+,+,+,−)
contraction remains. Lean logs RadiusPinAction.t148_7xx,
RadiusPinExact.vlqo327w (sequence focus), .lqy_xkmw.
The holonomy product itself passed on the first attempt,
followed by a frame name collision in RadiusPinProduct.ns2h8xni,
then semireducible G.Carrier and SU in .hwdd9nz5 and
.gvyj5ksu.

## 21:57 UTC · A criterion for an arbitrary observable

[probability](../lean/oblique/RadiusPinMass.lean)
gives probability at least 10⁻¹¹ of magnitude ≥1/3840
in scaled units for *any* continuous observable with
the same two-link difference as the origin clover.
Both spins enter as inverses. Reversing both signs
keeps the mixed difference unchanged. Use the nine
squared frame entries and the 36-event upper cover,
charging each preimage through the changes of density
in the two different link directions.
[coefficient_cost](../lean/oblique/RadiusPinMoment.lean)
extends this to a quadratic bound for a multiple of
that response. Logs RadiusPinProduct.7sjx_df4,
RadiusPinChange._p6zuvcn, RadiusPinTransfer.uvd2bz8b,
RadiusPinObserve.1wlss7s6 (implicit type mismatch),
._obmdube, RadiusPinMass.pbx6kv7o, RadiusPinMoment.q2sflrqk.

## 21:59 UTC · Four-dimensional lower bound

[spacetime_floor](../lean/oblique/RadiusPinField.lean)
holds on the actual periodic SU(2) Wilson measure
for every N ≥ 5 and every β ≥ 0. The mean of the
weighted clover is zero. For *all* coefficients c on
the entire torus the variance of max(1,β) times the sum
is at least (10⁻¹¹/3840²)/6586 times ∑ c². Odd volumes
are included. Together with WilsonShearTorus.spacetime
this gives uniform two-sided bounds on even volumes
for β ≥ 1. No lower bound on separated correlations
follows directly.

[local_cost](../lean/oblique/RadiusPinCoeff.lean)
uses the residual obtained by projecting onto every
site except x+e₁. The omitted point is translated to
the origin for Patch.mask, whose permitted regions
must respect the exchange of axes 0 and 1. For two
sites outside one another's overlap set, the residual
of one ignores the other. This uses both the local
conditional density ratio and the support of each
summand. The residuals are then orthogonal. Sum the
remaining pairs over displacements, paying the two
squares separately, and test the sum of residuals
against 6586 times the original signal.

Lean logs RadiusPinErase.ao25a3cp (linear composition),
.9o8tfnlq, RadiusPinProject.pcnc_vqk, RadiusPinLocal.gqfxjnb4
(weight expansion), .3414ruar, RadiusPinCoeff.gfd9f18a
(ambiguous expand and function coercion), .g2vslvng,
RadiusPinBox.bjjoug0_, RadiusPinOverlap.kpnn9s65,
RadiusPinBessel.m9p67t3_, RadiusPinField.rfz6k6bf.
The issue for normalized averages is the ratio
β²/max(1,β)² if β approaches zero. Try to handle
this directly in the smeared separated upper bound
via temporal comparison for each pair of spatial
translates.

## 21:59 UTC · Four-dimensional replay

Pushed e55e7f7cc. Kernel replay passed, 19 new modules,
58 reports, 1518 cumulative and 4436 reports. All
328 session modules import jointly with 982 signatures.
Log suite-PinField-6dae4e35fba8cf15fdb85aeb7593b44b268880f5.txt,
SHA-256 06f322f1e0bc720145ca3db6a8255e10f2ea3ff34dde3737fe607e92c971210d.

## 22:01 UTC · At every coupling

[between](../lean/oblique/RadiusContactSpatial.lean)
and [small_mean](../lean/oblique/RadiusContactAverage.lean)
extend the small-β comparison to arbitrary relative
spatial displacements and positive averages. This gives
t⁴ max(1,β)² times the absolute raw positive-time
reading of Smear.spatial at most 64000² · 5374781568,
using WilsonShearProduct.pair_bound at larger β.
Under Smear.Match with positive shell V at one positive
time, [divergence](../lean/oblique/RadiusContactEscape.lean)
gives a⁴ Z² β²/max(1,β)² → +∞. The factor β² matters
near zero. This uses Smear.Match, which involves the
whole family of spatially averaged readings. It is
different from the earlier local raw matching premise.
Logs RadiusContactSpatial.v9ru_0rx, RadiusContactAverage._zhsymqh
(spatial name collision), .arqo_95k,
RadiusContactUniform.tftf4j2k, RadiusContactEscape.gaciwsan.

## 22:03 UTC · Conditional consequence for spacetime smearing

[smeared_escape](../lean/oblique/RadiusContactDiverges.lean)
now gives ordinary variance → +∞ for Zβ times any
signed clover sum with ∑ |c| ≥ m on some set of
physical volume ≤ M, for fixed positive m and M,
eventually. The set can move with n. Conversely any
sequence with bounded variance has absolute weights
tending to zero on every such sequence of sets.
Assumptions are Smear.Match and a nonzero shell reading
at a positive time. This is a restriction on an
unsubtracted Euclidean second moment. It does not
control the spectrum at separated times. In particular
divergent variance by itself does not imply failure of
tightness. Lean logs RadiusContactVolume.w9a8oo_g and
RadiusContactDiverges.pwtyj8jo.

Independent algebraic control in contactscale.py,
SHA-256 f81443b2071bcdd5d5374621d1af3971c945ad7345d9a43252c03f492eb780c3.
50 cases, signed product weights or uniform boxes
on sides 2 through 6 and five couplings each, using
identity plus the discrete time Laplacian as model
covariance. The raw matrix calculation agrees exactly
with the first-difference sum and the predicted lower
bound. Expanding volume can erase the divergence in
five controls. In four others dropping β from the
normalization changes a vanishing quantity into a
diverging one. No claim of a continuum match for
these models. Logs contactscale-preflight.log,
contactscale-lock.log, contactscale.log. Nice denied
the priority change. Memory guard passed.

## 22:04 UTC · Compatibility and a probability test

The combined ContactLoad check failed on an ambiguous
slide in RadiusContactSpatial, despite the individual
build. Log contact-first-batch.log. Qualified the two
Columns operations and rebuilt this source and its five
consumers. Logs in order .hlbam3bs, .kg2obn5e, .e0gartsc,
.5hq8to_s, .r07h2uji, .qddksquy.

New target. Suppose the sum F lies within r of a
constant b except on probability < 1/(2·10¹¹). Each
individual weight must be small by Pin.probability.
Test the sum of single-site residuals against F−b
clipped at twice r. Subtracting the clipped prediction
changes no pairing. Monotonicity makes the pointwise
product nonnegative. Whenever F is in the central
interval and a residual is large in the two-link
test, a definite product survives. Bound the norm
of the sum of residuals by the overlap inequality
and the number of clovers touching each site. This
could give failure of tightness even after deterministic
recentering, without a fourth moment assumption.

## 22:07 UTC · Spacetime variance committed

ef769e640 pushed. ContactLoad passed the scoped suite
on tree 241edda3ec9de8721c623218f83bee6cc58c5320,
1,524 heat and oblique files and 4,451 axiom reports
using the recorded prior batches. All six new modules
and 15 reports matched the joint build. Replay and joint
import passed for the new batch and 334 session modules
with 997 signatures respectively. Log in the same scratch
directory, suite-ContactLoad-241edda3ec9de8721c623218f83bee6cc58c5320.txt,
SHA256 1b42f2c3f4d9c63c4df0df3dc27c6a3a206322b92ef10fff10c4fe1be50f9832.

## 22:10 UTC · Two estimates for the clipped test

For F the full signed lattice sum, P_i its prediction
omitting site i, D_i=F−P_i and L=max(1,β), the new
TailBox and TailCost give

    L² Q(Σ D_i) ≤ (6586·81²·4147200) Σ c_x²

on the even periodic Wilson torus for β ≥ 0. They
use the support box after reindexing by i−v. TailEvent
and TailInside give for any center b, with i=x+e₁,
if Pr(|F−b|≥r) < 1/(2·10¹¹), then

    |c_x|/3840 ≤ Lr
    Pr(|F−b|<r, L|D_i|≥|c_x|/3840) ≥ 1/(2·10¹¹).

Here 5 ≤ side. TailCap and TailPair show the nonnegative
D_i (S(F)−S(P_i)) with S clipping at ±2r after centering
has a lower bound on this event. The clipped prediction
drops out of its mean by conditional orthogonality.
Individual Lean logs RadiusTail{Box,Cost,Event,Inside,Cap,Pair}
.93u2xqzh, .j_8qcujx, .a8jbn6im, .6l052m1d, .qq6jwq3j,
.g29pnrj2 in order. Failed development logs .wwdam4gl,
.q_g1xvnq, .xcy944yo, .qvnnaxr9, .eqq9s_ua include
the heartbeat limit on the translated event. Translation
is now separate and local_prob has an increased local
heartbeat limit. Next sum over i, compare to Q(S) ≤ 4r²
and test with an independent finite law.

## 22:12 UTC · Probability escaping every fixed interval

[Pin.short_interval](../lean/oblique/RadiusTailCollect.lean)
uses the sum of clipped pairings and Cauchy–Schwarz.
If a radius r > 0 interval centered at b misses less
than 1/(2·10¹¹) probability, then

    (Noise.floorCost/2)² Σ c_x² ≤ 4·Pin.totalCost·max(1,β)²·r².

This is finite lattice, SU(2) Wilson, even side ≥ 6,
β ≥ 0. No hypothesis of positive-time matching here.
[Contact.spread](../lean/oblique/RadiusTailSpread.lean)
applies it to coefficients Zβ c. Under Smear.Match
and a positive continuum reading, any fixed r > 0,
M > 0, m > 0 eventually give

    Pr(|Zβ Σ c_x clover_x − b| ≥ r) ≥ 1/(2·10¹¹)

simultaneously for every b and all signed weights of
absolute mass ≥ m in some region of physical four-volume
≤ M. In particular deterministic additive centering cannot
make these raw Euclidean random variables tight. This
controls the ordinary probability law. It does not rule
out a limit of separated Schwinger functions or prove or
refute the spectral gap. Individual logs RadiusTailCollect.hccz6q9_
and RadiusTailSpread.ybid5rpt passed.

Independent exact check on inhomogeneous nearest-neighbor
binary cycles, lengths 7, 9, 11, 20 center/radius settings
each. Enumerated every state, predicted by summing the
two relative masses and compared the direct pairing to
the fully subtracted one with rational arithmetic.
All 7,135, 29,590 and 128,012 qualifying triples respectively
met the inner-interval inequality. Negative control,
subtracting the clipped residual in place of the clipped
prediction, broke the mean identity in 130, 170 and 209
site/settings and had negative pointwise terms throughout
the three experiments. Diagnostic only. Scratch clipscore.py
SHA256 7dee57b7d86d4d594c840b04e6c55ea229b906ffd564e3d4c4b395a90750930a,
logs clipscore-preflight.log, clipscore-lock.log and
clipscore.log. Nice was denied. Memory guard passed.

## 22:13 UTC · Replay of the probability bound

Pushed 2041d909a. All eight sources and 23 reports
matched. TailSpread passed replay and joint imports.
Cumulative check of 1,532 heat and oblique files and
4,474 reports, including 342 session files with 1,020
reports, using the hashed previous results. Log
suite-TailSpread-1f0da97ea9bb6f07a5c2bcc166f3b5f4681dfa1b.txt
SHA256 29792285ed0db283b9e0a7b7c3cfdea887f366b2aa7fcf7e29fe40c9f7af81e3.
The gap route still needs control of the positive-time
ratios. A bound on the ordinary variance cannot directly
supply this estimate.

## 22:17 UTC · Extract a time channel before matching

Use the full lag k near physical time t in the original
mesh clock. Normalize the Wilson clover by its value at
the clock for time one. Define a zero quotient to be zero.
On times t > 1 positivity and decreasing order supply
a compact interval [0,1] without an input continuum law,
nonzero reading, width estimate or rate assumption.
Try countable subsequence extraction, the midpoint bound
to prove continuity and independence of rounding, then
Gram positivity for every finite collection of positive
times shifted by 1/2. Try to pass a single distant relative
drop to all signed quadratic forms in this channel.
A nonzero limit is a separate matter. A zero limit or
a single temporal sector does not meet the contract.

## 22:19 UTC · Subsequence extraction

[Channel.extract](../lean/oblique/RadiusChannelLimit.lean)
proved individually. It applies to every mesh. For all
t > 1 and every clock k with a_n k_n → t, on one common
subsequence the ratios C_n(k_n)/C_n(t_n(1)) converge
to the same function u(t). C is V of the raw clover.
No rate for the mesh, no time matching, no nonzero
assumption. Zero denominator yields the zero function
on that mesh index.

Normalize to [0,1] after the first reading. If a ≤ b and
there is room to double the displacement m times to
the left, the drop is at most 2^(−m) by midpoint convexity.
Clip finitely many exceptional terms per positive rational
time above one to [0,1]. Compactness of the countable
product supplies a subsequence. Every interior window is
then Cauchy from one fixed rational approximation for
each tolerance. Logs RadiusChannel{Bounds,Interior,Clock,
Window,Dense,Limit} ._r8rpsqe, .qa9f6fg8, .gn3g3r8u,
.m3avujfb, .j1a7i070 and .9chi4ifc. Next pass the entire
signed prediction matrix and simultaneous shifts.

## 22:21 UTC · Positive limiting matrices

[Regular](../lean/oblique/RadiusChannelRegular.lean),
[Matrix](../lean/oblique/RadiusChannelMatrix.lean) and
[Quadratic](../lean/oblique/RadiusChannelQuadratic.lean)
passed individually. Logs ._82m7akp, .swub2ctb and .aa75xgp5
after fixing a filter application in .12ny4j5w.
Each u is nonincreasing, continuous on (1,∞) and for every
finite set s_i > 1/2 with real coefficients c_i, the function

    H(t) = Σ_i Σ_j c_i c_j u(s_i+s_j+t)

is nonnegative and H((t+r)/2)² ≤ H(t)H(r) for t,r ≥ 0.
Try tilting by exp(mt). If one arbitrarily late unit drop
has rate ≥ m, log convexity down to the reference should
bound the tilt on the integer grid. This would bound
exp(mt) H(t) for all t. A bounded nonnegative midpoint
convex function on the half-line cannot increase. This
would give the full shift inequality on this sector.

## 22:24 UTC · Exact real-time shift bound

RadiusChannelGrid, Late and Envelope passed individually,
logs .7g3g_hpi, .cg58eixq, .p9wg9ji3. If at arbitrarily
large integer k and lattice indices on the subsequence

    exp(m) C_n((k+2)r_n) ≤ C_n((k+1)r_n),

where r_n=t_n(1) and both positions fit in the first half
period, backwards midpoint inequalities give a bound
exp(jm) u(j+1) ≤ 1 for every integer j ≥ 1. The finite
inequality also covers zeros. For m ≥ 0 the bound on
exp(tm) u(t+1+δ) is then exp(m) for every t ≥ 0 and
δ > 0. [Channel.shift_bound](../lean/oblique/RadiusChannelRate.lean)
now proves exp(hm) H(t+h) ≤ H(t) for all h,t ≥ 0.
The proof also gives this at m = 0 unconditionally.
The cancellation issue for signed sums disappears after
bounding every exponential tilt by its own finite constant
and applying midpoint convexity. Logs .irollizx and .p8scwfmq
after a power rewrite repair in .4lat3923. This rate is
for a restricted time channel. No bound at positive m is
known on the sought trajectory.

## 22:27 UTC · Two checks on one mesh

[Channel.criterion](../lean/oblique/RadiusChannelCriterion.lean)
is an equivalence without continuum matching. For some
δ,m > 0, for arbitrarily large lower cutoffs j, on
arbitrarily late mesh indices n, require both

    C_n(r_n) > 0,    δ C_n(r_n) ≤ C_n(2 r_n)
    exp(m) C_n((k+2)r_n) ≤ C_n((k+1)r_n)

for some k ≥ j with (k+2)r_n ≤ B_n+1. Here r_n = t_n(1).
These conditions are equivalent to existence of a
subsequence realizing a strictly positive continuous
u on (1,∞) with nonnegative signed forms and a positive
exponential shift rate on all of them. Necessity uses
a strictly smaller rate. The actual finite tests are
open. Even passing them would only control the single
time channel. No identification of the spectrum or
construction of spacetime fields follows here. Logs
RadiusChannel{Live,Converse,Select,Criterion} .8zhjy8x2,
.kppff9ru, .z1hawf4d, .bfay92cj.

Independent diagnostic temporal.py SHA256
1692865987b592cee996b33de93e76c86bfb724fcd03f6d88058c5f5f6f424b9,
logs temporal-preflight.log, temporal-lock.log and
temporal.log. Exact rational mixtures of powers.
Compared 2,880 signed limiting sums with spectral
squares. Checked 264 backwards implications and
36,195 finite modulus inequalities in periodic examples.
Controls. For F(t)=2^(−t)+2^(t−48), the ratio at 13
to 12 is 8388610/16777217. Yet c=(1/2,−1) at s=(1,2)
has H(1)=2 H(0)>0. The forward part cancels identically.
Thus a finite scalar comparison need not give a finite
signed one. With 2^(−t)+2^(−25), a fixed early pair also
misses the persistent tail. These examples concern the
test logic and are not Wilson realizations. Memory guard
passed. Nice was denied.

## 22:28 UTC · Channel replay and a concrete test

d3b482b9d pushed. The 18 new files and 53 reports
passed joint build and kernel replay. The 360 session
files imported together with 1,073 reports. Cumulative
scoped check 1,550 files, 4,527 reports using hashed
prior batches. Log suite-ChannelCriterion-ea7cfc9b19ffb67cde01fb1b8bad7d2083989583.txt,
SHA256 1c19d8845a8ed8dbcef6d55c5b3879ac7d483360e08dedc375d9db6a29fae5f6.
Only a log wording clarification followed.

Test the first comparison directly under 0 ≤ β ≤ 1/64000.
Write r=t_n(1), s=⌊r/2⌋. Compare 2r to 4s, and 2s+2
to r, so parity will not matter. Use the lag-three
lower bound to pay the return correction relative to
C(r), without any matching hypothesis. Seek an explicit
ratio bound of 5·4^(−s) on every refining mesh.

## 22:30 UTC · Uniform relative decay and collapse

[Channel.contraction](../lean/oblique/RadiusRelativeWilson.lean)
and [collapse](../lean/oblique/RadiusRelativeZero.lean)
passed individually. For every mesh, eventually every
index with β_n ≤ 1/64000 satisfies

    C_n(2r_n) ≤ 5 · 4^(−⌊r_n/2⌋) C_n(r_n).

The mesh requires β_n ≥ 0. No continuum hypothesis.
At every fixed t > 1 and on every clock tending to t,
the ratios to C_n(r_n) tend to zero restricted to such
indices. This includes the zero quotient convention.
Any nonzero extracted profile eventually leaves this range
on its selected sequence.

For a positive reference we can choose q ≥ 2 with
16000βq ≤ 1 and 1 ≤ q^(Ks) C_n(r_n) for a fixed K.
For β > 0 this uses the lag-three lower bound, with
the calibration q^15 β ≥ 1, propagated to 2s+2. At
β = 0 any q ≥ 2 is available. The long arc pays
q^((K+2)s) including the volume charge, so the relative
error is at most 4^(−s). The outward bound contributes
4^(1−s). Individual logs RadiusRelative{Seed,Anchor,
Return,Wilson,Zero} .4rt20cpe, .jbf_4vet, .yc3v0r57,
.v1i5opht, .pcy0f24i. Failed parser, rewrite, inequality
and filter attempts .ejy2599a, .ulneisy5, .1wxzh3iq, .e8aqp_qo.

Separate integer transfer-matrix check on periodic binary
chains at four couplings including zero, sides 46,74,94,128.
Checked 116 even and 108 odd reference positions. A tiny
constant kernel can satisfy a full finite exponential
upper bound yet violate doubling. Thus the absolute bound
is insufficient. Diagnostic only, ratio.py SHA256
c0d1bc0682140e1b81c0a86880d029c7d6a2c3bcb38732c82ff7b881690a4bb2,
logs ratio-preflight.log, ratio-lock.log, ratio.log.
Memory guard passed. Nice was denied.

## 22:33 UTC · Replay and physical connection

642cae2e9 pushed. RelativeWilson passed with five new
sources and ten reports. Cumulative total 1,555 files and
4,537 reports, with 365 session imports and 1,083 reports.
Log suite-RelativeWilson-20cc619e2509f4f55e506d4dbe015390b2a617ee.txt,
SHA256 48ef09b1600a24d8c2d988474dc09c55eaf4675904fbee0bbd160f4973e328e6.

Next compare an extracted profile to the FaceRay law.
The existing Local hypothesis recovers the dyadic values.
If exp((R_j−1)m) u(R_j) is bounded, FaceEdge.restrict
can read the measured lower edge. In reverse, a measured
edge bounds the tilted profile on the same sequence.
Test whether bounds on arbitrarily late samples control
the tilted signed forms in between by midpoint convexity.
Keep the distinction between the measured law and physical
spectrum. Examine both directions of that last implication.

## 22:35 UTC · Measured edge at every rate

Theorems in RadiusMeetingMaximum, Form, Heat and Edge passed
individually. Logs .3ctiyvcy, .9wcy_dsy, .7u6wjlfu,
.cfwht4hv. Corrected elaboration of IsMaxOn from
._danantx. [Channel.exact_rate](../lean/oblique/RadiusMeetingEdge.lean)
applies if the measured V is positive and V(t) ≤ A u(t)
at arbitrarily late times, u(t) ≤ B V(t) at arbitrarily
late times. A,B are positive constants and times may
differ. For each m, E ≥ m almost everywhere for that
law iff the signed shift bound holds at rate m, including
the nonzero and regularity clauses in Decay. Sufficiency
for E ≥ m needs only the first comparison. In the reverse
direction the tilted signed forms are midpoint convex and
continuous. Their arbitrarily late bounded values suffice
by maximizing on compact intervals and reflecting a
maximum to an endpoint. Positivity of measured V is not
a statement that the same finite lattice path is live.
Next prove the comparisons from Local and separately
pass to the physical statement with all hypotheses.

## 22:39 UTC · From local averages to the measured edge

Lean accepted RadiusMeetingUnit.gmytmoz7 (after .hpgy51x_
and .2bfe5e7b), Compare.lrzz243d and Axis.prsxls4r.
Under Local and V(1)>0, the native clock gives a strictly
positive reference eventually. For every extracted limit u,

    V(2^j) = V(1) u(2^j),   j ≥ 1.

This supplies both comparisons, with the same normalizations
for every j. A positive measured edge implies the axis gap
given the rotation and first moment domination. Now test
physical transfer with the exact assumptions on the net.

## 22:40 UTC · Physical transfer

Lean passed RadiusMeetingPhysical.nw23qtdk (after fixing
an unnecessary unfold in .xnpu4j7e), Test.m4oohibf.
[Channel.spectral](../lean/oblique/RadiusMeetingTest.lean)
uses the physical data, Local and the two raw Wilson tests.
The converse uses physical support too. This leaves all
the actual field and matching obligations in force.
Can the finite test be reduced? With positive V the
nondegeneracy check can be removed entirely. Extract
along any sequence satisfying the late condition or
any sequence failing a fixed comparison. Use the exact
measured characterization. RadiusMeetingLate.ft1z12qh
passed after the namespace fix from .lfegntvi. At a
tested nonnegative rate a drop at escaping times suffices.
Each strictly smaller rate passes eventually at **each**
fixed pair beyond the unit reference, along the full mesh.

## 22:41 UTC · One late pair and sharpness

[Sharp](../lean/oblique/RadiusMeetingSharp.lean) passed
._qwzv095 after replacing the complex normed space
exponential elaboration from ._163ipie with Real.continuous_exp.
[Single](../lean/oblique/RadiusMeetingSingle.lean) passed
.5k9grmc_. Given Local, V positive, m > 0, define r = tₙ(1)
and Cₙ(a) by Averages.raw. For each requested J look for
arbitrarily late meshes with **one** k ≥ J such that

    (k+2) r ≤ Bₙ+1,   exp(s) Cₙ((k+2)r) ≤ Cₙ((k+1)r).

This works for every 0<s<m iff the measured E≥m a.e.
Equivalently, for every such s and each fixed k≥1 the
test passes eventually. For the conditional physical
conclusion any one positive s with the escaping-pair
property suffices. Physical support is required here
only for the converse. No identification of the measured
edge with the size of a physical gap.

Independent rational control in edge.py, hash
d136211ffb2134165084922422d250f3879b076f90a2f4f05cd8421723cabe79,
edge{,-lock,-preflight}.log. Nice denied, lock released.
Signed pair sums agree with mode squares in 500 tests.
A weight 10⁻⁵⁰ at a slower mode first broke the sampled
bound at t=512. The single-mode mesh with ratio 1/2+1/(4n)
for n from 1 to 100 always fails at the limiting rate
and passes at ratio 51/100 starting at n=25. A finite
model diagnostic only. Neither Local nor the required
drop has been proved on a physical Wilson trajectory.

## 22:43 UTC · Construct a law

153e230b3 pushed. Cumulative checks on tree
4381b18ba039716b6c51c374825629a2e4429699 passed, including
12 new sources and 29 reports, batch replay and joint
imports. Total 1,567 files, 4,566 reports. Log
suite-MeetingSingle-4381b18ba039716b6c51c374825629a2e4429699.txt
SHA256 7d988bc37e0719b65b2fa59d9a9f11dc5e81a7ba2a554a290e207bc88342f7ea.

Next attack part of the construction problem without a
continuum input. Can we construct a positive spectral
measure representing *every* extracted Wilson clover
profile? Work with bounded functions on the positive
half line of nonnegative Hankel form, normalized at
zero. If translating by h and subtracting that translate
both preserve the cone, its extreme points should be
multiplicative. Try compact convex separation in the
product topology, then lift to measures via weak
compactness. Account for a possible lost mass at
time one. Aim at the exact edge for this constructed
law and clarify which field identifications are missing.

## 22:46 UTC · Extreme factors

RadiusLawHankel.z6_fs4ss, Split.4twegt1o, Unit.wyruxxsy,
Extreme.1cualhxj and Roots.0ogrf1oz passed. Earlier logs
.03uivmaf (unused simp argument), .r1gcio5e (underconstrained
reverse rewrite). For a bounded nonnegative Hankel kernel,
doubling the signed list gives midpoint convexity of every
shifted form, hence monotonicity by no_growth. Both T_h f
and f−T_h f then have nonnegative forms. Normalize each
by its value at zero, treating zero directly. At any
extreme point f of the family with f(0)=1, this forces
T_h f = f(h) f on the half-line. Compare f(1)^(nt) with
f(nt) via ceil(nt). No regularity at zero is assumed.

## 22:49 UTC · A path to full time matching

RadiusLawCharacter.durhjchk passed by archimedean
comparison including the base 0. RadiusLawCompact.r37uo8xl
passed after replacing a deprecated lemma (.eqwncamd).
Next steps drafted while the shared Lean worker is in use.
Use the Krein–Milman theorem to reduce to powers and
weak compactness of probabilities on [0,1]. Shift the
profile by a>1, fill at delay zero, then take a↓1. The
value at x=0 should disappear on every strict positive
delay. Aim to realize a CurlRay.Spectrum for that shifted
reading with E=−log x. Also check determinacy from integer
delays by polynomial approximation on [0,1]. Together with
Drift.recover this offers a way to prove full time matching,
beyond the sparse edge implication, without postulating
that all extractions agree.

## 22:50 UTC · Independent finite controls

Moment inversion in hankel.py recovered finite laws
of ranks 2..7 by linear systems for annihilating
polynomials followed by Vandermonde solves on the
recovered bases. Extra check at half-integer powers.
For d=4,12,40 split the binomial weights at k/d by
parity. The resulting laws have identical integer moments
at 0..d−1, while one has mass at base 1 and the other
has largest base (d−1)/d. Even exact finite prefixes
do not certify the gap. This tests the compact measure
step on finite examples only. Script SHA256
472918be56b8eb851df1f54ba90bae14bc0c90d7c1f505892f333d56bb42dc97,
hankel{,-lock,-preflight}.log, nice denied. Drafted
the transfer to finite energies and a direct integrated
deficit estimate using the finite total measure.

## 22:54 UTC · Positive representation

Shared worker became available again. Lean accepted
RadiusLawHull.n7tbh2rb, Mixture.x7f7bx03, Measure.bn62nohs.
The compact normalized family lies in the closed convex
set of probability mixtures of x^t by the character proof
and Krein–Milman. A kernel with value ≤1 at zero can
be completed to this normalization without changing any
positive reading. All the additional mass goes to x=0.
Verifying the limiting and uniqueness steps now.

## 22:55 UTC · Compact Wilson measure and finite energies

[Law.profile](../lean/oblique/RadiusLawProfile.lean)
passed .m31rku3j (unused argument in .k09gqfws removed).
RadiusLawSpectrum.49mft6ka passed after simplifying
the indicator at base zero (.d6r2cpse), Edge.a4v7q9dg
and Rate.jq112r9z passed. On t>0 the constructed measure
gives u(1+t)=∫ exp(−tE), with E=−log x for x>0, dropping
only the atom at x=0. The measure can be zero. When
u(2)>0 a lower bound at any rate is equivalent to
Channel.Decay for this *scalar channel*. The proof
works without FaceRay or any continuum matching.

## 22:57 UTC · Determinacy

RadiusLawWilson.2qxj3wz_ passed after a haveI linter
warning in .tec2ob2d. Two finite tests characterize
existence of a nonzero extracted scalar law with a
strictly positive edge. RadiusLawUnique.arr67oke
passed after fixing a coercion in .5tuaiyrr. All positive
integer moments determine the compact probability measure
by uniform polynomial approximation and finite-measure
extensionality. The zeroth moment is fixed by normalization.

## 22:58 UTC · Full time matching

RadiusLawIntegers.hshotjo4 (name correction from
.2zm7kaml), Thermal.eska8tpo, Match.lyfj5ups and
Whole.wqqqi5ys (qualified Averages.raw and removed
unused simp argument from .oimpnv4u) passed.
[Law.identify](../lean/oblique/RadiusLawMatch.lean)
matches **every** extracted law with the same normalized
physical heat. For the physical kernel, integrate a
weighted square to verify Hankel positivity and represent
it by a compact law. The input Local recovers the
integer moments on the original clock via Drift.recover.
Use uniqueness and extract again from any hypothetical
bad subsequence.

[Law.extend](../lean/oblique/RadiusLawWhole.lean) now
gives wₙ Cₙ(aₙ) → V(t) at **every** t>c whenever the
trapezoid match with one normalization w holds on
(c,d), 0<c<1<d, V(1)>0 and mesh times of aₙ tend to t.
There is no diagonal choice depending on t or on the clock.
This is a continuation theorem. Matching even one such
band for a physical trajectory remains open.

## 22:59 UTC · Move the origin

e815ea6a7 pushed. 20 modules and 66 reports passed,
cumulative suite 1,587 files and 4,632 reports, kernel
replay and 397 joint imports. suite-LawWhole-a7298f7704e9b8159c741081e17871d415eb7a5b.txt
SHA256 94b3aadda207cc1d6def90664d5fa88fd7b4f474192f35bf377da0fc82a270e5.

Can the **unshifted** spectral measure now be constructed
from lattice bounds without matching? If Cₙ(δ)/Cₙ(1)
stays bounded for positive δ approaching 0, extract at
scale δ. Any sublimit there should give a compact law ν.
The unit scale compact law μ is then C x^(1−δ) ν by
integer determinacy. This forces zero mass at x=0 and
integrability of exp((1−t)E) for t>δ. Try to prove
this for all δ with the bound. The physical origin
measure exp(E)μ need not be finite. Retain that case.
The hard dynamical problem is to prove bounds and
a late drop simultaneously on physical trajectories.

## 23:04 UTC · Density identity

[Origin.density](../lean/oblique/RadiusOriginDensity.lean)
and Weight passed (.1inmr2hf and .nso197_p, after
.3guwp7pd). If compact moments satisfy U(t) = C V(b+t)
for all t≥0, C,b>0, then dμ=C x^b dν. This follows
from the normalized zeroth moment, withDensity and
integer determinacy. Applying it needs a second limit
on the same subsequence at physical scale δ=1−b.
Drafts handle earlier rescaling, positivity, overlap and
the unbounded tilt. Shared worker is occupied again.
Next test the exact equivalence with a finite condition
including arbitrarily short and late lags together.

## 23:05 UTC · Earlier lags cannot just be assumed

Independent rational control in tilt.py, SHA256
43a4204e4eba960ca8f034f24b41bf32532ebea3d30508f3020d8beb6c265630.
Logs tilt{,-preflight,-lock}.log, guard passed, lock
released, nice denied. Uniform original weights at
xⱼ=2^(−12j) up to n=1,10,40,160. Normalized at
1/2,1/3,1/4,1/6. Reconstructed the same unit weights
and matched the direct geometric sums at twelve times.
Total unshifted mass grows with n. Conversely a law
normalized at 1 with mass 1/n at base 2^(−2n) and
the rest at 1/4 has no lost mass in the limit. It
passes a ratio 1/4 at every late step, yet the reading
at 1/2 is greater than 2^n/n. Tested n=4,16,64,256
at 78 steps of size one (starting every half unit).
These are abstract kernels. No claim of a Wilson example.

## 23:08 UTC · Earlier time normalization

Lean accepted RadiusOriginUntilting.xvv3hqav after
removing the redundant zero rewrite in .yrx2q6cp,
Stretch.0fwcghnk, Scale.ltfesj9x, Ratio.v21w42sg.
The rescaled mesh uses aₙ/δ and tₙ(δs). For 0<δ<1
assume Cₙ(δ)>0 and c Cₙ(δ)≤Cₙ(1) eventually on the
subsequence with fixed c>0. Each limit on this scale
has v(1/δ)≥c and the original ratios converge there
to v(t/δ)/v(1/δ) for t>δ. A draft batch to surface
elaboration issues while sharing the Lean queue had an
initial quoting failure in its generator. Corrected it,
found four errors (OriginDraft.j767ylse, also
RadiusOriginOverlap.ygeuv0_h). Changed division rewrite
direction and simplified the lambda applications.

## 23:09 UTC · Positive times from finite tests alone

[Origin.construction](../lean/oblique/RadiusOriginControl.lean)
and [Origin.criterion](../lean/oblique/RadiusOriginCriterion.lean)
passed. Remaining logs RadiusOriginOverlap.hlk_nywg,
AnyClock.ztnumccp, Finite.yni7nkxw (after .r9tjw2pw,
made a function application explicit), Control.p8afv5gl,
Support.sbiumi4p, Threshold.7lpsxwdq, Tests.wkkq3a92,
Sufficient.npijopga, Criterion.auakp6fx.

Let Cₙ(s) refer here to Averages.raw at physical time
s using L.t, r=tₙ(1), and δᵢ=1/(i+2). Choose cᵢ>0
and m>0. For each J, on arbitrarily late meshes require

- Cₙ(δᵢ)>0 and cᵢ Cₙ(δᵢ) ≤ Cₙ(1) simultaneously
  for 0≤i≤J,
- one pair of **integer lags** (k+1)r, (k+2)r up to
  Bₙ+1 with k≥J and the second raw correlation at most
  exp(−m) times the first.

This [finite condition](../lean/oblique/RadiusOriginTests.lean)
is equivalent to existence of an increasing subsequence
and a nonnegative-energy spectral law with heat finite
and first heat moment finite for all t>0, heat equal to
1 at time one, positive lower energy bound a.e., and
the same law giving the limit of the normalized clover
correlation at **every t>0**, for every converging time
clock. No continuum matching assumption. Sufficiency
retains m. Necessity allows a smaller positive m and
works for a law on any measurable space.

The earlier bounds alone, on a subsequence with one
extracted profile, give the same construction without
the energy threshold. The law is exp(E) times the unit
law and [no_loss](../lean/oblique/RadiusOriginSupport.lean)
excludes x=0 in that unit law. This neither excludes
x=1 nor proves the finite estimates. All results are
about one temporal two-point channel. There is no
construction of a local field net in this argument.

## 23:13 UTC · Verification and remaining estimates

8791713a5 pushed. 15 more modules and 46 axiom reports.
Cumulative checks passed for 1602 Lean sources, 4678 reports.
See log/suite-OriginCriterion-2259bfc4d91414dd28abbf5671f49b08d2d33a61.txt
in the scratch directory (SHA256
179c678392e7cde0e4d445eb140a33a098855536495dd4087c297eb5b9739732).

Revisited library/oblique-seam.md. The straight periodic
identification produces a tangential half-period translation
at the second diagonal cut. Axial link positivity alone
does not discharge that comparison. The renormalized
observable also needs control of the size of the error.
Checking how far the finite-coupling clover argument
can be taken away from the Haar expansion.

## 23:21 UTC · A different lower bound away from the Haar point

Candidate. Move the insertion itself to the seam. Add the
[Ward correction](../lean/oblique/WilsonShearLocal.lean) to
each outgoing term of [four_terms](../lean/oblique/WilsonShearSlice.lean)
and its spatial reverse, then average over independent site
gauges. Call this H. Its support should be on times 0 and 1.
For two such insertions facing away from one another, write
A(d) for their expectation at separation d. For d≥2 the
correction at each end should drop out by integration by parts,
giving (4β)² C(d). There can be a contact term at d=1.
Site and link Cauchy inequalities would give

    A(1)² ≤ Q(H) A(2),   A(2)² ≤ A(1) A(3).

For i=1,3 and s=± take T(i,s,u) the trace of the
spatial plaquette based at the origin with first edge
in direction s i and second edge u 0. Put

    L = ∑_{i,s} [T(i,s,−) − T(i,s,+)].

The slopes in the correction predict 3L/4. The remaining
terms are small when |L| is close to 8, since every
imaginary coordinate is then small. Flipping just the
central 0 link from 1 to −1 attains L=8. Aim to charge
L^(2k+1) on the seam, using a local finite cover to
give uniform positive mass to the neighborhood for
β in a compact subset of (0,∞). This would give a
volume-independent lower bound on C(3), for arbitrary
fixed positive β. No claim yet on the physical scale.

## 23:24 UTC · Center and orientation test

[WallSlope](../lean/oblique/RadiusWallSlope.lean) passed,
RadiusWallSlope.g5y8t_xj after resolving notation and
the reducible carrier in .2p9bqkik and .8n7ly1qe. A
direct rational quaternion check of both left and right
link changes used the eight path products, recomputed
the clover after each signed unit rotation and compared
the summed divergence to 3L/4. The first probe failed
already at the central field (wardcheck.log). It used
the negative imaginary coordinate and also negated the
generator, inconsistent with the derivative of the real
trace. With generator +eⱼ and coordinate −Imⱼ, the
signed identity and all 24 transverse square bounds
passed on both extremes, identity and 48 rational
backgrounds. See wardframe.py SHA-256
f15cc608494391da62448f8b24c9b3fb9b0a50f42e3b1fc39318fa28b09c0bc6
and log/wardframe.log. Memory check passed. OS declined
nice. These checks do not test the Gibbs expectation.

## 23:30 UTC · Support and contact cancellation

Individual checks passed for [current](../lean/oblique/RadiusWallCurrent.lean),
[contrast](../lean/oblique/RadiusWallContrast.lean),
the orientation errors, [remainder](../lean/oblique/RadiusWallRemainder.lean),
[gauge projection](../lean/oblique/RadiusWallGauge.lean),
locality, [support](../lean/oblique/RadiusWallRange.lean)
and [replace_H](../lean/oblique/RadiusWallOrthogonal.lean).
At N≥2, β≥0, the unaveraged corrected sum differs from
3L/4 by at most 1944 β √(2(8−|L|)). Projection preserves
pairings with invariant tests. For N=2B≥8 the averaged H
is supported on the two slices 0 and 1. Against a gauge
invariant test ignoring slice zero it agrees in expectation
with (4β) times the original clover.

Logs RadiusWallCurrent.n6wkn3m7, Contrast.o4o79imp,
Error.ngw3wdwx, Remainder.ucxxdo30, Gauge.necf66uj,
Near.959oh_qf, Range.mjtxvu8t, Orthogonal.nibtt_43.
Earlier .oy2218d6, ._0809e1t, .ppjrubqu, .sc6l2wfp
needed explicit types and namespace resolution. After
.ol0y5m60 switched to inverse gauges so left translation
suffices. .zj15hj9m hit the heartbeat cap on a reducible
continuity proof, now proved by unfolding the maps.
Scratch.qj0c12tu retained with other draft diagnostics.

## 23:35 UTC · From the interface back to the bulk

[Shift](../lean/oblique/RadiusWallShift.lean),
[Pair](../lean/oblique/RadiusWallPair.lean),
[Cauchy](../lean/oblique/RadiusWallCauchy.lean) and
[Height](../lean/oblique/RadiusWallHeight.lean) checked
individually. Logs RadiusWallShift.6r4fslwl, Pair.o34cc7bp,
Cauchy.07qich74, Height.ex8wx70c after .bykbuk7w and
.4ujmjxhg (namespaces), .21yns1gx (continuity timeout,
unfolded). The first contact term is A(1). Use the
mixed form ⟨ρ(clover shifted by 1),H⟩, where ρ reflects
about −1/2. It equals the reflected squared norm of
the shifted H on the site cut divided by 4β for β>0.
This avoids any need to act on the opposite insertion
with another correction. The transfer check is queued
behind another local Lean job.

For K≥β, candidate radius ε = 1/(2(1944K+1)²).
When |L|≥8−ε, L H ≥1. Align all links from ≤22 sites
to within defect ε/256 of the identity, then flip the
0 link at the origin. This gives L≥8−ε/2. A finite
cover of SU(2) by translates yields a uniform positive
factor in the 2k-th moment relative to (8−ε/2)^(2k).
Away from the first region the error in the odd test
L^(2k+1) costs only a constant times (8−ε)^(2k).

## 23:36 UTC · Independent contact test

Rational transfer calculation in scratch wallcost.py
SHA-256 b9854bc52c184abeca48fb8ec7f0243c20670c08c58a7c6e845840821963909a.
See log/wallcost.log. For a symmetric invertible
entrywise positive matrix T and a skew three-site
insertion C(i,j,k), solve

    ∑ⱼ Tᵢⱼ Tⱼₖ H(j,k) = ∑ⱼ Tᵢⱼ Tⱼₖ C(i,j,k).

This gives an edge observable by linear elimination,
independent of the Wilson integration by parts. Direct
enumeration on all six-step cycles with three states
for 20 skew insertions on each of three matrices gave
agreement at lags two and three and disagreement at
one in every case. The site comparison passed all 60.
The link comparison including sign and the transfer
A(1)³ ≤ Q(H)² C(3) passed on both positive definite
matrices. The indefinite matrix failed link or sign in
all 20 examples and transfer in 18. Memory check passed.
OS declined nice. These are diagnostics on general
transfer matrices, with no inference about Wilson mass.

## 23:42 UTC · Transfer verified

[transfer](../lean/oblique/RadiusWallTransfer.lean) passed.
At N=2B≥8, 0≤β≤K, if A(1)>0 then

    A(1)³ ≤ (8+8000K)⁴ (4K)² C(3).

The transfer proof uses two reflection inequalities and
only one contact cancellation in the mixed term. The
margin, local geometry, central sign and existence
of a finite cover also passed. Logs RadiusWallTransfer.2ce6ecrl
after .vth7_jjx (made positivity arguments explicit),
Margin._inq0qd2, Window.bjt_2ok3, Peak.nvo4np5t after
.hzd_9c1h, Cover.hoa2gofr after .6e4l35d9 (type
conversion across equivalent gauge carriers). Remaining
checks include integration of the finite cover and the
selected crossing comparison. The comparison constants
depend strongly on the coupling interval.

## 23:43 UTC · The volume dependence

[cover_mass](../lean/oblique/RadiusWallMass.lean)
now gives the moment lower bound in the original
Wilson law. For a finite set S with a left translate
into defect at most ε/256 from every group element,
at 0≤β≤K the bound is

    (8−ε/2)^(2k) ≤ (|S|+1)^88 exp(3520 K) E[L^(2k)].

The [slot count](../lean/oblique/RadiusWallSlots.lean)
is at most 1408. [charged](../lean/oblique/RadiusWallPrice.lean)
charges the m-th power to degree 4m at cost (64·4^28)^m.
Logs RadiusWallMass.l521ls1r after .w6opvfi5, .6v8qtdjh
and .1t3et5jc, Slots.oo8cq8yf after .o_h0nygr and
.2ojctrp4, Price.beynfebh after .ahzhlj7u (unused simp).
Extracting a general single-term sum and a general set
bound resolved elaboration timeouts. Temporarily raising
the heartbeat cap on the sum failed and was removed.

## 23:45 UTC · No zero at positive finite coupling

[third and strictly_positive](../lean/oblique/RadiusWallThird.lean)
and [lattice_floor](../lean/oblique/RadiusWallRangeAll.lean)
passed individually. For the actual periodic SU(2) Wilson
law, Cₙ(d)=V β (clover N) d, N=2B≥8 and any β>0,

    Cₙ(3)>0.

For every 0<l≤K the lower bound is uniform over β∈[l,K]
and over N. Furthermore there is a common 0<r≤1 for this
interval such that, for all 3≤d≤N−6,

    Cₙ(d) ≥ 4 r^(d−2),     Cₙ(d) ≥ r Cₙ(d−1).

Here d is an integer in lattice units. These results require
no matching or continuum premise. They imply no physical
lower bound on the mass. They allow both exponential and
subexponential decay on the lattice. The constants need
not be effective as β→∞. The finite lag lower bounds
are consistent with complete collapse of a fixed positive
time ratio under mesh refinement.

The [pointwise estimate](../lean/oblique/RadiusWallLoss.lean)
charges the full even moment against the reduced mixed
moment of H with L^(2k+1), plus at most
(1+exp(2816K)·8·(8+8000K)) (8−ε)^(2k) in normalized
units. [Choose k](../lean/oblique/RadiusWallDegree.lean)
so the error is at most half the uniform moment floor.
Reflection gives [positive_cost](../lean/oblique/RadiusWallPositive.lean)
on the corrected insertion. [Transfer](../lean/oblique/RadiusWallTransfer.lean)
and the two midpoint inequalities then apply.

Logs RadiusWallWeight.fa28v60f, Charge.8vk5xz0a,
Loss.3qmsd_6_, Moment.b21nbx9l, Degree._ibvp5b8,
Positive.6ip4frcc, Third.6be60ub5, RangeAll.2_93673p.
Drafts .xp76k7u8 (ambiguous total), .crx9o95r
(explicit observable and slots), ._q82itdn (unused
hypothesis removed), .k4ysiqtb (pointwise sum).

## 23:46 UTC · Combined import repair

The cumulative run on tree 0b0335aa8ed479c5eda60addb934a10594e09a6a
matched 1631 source files and 4765 reports, then failed
to elaborate a rewrite in rho_as_shift with the broader
import environment. Full failure preserved at
log/failed-WallBatch-0b0335aa8ed479c5eda60addb934a10594e09a6a.log.
Changed the rewrite to unfold Columns.slide explicitly.
RadiusWallShift.qvbohbrb passed. Rebuilding its dependents
before replay.

## 23:51 UTC · Verification and handoff

Pushed e37974e57bb638ab9639e488aec265344fc7c404 on
astra/mass-gap-mini to the local origin. Lean 4.33.1 accepted
the corrected 29 modules separately and together, with 87
axiom reports. LeanChecker replay and the joint import passed.
All 441 new Radius modules were imported together and 1311
reports checked. The cumulative suite matched the sources
and prior batch records across lean/heat and lean/oblique,
1631 sources with 4765 reports. The only reported axioms
were propext, Classical.choice and Quot.sound. Indexed tree
f002c4d25e7f93ece168f9efcbff068924c5f653.
Full local record in /tmp/ym4d-radius.zsj4Ql/log/
suite-Wall-f002c4d25e7f93ece168f9efcbff068924c5f653.txt,
SHA-256 05b10b6f3a55caf7f1ec7c8d77e522bc4106cca6702738f55b77c967b747ef13.
Earlier batches used their saved checks. No fresh repository-wide
build or external review. The finite diagnostics in this log
check specific steps and sign conventions. They cannot verify
a continuum assumption. All 289 local references here resolve
to files. This last change only indexes the work and records
the handoff.

**Highest priority open calculation.** Obtain a quantitative
estimate for the separated clover at physical distances along
one refining Wilson sequence. It must control how much of the
short-time signal remains and force decay at large physical
times on the same sequence. The comparisons at the top specify
one exact target. Pinning and resampling still require control
of the response at those distances. Pressure and local noise
bounds leave the low-energy response undetermined. Tuning a
single ratio at one scale would leave both the shorter times
and the arbitrarily late pairs uncontrolled. Further changes to
the finite polynomial degree or the fixed-step constant do not
supply this estimate. I have no derivation of it.

Even a successful scalar estimate would leave the joint continuum
construction and its identification with Yang–Mills. The physical
transfer theorem is conditional. No group has a completed proof
here. No change to the endpoint status.
