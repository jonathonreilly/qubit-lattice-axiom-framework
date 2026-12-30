lead: OpenAI/GPT-6/configured tail-20261230
lease_until: 2026-12-30T13:00Z

# Wilson moments and exchange across a sequence of walls

## State of attack

Started 2026-12-29 at 20:06 UTC on astra/mass-gap-mini at
082d25a18694165d4ed051b5c6122e502f864c08. No user deadline.
Keep the running log here. The [target](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
requires E, F, S and G in one phase for each compact connected
group with simple Lie algebra. [Port map F1](../library/port-map.md)
places the gap beyond CA-I Theorem 0.

As of 2026-12-30 the continuum gap is open. The main results
of the run from 542b0b45c are below.

- [Orbit.fixed_period](../lean/oblique/WilsonFiniteDelay.lean)
  bounds the fourth-power sum for every update count at a
  fixed cutoff. The constant depends on the lattice and law.
- [Wave.gap_of_blocks](../lean/oblique/WilsonBlockGap.lean)
  proves an implication from a bound on positive products
  and the matching, signal and charge hypotheses. See 02:55.
- [Wave.contact_late](../lean/oblique/WilsonContactRate.lean)
  shows why keeping adjacent layers can defeat that bound for
  SU(2). See 03:23 for the quantifiers. With only physical
  walls retained the next test uses
  [Orbit.strip_odd](../lean/oblique/WilsonStrip.lean) and
  [Orbit.weighted_test](../lean/oblique/WilsonContact.lean).

## Obligations

- gap: bound the Wilson moments in [§8](../library/oblique-fold.md#8-alternating-conditional-expectations-at-fixed-physical-spacing)
  on the refining physical sequence, or obtain another estimate for
  the signed stress pairs that suffices for exclusion.
- gap: establish the continuum, identification, normalization,
  stress and charge hypotheses on the same full theory.

## 20:10 UTC · First test

The sole branch advertised by the local remote matched HEAD.
Found the workflow, skill and registry in local caches and verified
their blob IDs against the base after direct reads from the partial
clone failed. No main, execution branch or PR inventory at origin.
No framework primitive or fitted datum enters this argument.
Ran the machine preflight with the cached lock module, without a
model check. Use the configured session, this part lease and the
serial Lean wrapper. Scratch and logs in /tmp/ym4d-sweep.

Searched library, parts, Lean, FINISH and the open lists for
alternating updates, sweep variance, canonical paths and replica
swaps. The rotation in [the swap calculation](../library/gap-band-swap-moment-astra62.md)
acts on two replicas. [The existing calculation](../library/oblique-fold.md)
uses a single reflection at each depth, and bounds the decay in
update time by the global range of the action. I found no estimate
on this branch for the integrated alternating moments by a sum of
local changes of density. A targeted external search for Wilson
decay and block dynamics supplied no premise. No novelty claim.

1. Use one field and successive exchanges of axes. Try to bound
   the sum of the moments by a sum over cuts, losing only the second
   moment of each change of density. Test whether separate costs
   add by orthogonality. A general path bound by Cauchy alone
   would also lose a factor equal to the path length.
2. Integrate the intermediate links before paying for a change
   of density. Check which cross terms still vanish.
3. For the fourth moment needed in §8, test whether truncated
   sequences can eliminate the large costs at distant cuts.
   Compare with the critical product-chain example in that section.

These are prospective tests. The intended use is upstream support
for Wave.gap_of_sweeps. No rate or mass gap inferred.

## 20:18 UTC · Orthogonality

Opening log pushed at f80494e5f. Reused the 60 oblique Lean objects
and the 52 heat dependencies after checking source and dependency
stamps on the former and source hashes on the latter. Lean 4.33.1,
819816b2e0a3bf405af45ae5c7af2491d8f5bee6. Successful individual
checks to date in logs/Wilson{Transport,Route,Current}-3.log.
Their axiom reports list only propext, Classical.choice, Quot.sound.
The earlier attempts include name collisions, an incorrectly
specified integrand for rewriting a marginal, a multiplication
cancellation in the wrong argument and a rewrite of the wrong
side of a pairing. Disregard reports in failed builds.

For an even-wall source f, push f times the Wilson law forward by
the exchange through wall j, and take its density against the
original law, after integrating links outside the mask. The
difference between the pushes at walls 2j+1 and 2j pairs to zero
with every even-wall test. It is orthogonal to all other such
differences. The key fact is invariance of each of the other cut
ratios under both exchanges. This holds for every mask retaining
the walls. No second independent field is needed.

Next check the last odd wall and compute the squared norm. For
general even-wall functions one cannot replace their square at
a partially reflected field by the original square. The starting
source at depth 4b does have that property. Keep this distinction
if applying the estimate to evolved sources.

## 20:26 UTC · Integrated moments

Lean checked WilsonPath-3, WilsonResistance-2, WilsonIterate-1
and WilsonWeighted-2 in the same log directory. Only the three
standard axioms reported. Earlier diagnostics include the missing
hypothesis at both uses of a telescoping identity, an unexpanded
local name for the measure and a polynomial base case.

Let Tᵢ reflect the interior through depth ib. For any mask keeping
every wall, write ρᵢ for the ratio of the marginal weight at TᵢU
to that at U. For any even-wall f put

    eⱼ = ρ₂ⱼ₊₁ f∘T₂ⱼ₊₁ − ρ₂ⱼ f∘T₂ⱼ
    Fₙ = 2f + e₀ + … + eₙ
    Rₙ = E[e₀²] + … + E[eₙ²].

Here the subscripts on F and R name the last included step. The
Lean arguments for flow and resistance count the steps, so use
n+1 there. Fₙ has squared norm 4 E[f²] + Rₙ. It pairs on the even
walls as 2f and on the odd walls as zero for a source odd under
the full reflection, provided the last cut covers the test.

For the starting prediction f take n large enough to cover the
torus. Wave.integrated gives for every J

    ∑_{0 ≤ j < J} cⱼ ≤ P(4b) + Rₙ/4.

The j-th summand of Rₙ here is E[f²(ρ₂ⱼ₊₁−ρ₂ⱼ)²].
This estimate uses changes of weight at individual cuts. Its size
under refinement is unknown. The weighted sum remains the target.
For a general evolved even source use the edge as written, without
moving the square. A scratch derivation that replaced the reciprocal
density by the forward density there was incorrect and was dropped.

For the next test take f after j sweeps, y its odd projection,
and stop at n=j+2. The nonnegative square of Fₙ−a(f−y)
gives a recurrence when a=(j+4)/2. Check the passage to the
weighted sum. Then try to cap the cost of atypically large ratios
by averaging against a function invariant under all exchanges.
No independent review or endpoint change. The vocabulary YAML
blob was unavailable for the cached lint script.

## 20:32 UTC · Fourth moment

Integrated estimate pushed in d746ed315. Lean checked WilsonProfile-1
and WilsonBudget-1 with the same standard axioms. For fⱼ after j
sweeps write R(j) for R_{j+2} with source fⱼ. Localization of Q fⱼ
to depth (2j+5)b suffices. Wave.pay gives

    (j+4)² c_{2j+2} ≤ j² c_{2j} + 4 R(j).

Multiplication by (j+3)² yields a telescoping estimate for
the fourth moment. Wave.bill_le bounds the bill at J=4^m by

    16 [81 c₀ + 4 ∑_{j<J} (j+4)² R(j)].

Wave.gap_of_cuts accepts the corresponding smallness assumption
in the existing continuum interface. This leaves a substantive
problem even on the lattice. R(j) can see extremely large ratios.

WilsonTilt-1 and WilsonJump-1 passed. For each j try a multiplier
invariant under all the exchanges. The difference of Fₙ evaluated
at T₂ₖ₊₁ and T₂ₖ, for k ≤ n, should be f times the sum of the
two signed changes of ratios. Test whether this makes the cost
depend only on the fraction of fⱼ² carried by fields with large
changes of ratios.

## 20:39 UTC · Bounded multiplier

Fourth moment pushed in a18561beb. WilsonDifference-2,
WilsonTiltSquare-1 and WilsonDamp-2 passed with standard axioms.
Earlier diagnostics in this group involved simplification of an
if expression and an argument of the identity moving a multiplier
across a pairing.

For k ≤ n take the two differences δᵢ = ρᵢ∘Tᵢ − ρᵢ at i=2k,2k+1.
Use the sum J of the signed differences through 2n+1 and the
sum L of their absolute values. For a multiplier a on the mask
fixed by each exchange, Lean verifies the square formula

    E[(a Fₙ)²] = 4 E[a² f²] + E[J a² f²].

Taking a=2/(4+L) works because L is fixed by every exchange.
For every odd-wall test y covered by the last cut and even-wall
source f antisymmetric under the full exchange, Wave.dissipation
gives

    E[(f−y)²] ≥ E[4 f²/(4+L)].

The separate rational check checks/oblique_sweep.py passed, log
logs/chain.log. It computes the conditional means by enumeration
for three open chains with 1024 configurations each. The check
includes varying L, a nonlinear source, signed jumps, orthogonality
and the fourth-moment recurrence. This is a check on simpler laws.

Next check whether the resulting threshold sum and the bill are
comparable in both directions. Even then one needs a mechanism
controlling the weight of the configurations above threshold.

## 20:43 UTC · Comparison

Dissipation pushed in 3bb0ed332. Lean checked WilsonExcess-2,
WilsonCapped-1 and WilsonThreshold-1. An earlier attempt did not
unfold the continuous map for the real identity. For L at n=j+2
the new cost in place of R(j) is

    E[fⱼ² max(0, ((2j+4)L − j²)/(4+L))].

The multiplier is zero below threshold and bounded by 2j+4.
Write T for 81 c₀ plus four times the sum of these costs with
weights (j+4)² through 4^m−1. Wave.threshold_compare proves

    W_{4^m} ≤ 16 T,    T ≤ 337 W_{4^m}.

Thus the required improvement for this T is equivalent to the
one for W. Proving either still requires new estimates.

A possible improvement uses successive two-point conditional
averages at the exchanges. Let qᵢ=(1−ρᵢ)/(1+ρᵢ). The hope is
a dissipation lower bound with the square of the minimum of
1−qᵢ² on the cuts needed by the source. That would depend on
the worst cut alone. The last average of a fully antisymmetric
observable need not be zero if the last cut is interior. Keep its
square and try to pay for it by a telescoping estimate.

## 20:48 UTC · Sequential averaging

Capped comparison pushed in b49704758. Lean checked WilsonOrbit-2,
WilsonRelay-1, WilsonAverageCuts-2 and WilsonOrbitBound-1. Earlier
errors were a referenced section variable, rewriting sewn fields
with the wrong second argument and a mismatch of integral forms.

With qᵢ as above, average h and h∘Tᵢ with probabilities (1±qᵢ)/2,
in increasing order of i. Just before step i write hᵢ for the
current function and xᵢ=(hᵢ−hᵢ∘Tᵢ)/2. The square loss on this
step in expectation is E[(1−qᵢ²)xᵢ²], also after multiplication
by any invariant weight. If successive exchanges agree on h,
then xᵢ₊₁=qᵢ xᵢ. This happens at even i for f on even walls
and at odd i for y on odd walls. For y the initial odd part at
step zero is zero.

Orbit.separation proves, for even-wall f odd under T₂ₙ, arbitrary y on
odd walls and invariant continuous a with 0 ≤ a ≤ 1−qᵢ² for
each i ≤ 2n,

    E[a² f²] ≤ 8 E[(f−y)²].

The coefficient 8 is independent of n. The final square retained
in the telescoping inequality is essential when q₂ₙ is nonzero.

Next take a to be the smallest of the displayed upper bounds
through 2j+4 for fⱼ. Use fourth-power contraction under conditioning
and test for an estimate in terms of the distribution of a and the
original prediction alone. No estimate on that distribution yet.

## 01:52 UTC · 2026-12-30 · Resuming the rate problem

Starting from 542b0b45c07cc41db5717546dd3dad7e938f41b3 on the only
branch advertised by the local origin, astra/mass-gap-mini. The
previous lease expired. No user deadline. Work in this part, with
Lean sources under lean/oblique. Four draft files were present
locally, WilsonFourth, WilsonLogSum, WilsonStatic and WilsonWeakest.
Saved their original bytes to /tmp/ym4d-tail/orig. Check those first.

Repo search for weakest cut, alternating conditioning and sweep
moments found §8 and WilsonGreen, plus unrelated uses of sweep.
The CA index lists decay *from* a gap in III 10.7. The target
remains beyond Theorem 0, as in F1 above. No claim of novelty.
Main, the planning ref, PR inventory and vocab lint inputs are
unavailable here. Verified cached workflow, skill, lab scripts
and premise registry against the branch blob IDs. Machine and
push preflight passed without a model floor check. Using the part
lease and serial Lean lock in this dedicated sparse checkout.

1. Verify the static comparison and test its scaling against the
   identity of the exchange ratios. The target is the weighted sum
   in §8 after physical normalization, including the order of limits.
2. Try to replace estimates of the worst cut by estimates on the
   component of the observable that the cut actually changes.
3. Compare with direct propagation of signed correlations through
   separated slabs. Check any improvement on a critical chain.

These are probes for Wave.gap_of_sweeps. No change to the gap
or the continuum obligations. No framework axiom, units, kinetic
or realized-state primitive supplies a Wilson estimate.

## 01:57 UTC · A way to avoid the harmonic sum

The draft bounds each term separately by Cauchy. Test the following
joint bound for arbitrary continuous nonnegative prices rⱼ through
J−1. Let fⱼ=(PQ)ʲ f with Pf=f. Set Bⱼ=P(QP)ʲ, z=t f², t≥0, and
sⱼ=∑_{i≥j} rᵢ. The quadratic forms Bⱼ decrease and preserve positivity.
Telescope ⟨z+sⱼ,Bⱼ(z+sⱼ)⟩. The drop should pay 2t E[rⱼ fⱼ²],
since Bⱼ f² ≥ fⱼ². Optimizing t would give

    (∑ E[rⱼ fⱼ²])² ≤ 4 E[f⁴] E[(∑ rⱼ)²].

This would use the distribution of the whole cost under one
Wilson draw. There is no loss growing with the number of scales.
Check first on disjoint prices and small projections. A failure
would require keeping the draft's separate Cauchy estimates.

Started rebuilding the local Lean sources into an empty directory,
with logs in /tmp/ym4d-tail. The wrapper is waiting for another
Lean job on the machine. Keep the single-job limit.

## 02:04 UTC · First checks and build method

For a check with positive weights (1+sxy)/4 on two signs, |s|<1,
let P keep x and Q keep y. Taking f=x gives fⱼ=s^{2j} x. Charge
the event x=y at step zero and x≠y at step one. The sum charged
is (1+s)/2 + (1−s)s⁴/2 ≤ 1. Both fourth moment and squared total
cost are one. This tests the order of updates but is only a model.

The first draft check failed in WilsonFourth at the quadratic
form and at the integrand of a subtraction. The first compression
check failed on continuous map evaluation, order of reflections
and lambda reduction. Corrections in progress. No results from
a failed build count. Verified Lean 4.33.1 at 819816b2e0a3bf405af45ae5c7af2491d8f5bee6,
Mathlib manifest rev 0df444a360eaa60ab8c11dca51a86af692955474,
WilsonDefinitions SHA-256 459555bb5c673a4d395d784b2e563dedcb99747299adee73d13fbe56b723c3f2.

The individual clean driver checked 13 modules. I interrupted
that driver during ObliqueTrace to switch to batches. Repeated
imports and waiting for the machine lock were expensive. Keep
those 13 builds. Check the remaining heat sources, oblique
dependencies and new proofs in import order with the same wrapper.
For development only, the local driver uses prior objects for
the branch dependencies. It checked heat source digests, the
60 oblique stamps and timestamps only for the 21 sweep objects.

## 02:06 UTC · First orbit application

WilsonWeakest-1.log passed all three axiom queries. This file
was already on disk, unchanged. Orbit.step applies the earlier
separation estimate on the even support of the j-th sweep. With
aⱼ the smallest margin 1−qᵢ² for 0≤i≤2j+4, it gives

    E[aⱼ² fⱼ²] ≤ 8(c₂ⱼ − c₂ⱼ₊₂).

This uses an upper bound on the support. It does not control that
minimum uniformly at large radii. The next tests use the aggregate
of the positive deficits and the last index for which aⱼ² < 64/(j+4).
The estimate above has been checked against the previous local
objects. Clean replay and the joint argument are pending.

## 02:07 UTC · Fourth powers and order of the operators

WilsonFourth-2.log and WilsonSandwich-2.log passed individually.
The six axiom reports for cs, fourth_evolve, compress_sq, compress_adj,
compress_anti and compress_nn list only propext, Classical.choice
and Quot.sound. These checks use the prior objects.

In particular Bⱼ=(PQ)ʲP preserves order and constants, so the
supporting line for the square at Bⱼf gives (Bⱼf)² ≤ Bⱼ(f²).
For the other order, Bⱼ on the right of an inner product agrees
with the j-th lazy walk power between two copies of P. Hence
⟨x,Bⱼx⟩ is nonnegative and decreases for each x. Pointwise
order of Bⱼx as j increases is neither used nor proved.

## 02:13 UTC · Joint test and a second route

The first joint check found a real binder where the index must
be natural, a rewrite expanding the wrong sum, and a simplification
with no matching expression. See logs/Joint1.log in /tmp/ym4d-tail.
Joint2 is queued, including a last-failure estimate and the
conditional implication for the existing continuum interface.
The first replay of HeatBatch passed with 157 axiom reports on 39
sources after the 13 individual builds. No warnings in that batch.

checks/oblique_maximal.py enumerated four finite probability tables
after normalizing their masses implicitly on both sides. For each of
25, 25, 125 and 625 input vectors it compared the fourth power of
the rowwise maximum over nine times directly with four times the
initial fourth power, integrated over rows. Passed, table.log.
This is a diagnostic only. The OS refused the priority adjustment.
The three earlier diagnostics are waiting for memory preflight.

An issue with multiplying E[f⁴] by a moment of a cost is that the
cost may be large precisely on fields with very small source.
Try a positive function w on even walls instead. Write T=PQP
and D(z)=T(z²)−2zTz+z². For z=(w+j+1)² and g=fⱼ, try to pay for
the change in z by the loss on zg. In particular test whether

    E[z²(Tg)²] ≤ E[g²(T(z²)+D(z))] − (‖zg‖²−‖T(zg)‖²)/2.

If the right side is at most E[g²((w+j)⁴−((j+1)⁴−j⁴))]
the desired sum is bounded by 16 E[w⁴ f²]. Check whether it is
possible to do this with an explicit fieldwise inequality using
the existing exchange estimate. A constant w obtained on one
compact field space need not survive refinement.

## 02:18 UTC · Test of transfer and variance

HeatBatch and FoldBatch now pass, logs under out/. FoldBatch
has 225 axiom reports on the 81 starting oblique modules with
no warnings. The arithmetic diagnostics in oblique_fold.py,
oblique_wave.py and oblique_sweep.py passed when memory reached
50% free. See suite.log. No change to their status as diagnostics.
Joint2 reported standard dependencies for the harmonic estimate,
the maximal bound, the aggregate and the implication for Gap A.
The file for the last failure had a minimum under an unapplied
lambda. Corrected this and queued standalone module checks.
One earlier LogSum run was discarded due to a source change in
the queue. An initial scratch filename collided with WilsonTransport.
Verified the blob from HEAD against the original FoldBatch input
hash, restored it byte for byte and switched the new file to WilsonMove.

A calculation for the weighted test uses B=PQP. At a field U
apply Jensen to zg−2z(U)g and add 2(B(zg)−z(U)Bg)². Then use
self-adjointness to get

    2 ‖z Bg‖² ≤ E[(z²−4z Bz+4 B(z²)) g²] + ‖B(zg)‖².

For g=fⱼ, if z uses even walls and is fixed by the last flip
through (2j+4)b, the loss on zg should pay E[Aⱼ z² g²]/8
where Aⱼ = P(aⱼ²). For z=(w+j+1)² it suffices that w≥0 is
kept and invariant as above and satisfies

    (w+j+1) Aⱼ ≥ 160,     B(z²)−z Bz ≤ (w+j+1)³.

A constant w satisfies the second condition. Try the compact
minimum of the margins for the first on a fixed torus. None
of these estimates is uniform in the cutoff as yet.

## 02:20 UTC · A check on dropping motion

Consider a two-wall toy system with row (a,x), column (b,y).
The types a,b are binary and the signs x,y are ±1. Use joint
mass S_ab (1+t_b xy)/8 where S has diagonal 1−e, off-diagonal
e, t₀=1/2, t₁=1−e, e=2⁻³². Each marginal is uniform. Given
the types, E[x|y]=t_b y and E[y|x]=t_b x. Thus B on row signs
has the matrix S diag(t₀²,t₁²) S. A flip of x gives response
t_b xy, while flipping both has zero response.

For f=x on row type 0 and zero on 1, the source sees only
A₀=(1−e)·9/16 + e(1−t₁²)² ≥ 1/2. Choose w₀=320 and
w₁=320/e. Then (w+j+1)A≥160 for both types. Yet B₁₀≥e/2
and B₁₁≥1−4e. Up to n=2²⁹ steps at least half the transferred
amplitude persists by Bernoulli's inequality. The return to 0
therefore gives cⱼ≥e²/16 for 2≤j<n. This would contradict
Wₙ ≤ 16 E[w⁴ f²] if the movement term were dropped. Check
the finite obstruction algebraically in Lean. No implication
against Yang–Mills itself. The issue is transporting a signal
into a rare transition out of a slow sector and back.

## 02:25 UTC · Clean replay of the first seven files

The clean driver passed PriceBatch on the seven core files
after 52 heat modules and 81 oblique modules. It checked 19
axiom reports with no warnings. See pack.log and out/PriceBatch.log.
The initial seven are WilsonFourth, WilsonWeakest, WilsonSandwich,
WilsonLogSum, WilsonStatic, WilsonMaximal and WilsonAggregate.
Individual verification of WilsonLogSum also passed, log
logs/WilsonLogSum-2.log. Separate builds are still running.

For aⱼ as above let dⱼ = max(0, 2j+4 − (j+4)² aⱼ²/32).
Write Wₙ=∑_{j<n} ((j+1)⁴−j⁴) cⱼ and F=E[f⁴]. The two
remaining inherited drafts give for m>0

    W_{4^m}² ≤ 4096² m F (1+∑_{j<4^m} (j+4)⁵ E[dⱼ²]).

This is the separate Cauchy estimate. The only source change
to these two drafts was to specify the natural-number index.

## 02:25 UTC · One estimate for all update times

The same clean run checked Orbit.maximal and Orbit.joint_bound.
For arbitrary nonnegative continuous rⱼ the telescope proposed at
01:57 works with the stronger right side 4 F E[(P ∑ rⱼ)²].
To see the optimization, use z=2t f² with t≥0. Dropping the
last nonnegative quadratic form gives

    4t ∑ E[rⱼ fⱼ²] ≤ ‖P(2t f²+∑ rⱼ)‖² ≤ 8t² F + 2 ‖P ∑ rⱼ‖².

The resulting quadratic is nonnegative also for t<0 since
the costs are nonnegative. Apply the discriminant bound.
Take rⱼ=(j+4)² dⱼ. With Cₙ=E[(P ∑_{j<n} rⱼ)²], obtain

    Wₙ² ≤ 2048² F (1+Cₙ).

There is no explicit factor m or assumption of independence.
Cₙ may still grow fast. Conditioning contracts the square, and
pointwise weighted Cauchy as in weight_cs gives C_{4^m} at most
(1+3m)∑(j+4)⁵ E[dⱼ²]. Check the static limit implication and
the bound by a continuous majorant of the last failure separately.

## 02:28 UTC · Using accumulated overlap over a whole block

An alternative to prescribing a moving weight is to measure survival
under an ordinary positive update. Let B=PQP, Aⱼ=aⱼ², Xⱼ=E[fⱼ²]=c₂ⱼ.
For a block [j,n) define Dₙ=1 and

    Dᵢ=(1−Aᵢ/256) B Dᵢ₊₁.

Then 0≤Dᵢ≤1. Under the positive chain this is the expected
product of the displayed factors. Test the following calculation.
The lost mass ∫(B(fᵢ²)−fᵢ₊₁²) is Xᵢ−Xᵢ₊₁ and its integrand
is nonnegative. Also E[Aᵢ fᵢ²]≤8(Xᵢ−Xᵢ₊₁). Consequently

    E[Dᵢ₊₁ fᵢ₊₁²] ≤ E[Dᵢ fᵢ²] + (Xᵢ−Xᵢ₊₁)/32.

Sum and bound fⱼ² by Bʲ(f²). This would yield
X₂ⱼ ≤ Xⱼ/32 + E[f² Bʲ Dⱼ] for n=2j. The factor 1/32
beats the factor 16 from doubling the fourth-power weights.
Try to pay for W by a dyadic sum of these positive path
expectations. Such a result would allow motion into and out
of low-overlap regions, but the rate would remain unproved.

## 02:33 UTC · Weighted transfer checked

Time2 checked the six files from WilsonMove through WilsonFiniteDelay
and WilsonClockGap together on the prior dependency objects. All 14
axiom reports used only propext, Classical.choice and Quot.sound.
Standalone checks are in the queue. The first check missed simplifying
multiplication by one and a local name for the measure. The first
compactness argument left the gauge model in two binders ambiguous
and needed an explicit successor inequality and product by one.
See logs/WilsonMove-1.log and logs/Time1.log. The earlier explanation
of Joint2 concerned an applied lambda that needed reduction.

With z on the even walls, g odd through the last exchange and z
fixed by it, Orbit.drift gives the following upper bound for
16 ‖z Bg‖². Use the first 2n+1 cuts for the exchange through
2nb, writing A=P(a²) with a the smallest margin there.

    E[g² (8(z²−4z Bz+4 B(z²)) + 8z² − A z²)].

The term involving A comes from the actual projection loss
on the product zg. This calculation keeps the square of the
source as a weight in later applications.

## 02:33 UTC · Bound for every number of updates on a fixed torus

Time2 verified Orbit.clock_bound. An array zⱼ suffices if each
zⱼ₊₁ is kept on the even walls, fixed under the last exchange
for fⱼ, and the fieldwise expression from Orbit.drift for zⱼ₊₁
plus 16((j+1)⁴−j⁴) is bounded by 16 zⱼ². Then

    Wₙ ≤ 16 E[z₀² f²].

For zⱼ=(w+j)² the conditions at 02:18 suffice and the right
side is 16 E[w⁴ f²]. Orbit.fixed_period proves for every fixed
finite Wilson law in scope and every Grid K b that a constant
s>0 gives Wₙ ≤ 16 s⁴ c₀ for all n. Here δ is the positive
minimum of the margins through index max d.r over the compact
field space. Every deeper exchange agrees with the last one
since b≥1. Take s=160/δ². The bound can deteriorate as δ⁻⁸.

Wave.gap_of_clock needs affordable zᵢ,ₘ along the common physical
sequence with the exact quantifiers of Wave.gap_of_sweeps.
This requires the initial weighted norm squared to be small
compared with m times the absolute reference pair. Neither
compactness nor the verified conditional implication supplies
such weights. The charge, matching and continuum obligations
are unchanged.

## 02:35 UTC · Where compactness stops

The fixed-period proof and the desired estimate have different
quantifiers. Even at a fixed m, the rate test requires frequently
late cutoffs. The compact minimum in fixed_period is taken after
choosing the cutoff. There is no step interchanging these choices.
A comparison with the reference pair would also have to control
c₀=E[X_{4b}²] in physical normalization. The positive initial term
in every proposed bound makes this visible.

A diagnostic for the proposed block estimate is to unroll the product.
For fixed j define Bₖ=(PQ)ᵏP and Yⱼ=E[f² Bⱼ Dⱼ] with D₂ⱼ=1.
The identity Bₖ B=Bₖ₊₁ follows from P²=P. Since each factor lies
in [0,1], expansion of 1−Dᵢ gives

    Yⱼ ≥ c₀ − (1/256) ∑_{i=j}^{2j−1} E[f² Bᵢ(aᵢ²)].

Thus a window with negligible accumulated overlap even under the
positive evolution cannot prove decay by this estimate. This is
a hand check on the proposed sufficient condition. The adjacent
layer obstruction in §7 concerns a different choice of spacing.
I have no estimate for this sum in the physical regime.

The first toy check verified the numerical lower bound and final
strict inequality but missed case splits for the sign in the
conditional law. The proof with those splits is queued. No result
from a failing invocation counts. The path enumeration is waiting
for the memory preflight.

## 02:36 UTC · A verified failure of the shortcut on two walls

WilsonLeak-2.log passed all 11 queries with standard axioms.
The joint law at 02:20 has 16 positive masses. In the namespace
Leak theorems marginals, response and margin check the quantities
from that law. Theorems on_signs and iterate compute the alternating
conditional means, and persists bounds the correlation below by
e²/16 for every j<2²⁹. Theorem obstruction verifies the strict
reverse of the suggested sum bound, with the specified w satisfying
lower. The large power is handled by induction and telescoping.
This rules out the argument in that broader class without control
of the weight change. It gives no counterexample to a statement
restricted to Wilson gauge fields.

Block1 had three errors involving the scalar action, the recursion
for D and one expansion of count. Corrections queued. The complete
source replay also includes these files, through ExtraBatch.

## 02:43 UTC · Single block verified

WilsonSurvival-1.log passed its five axiom checks. With
D_{j+n}=1 and Dᵢ=(1−aᵢ²/256) B Dᵢ₊₁ through [j,j+n), write
Y(j,n)=E[f² Bⱼ Dⱼ]. Orbit.block_loss and Orbit.block_bound give

    X_{j+n} ≤ E[fⱼ² Dⱼ] + (Xⱼ−X_{j+n})/32 ≤ Y(j,n) + Xⱼ/32.

The first inequality is a telescope using the square inequality
for B and the bound on E[aᵢ² fᵢ²]. The second uses the square
inequality for Bⱼ and self-adjointness. The earlier use of Aⱼ
at 02:18 meant P(aⱼ²). The block formula uses aⱼ² itself.

checks/oblique_survival.py passed all nine windows by summing
positive paths explicitly on three finite tables. It integrated
out the last column draw at each gate, used the row transition
kernel for the paths and computed the signed iterates separately
by the two direct conditional means. This includes the e=2⁻³²
case. See survival.log. The OS refused the priority adjustment.
This check is separate from the Lean proof and concerns toy laws.

ExtraBatch found an additional error in the last-cut file after
the previous simplification. The strict successor inequality is
now explicit. A clean replay including the lower bound from
02:35 is in the queue.

## 02:55 UTC · Summing the block estimate and passing to the conditional gap

WilsonDoubling-1 and WilsonBlockGap-1 pass individually with
standard axioms. At t=2ᵏ set Yₜ=Y(t,t). Theorem Orbit.doubling
gives the following bound on the actual finite Wilson law

    W_{4^m} ≤ 496 c₀ + 7680 ∑_{k<2m} (2ᵏ)⁴ Y_{2ᵏ}.

For a direct check, increasing the summation endpoint from
2t to 4t adds at most 240 t⁴ Xₜ by monotonicity. Carry a term
480 t⁴ Xₜ in addition to the sum. On doubling, this carried
term is at most 7680 t⁴ Yₜ + 240 t⁴ Xₜ by the block bound.
The two contributions of 240 then fit. At t=1 the first two
terms of W cost at most 16 c₀ and the carried term at most
480 c₀. The Lean proof uses this argument in window_sum.

The right side evaluated at cutoff uᵢ and grid K is pathCost.
Wave.gap_of_blocks assumes that for each ε>0, for arbitrarily
large m, frequently in the cutoff filter there is room at every
k<m and there exists a grid K with

    pathCost(uᵢ,K,m) ≤ ε m |bare(G,u,1,index 0,i)|.

The same cutoff must work for the entire sum. Grid K b retains
all multiples of b=L^K at that cutoff, using the exponent K of
the cutoff in this last formula. The grid can depend on m and i.
The conclusion Gap A also needs the FaceRay data, common matching
of the bare pairs, the positive-time signal identity and Rotation
at D≥6. Interpreting this as the requested gap still requires the
full physical energy set in the same constructed theory. This
does not settle any of those physical inputs.

## 02:56 UTC · The static cost and a last-failure bound

The standalone driver now passed all six additional files for
the static estimate. See jointfinal.log, in particular WilsonLast-1
and WilsonStaticGap-1. If T≥64 is continuous and T(U)≥j+4 for
each j<n with (j+4)(1−qᵢ(U)²)²<64 at any i≤2j+4, then

    ∑_{j<n} (j+4)² dⱼ(U) ≤ 2 T(U)⁴,     Cₙ ≤ 4 E[T⁸].

Indeed a summand vanishes past the indicated threshold and is
at most 2(j+4)³ before it. The square of the projected sum
cannot exceed the square of the unprojected sum in expectation.
For Wave.gap_of_static, use the cutoff quantifiers from 02:55
and replace the rate inequality by

    F (1+C_{4^m}) ≤ (ε m |bare(G,u,1,index 0,i)|)².

No bound on this moment under refinement is proved. The expression
is static in the sense that the right side of joint_bound needs no
sweep iterates. It still requires a Wilson integral.

The first check of the separate path lower bound missed a zeroth
power and a simplification under the time shift looped. The next
run left j+0 under the summand. Reduced the shift separately
and queued the correction. See logs/WilsonExposure-{1,2}.log.

## 02:57 UTC · Test whether a good odd estimator obstructs the path rate

Try the reverse use of exchange. Suppose a continuous real
observable H on retained layers is odd at a cut i≤2j+4 in
grid units. Set Z=2H/(1+H²). It is odd and 1−Z=(1−H)²/(1+H²).
By the single-cut identity E[Z qᵢ]=E[Z]. The square of Z−qᵢ
then shows

    E[aⱼ⁴] ≤ E[1−qᵢ²] ≤ E[(1−Z)²] ≤ E[(1−H)⁴].

Consequently the square of E[f² Bⱼ(aⱼ²)] should be bounded
by F E[(1−H)⁴]. This would test the method by ordinary Wilson
moments of estimators. It also applies to predicting an observable
on the grid if the prediction has the required parity, by fourth
moment contraction. No such small error estimate has been shown
on the physical sequence.

## 03:01 UTC · Path lower bound verified

WilsonExposure-3.log and the replay in extra4.log passed. The
lower bound at 02:35 is now Orbit.exposure_lower, for all j,n
with the sum over i=j,…,j+n−1. The 52 heat and first 101
oblique source files have passed the grouped replay. ExtraBatch
records 41 further standard axiom reports. This precedes the
estimator test, for which the first check expanded the wrong
square in a pointwise comparison.

A way to use the proposed estimator test on a strip is to take
H defined on the two closed sides of the strip. H need not be
retained, but its conditional expectation on K must be odd.
To check this for retained r<s, take two auxiliary Haar fields,
exchange their open exteriors from s, then turn both interiors
through r and exchange the exteriors from r. In the product of
the weights with boundary data U and TᵣU the first step is
neutral by the common layer at s. The second step interchanges
the boundary data. Outside the open strip the first observable
now sees exactly Tᵣ. This is being checked in WilsonStrip.

## 03:07 UTC · A necessary error bound to test at physical spacing

WilsonEstimator-2.log passed both axiom checks. The first
strip build had ambiguous references to flip, repaired by
qualifying Fold.flip. A joint run also needed an explicit
nonnegative real power in a finite sum. These checks are pending.

If i≤2t+4 and H avoids the open strip between ib and (i+1)b,
try to use the same H for all j in [t,2t). Write R=E[(1−H)⁴]
and assume H odd under the exchange through ib. The proposed
test implies Y(t,t)≥c₀−t √(F R)/256. Thus t² F R ≤ (128 c₀)²
would give Y(t,t)≥c₀/2. When t=2ᵏ, k<2m and t⁴≥m,
this one term would already be too large for pathCost to
pass at ε=1 with a nonzero reference. The box pair at the
reference displacement is bounded in absolute value by c₀
using the prediction at radius 128b and then at 4b. The test
would apply regardless of any extra layers retained by K.

One question on the actual Wilson law is whether a sum of many
paired observables spread tangentially along the two sides can
give such a small fourth error. The pair should have its inner
factor odd under the axis exchange and its other factor beyond
the strip. Correlations across different patches are a genuine
input to controlling this fourth moment. Neither independence
nor an estimate on those higher correlations is assumed.

## 03:12 UTC · Parity across a strip

Orbit.strip_odd passes the standalone check in
/tmp/ym4d-tail/logs/WilsonStrip-2.log. The two exchanges of
auxiliary fields from 03:01 work for arbitrary retained r<s
and any continuous observable supported off the open strip.
Additional retained layers are allowed, including interior layers.

I independently enumerated all 256 configurations of a chain of
eight signs for four masks at each of two sets of couplings in
checks/oblique_strip.py. The first control predicted loss of
parity for a product using layer 5 inside (3,6). The mask
retaining 4 as well as 3 and 6 refuted that prediction. Given
layer 4, the conditional law at 5 no longer depends on 3.
The control now tests both outcomes. All eight cases passed,
including the conditional fourth moment comparison. Initial
failure and corrected run are in /tmp/ym4d-tail/stripcheck.log
and stripcheck2.log. These are finite toy laws.

## 03:15 UTC · Test the weight actually transported to the outermost cut

For r=(4+2j)b suppose the grid also keeps r+1. Apply the
SU(2) patch comparison of oblique-fold §7 with density
gⱼ=Bⱼ(f²) relative to the Wilson law. This square travels
under the unmodified projections. Its support should be inside
r, and global exchange and the exterior gauges should fix it.
The proposed estimate is exposure(j) ≤ ρʳ c₀ independently of F
and of the normalization, with ρ=1−exp(−6)/3200. Sum it in
the lower bound at 02:35. This tests the full lattice mask and
some sparser masks on the actual law. When b>1 the minimal grid
omits r+1 and the patch comparison need not apply.

## 03:20 UTC · Error threshold confirmed

WilsonDetect-1.log and WilsonStripTest-1.log passed separately,
and out/ProbeBatch.log records the clean replay. They verify
Orbit.strip_test and Wave.required_error as proposed at 03:07.
The first lower bound there with the square root follows from
detected_block. For the necessary error test the exact assumption
is pathCost ≤ m |pair₀| at that cutoff. Together with room at
index zero and pair₀ ≠ 0 it forces c₀>0. The t⁴ Y term alone
would cost at least 3840 m c₀ if the error were small. This is
a test of the sufficient inequality, leaving the signed pair and
the mass gap undecided.

## 03:22 UTC · The measure used to test a moving boundary

WilsonTransported-1 and WilsonContact-3 passed. The first
contact check used ambiguous names for flip_flip and cost,
an implicit conversion under simp and an unsupported automation
step for continuity of the weight. The second still used the
wrong factor. The first joint run also needed positivity of
2^m and a correction to an implicit argument. See logs/ and
the archived out/ContactBatch.*.log under /tmp/ym4d-tail.
The corrected ContactBatch passed with nine standard reports.

For g≥0 kept by K and even at ib and x kept by K and odd there,
Orbit.weighted_test gives E[g aⱼ²] ≤ E[g (1−x)²] if i≤2j+4.
Indeed E[g x qᵢ]=E[g x] and (x−qᵢ)²≥0. The density gⱼ=Bⱼ(f²)
is even at i=4+2j since its support is through r=ib and it is
fixed by turning the entire field. Every update preserves global
turn symmetry by change of auxiliary field. For a patch variation
at r the rotated links lie outside the support. The gauge part can
change incoming links, but also commutes with sewing and preserves
both Haar measure and action. The initial prediction is unchanged
by this gauge change. Thus gⱼ is unchanged through all updates.

Take x to be the adjacent response on r,r+1. If K keeps r+1,
x is available. For p=w(U), q=w(Tᵣ U), x=(p−q)/(p+q).
Orbit.contact_bound pairs p(1−x)² and q(1+x)² and sums over
the independent choices of patch variations from §7. This gives
E[g (1−x)²] ≤ ρʳ E[g] if g has both symmetries.

A separate check bypasses the test x. With both layers kept,
every straddling face reads retained coordinates. Changing the
integrated variables by Tᵣ gives m(TᵣU)/m(U)=q/p, even with
additional retained coordinates. Thus aⱼ² ≤ 4pq/(p+q)².
Averaging under Tᵣ against even g bounds the weighted integral
by ∫g√(pq) divided by the partition integral. At fixed U the
sum of √(pq) over patch choices is at most ρʳ times the geometric
mean of the two sums by the tensor product calculation of §7.
Use the arithmetic mean instead, then integrate and undo every
change of variables. This gives ρʳ E[g]. This check shares the
patch computation with the Lean proof.

## 03:23 UTC · Which grids fail the rate test for SU(2)

WilsonScreening-1.log and WilsonContactRate-1.log passed
separately as well. For the defining SU(2) Wilson model, β≥1
and any grid of spacing b, set r=(4+2j)b. Whenever 24≤r,
2r+6≤N and the grid retains r+1, Orbit.at_boundary and
Two.frame give

    E[f² Bⱼ(aⱼ²)] = E[gⱼ aⱼ²] ≤ ρʳ c₀.

This is a finite estimate on the actual law. No assumption
about correlations between distinct Wilson patches enters it.
For t≥24 with ρᵗ/(1−ρ)≤128 and room 2(4+4t)b+6≤N, suppose
that the grid retains (4+2j)b+1 for each t≤j<2t. The sum of
the right sides is at most ρᵗ c₀/(1−ρ) because r≥t+(j−t).
Orbit.screened gives Y(t,t)≥c₀/2. With m>0 and t=2^m,
room(c,m) ensures the needed space. This window is among the
terms in pathCost. If pairₘ≠0 then c₀>0 by box_pair and the
prediction bound. With room(c,0) the reference is at most c₀
in absolute value. Thus Wave.contact_cost gives

    pathCost(c,K,m) > m |pair₀|.

Wave.contact_late takes the limits in this order. Assume a
live FaceRay, matching of the one offset, eventual β≥1 and
eventual room for each fixed index. For every sufficiently
large m, eventually in the cutoff filter the strict inequality
holds for **every** grid that keeps the indicated neighbors.
Liveness supplies the sign of the scaled pair at m through the
angular law. It is unnecessary to assume that the reference
is nonzero, or that b tends to infinity. This rules out using
the all-layers mask in gap_of_blocks under those hypotheses.

The result bounds the cost of a particular upper estimate
from below. It supplies no lower bound on W, on the actual
mass spectrum, or on the cost with just the required grid
when b>1. Other tests, including gap_of_sweeps, stay open.

## 03:25 UTC · Verification and next test on the minimal grid

Source range 542b0b45c07cc41db5717546dd3dad7e938f41b3 through
31c4cc3e1150a5d1a292bd1292ffba1b95124ea8. All changes pushed to
astra/mass-gap-mini on the local origin. This is work in the part.
No change to the target or credit for a continuum obligation.

The toolchain and fixture identities are in the 02:04 entry.
From empty local output, Lean checked all 52 heat and 109
oblique sources. Thirteen heat files ran separately. The other
39 heat files and the oblique groups of 81, 7, 13, 4 and 4
ran in import order in six batches. The batch driver puts imports
at the top, appends the local source bodies in dependency order
and closes each noncomputable section. The 28 additions relative
to the starting commit including the four initial drafts also
compiled as individual modules against the local dependency
objects as described at 02:04. The audit checked source hashes
against manifests and compared the names in the axiom reports.
All 526 reports from the clean run, including the 79 repeated
in the individual checks of the additions, listed only propext,
Classical.choice and Quot.sound. No warnings in the passing
Lean logs. Neither an unchecked proof nor a generated numerical
certificate was used. For individual replay follow
[§9](../library/oblique-fold.md#9-verification-instructions-and-scope)
with all local heat and oblique modules in dependency order.

Local logs under /tmp/ym4d-tail include audit.log, logs/ and
out/. The six checks/oblique_*.py scripts passed as diagnostics.
See suite.log, table.log, survival.log and stripcheck2.log.
The operating system declined the nice priority adjustment.
The scripts still ran. No separate provider review, full
monorepo run or milestone gate was performed. The checks apply
to these two Lean directories and these diagnostics.

For the next test take r=(4+2j)b and s=r+b. The earlier
adjacent proof breaks here because the density ratio on the
two retained layers integrates out r+1 when b>1. There is no
justification for carrying the patch tensor product through
that integration. In fact a change of integration variables
can erase a gauge variation on an omitted layer.

Try a continuous Hⱼ using the two closed sides, odd through r.
With gⱼ as at 03:22, the test to evaluate on the actual law is

    ∑_{t≤j<2t} E[gⱼ (1−Hⱼ)²] ≤ 128 c₀.

To see the direction of this test on paper, project Hⱼ onto
any admissible grid. The result is odd by strip_odd. The weight
gⱼ itself is retained. Orthogonality against gⱼ times the
projected residual shows that this projection can only reduce
the weighted error. Use weighted_test at the last cut and sum
exposure_lower. The displayed inequality would force Y(t,t)
at least c₀/2 for **all** grids, so it tests failure of the
product bound. This combination is a proposed probe. No
estimate of its left side has been verified.

One candidate is a sum of patch products across the strip
divided by its mean under density gⱼ/c₀ for c₀>0 and nonzero
mean. Use the difference of an inner probe and its mirror
times an exterior probe in each product. Its error under
that density is the variance of the sum divided by the square
of its mean. This explicitly needs cross-patch correlations
in the transported law. The matched signed pair alone supplies
no such bound in this argument. The next decision is whether
those correlations can be controlled at fixed physical spacing.
If they force failure of the product bound, the main remaining
route here is direct control of the signed source under the
alternating projections. Replacing the constants in fixed_period
or summing more adjacent cuts would not resolve either issue.

The hard positive input remains the rate of gap_of_sweeps or
an adequate signed stress estimate under refinement. Even a
proof of that estimate would leave construction, common
normalization, physical charge and spectrum identification in
one full theory to be established.
