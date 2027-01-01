lead: OpenAI/GPT-6/configured arm-7iPDC5
lease_until: 2027-01-01T07:09Z

# The one-sided Wilson observable

## State of attack

Started 1 January 2027 at 05:11 UTC, no user deadline. Base
963c58d17200d525b256e2a1542f6ae352e5c1a7 on astra/mass-gap-mini.
Working toward [G](../library/cmtev-contract-r8.md#01-done-the-clay-contract).
The full construction and the gap remain open. Latest Lean
revision 42d82b4b1a9c5c3a2cf7c1ae62e669845ce07c8e. See
[verification](#verification) and [next decision](#next-decision).

The strongest finite result here is [Packet.exclude](../lean/oblique/ArmPacketTest.lean).
For a given continuum theory with the stated comparisons it
suffices to certify **one** filtered Wilson source on one
refinement. Its inputs are [Calibrated](../lean/oblique/ArmCalibration.lean)
and [Check](../lean/oblique/ArmOnePacket.lean), including a
one-sided error against the continuum heat law. Its conclusion
is that the full energy projection on (0,2^(−s−2)) vanishes
and that positive energy occurs. Under the stronger matching
and support assumptions packet_test also proves necessity.
The source uses time separations between 1 and 1+2^(−j) in
the short grid. The finite number of samples does not make the
continuum hypotheses finite. There is no passing physical
instance in this work.

Alternative if only convergence is available and the calibration
constants are unknown, [spectral_of_eleven](../lean/oblique/ArmPhysicalScale.lean)
uses one lag at a time with multiplier 4^⌊j/11⌋ (2^j)^8 on
arbitrarily large dyadic scales and then arbitrarily fine meshes.
The earlier Cheap condition remains another sufficient test with
its own assumptions. The bare exponential bound in
[Mixing.finite](../lean/oblique/ArmSmallBeta.lean) applies only at
|β| ≤ 1/64000. It does not prove the required relative estimate.

## Obligations

- gap: Control the normalized Wilson residual and its comparison
  error for a physical sequence, or establish the sparse relative
  lag bound, for the actual shear clover.
- gap: Construct the common continuum theory, short-distance
  operators, translation and rotation estimates and heat comparison.
  Identify the required Wilson observables in that theory. Realize
  curvature fields and short-distance laws for every required group.
- unchecked: The Lean implications and finite Wilson estimates here
  have no independent research gate yet. Their use for G remains
  conditional on all their hypotheses.

## 05:13 UTC · First test

The [last step proposed](gap--scale.md#remaining-work) concerns the
uncontrolled term in [upper_eq](../lean/oblique/WilsonShearRestriction.lean).
First compute the projection of that exact one-sided observable and
its adjoint on separated supports. Keep the slope and both orientations.
Try to bound the resulting Wilson correlations by differences of
positive quantities at successive distances. Success requires a
relative estimate through refinement. A bare bound leaves Cheap open.
Also test a conditional variance decomposition and the continuum
relation between the heat test and the spectrum. No replacement of
the Wilson measure by an arbitrary positive kernel is allowed.

Searched with rg for clover, shear, score, extra arm, Ward.signal,
stress tensor and energy-momentum in lean, parts, FINISH, open-core,
l17c and the SA index. The [port map](../library/port-map.md#0-four-facts-that-shape-the-map)
quotes CA-I 2706–2710 on the scope beyond Theorem 0. The index
entry 10.4:lem-diagonal-stress concerns diagonal stress. Here the
observable is off diagonal. The [Clay statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
and a search for lattice Ward identities serve only as context.
No fitted constants, extra axioms, gap assumption or input from the
separate Lattice, Qubit, Admissibility, Record framework or its
scale, isotropy and realized-state primitives enter the attempted estimate.

Only the named campaign branch is available on the local mirror.
No main, planning branch, PR inventory or vocabulary YAML. Direct
methodology retrieval failed. Checked cached workflow, references,
premise registry and lab tools by object ID against the base tree.
Branch lock and machine preflight succeeded. Model floor untested,
ulimit unavailable. Lean 4.33.1 runs serially with a 7000 MB cap.
Logs and scratch in /tmp/ym4d-arm.7iPDC5.

## 05:18 UTC · From a finite rotation to a wall score

Use the notation of [small_loss](../lean/oblique/WilsonPlaneAngleBound.lean)
and [ratio_squared](../lean/oblique/WilsonPlaneSpatialShift.lean).
Let D condition on both walls and C on the centered patch of radius
2q+3 on the first wall. For a positive rotation of sine y let r
be the Wilson density ratio and W the path ratio. Then Dr = W².
When 160βy ≤ 1, expect W ≤ 2. Test with (CW)² to bound
‖Dr−Cr‖² by 16‖W−CW‖². The quadratic rotation estimate should
survive division by y². The centered difference and the symmetric
error together control (r−1)/y. The intended outcome is a bound for
D−C on a corrected link score, in every spatial direction.
The first Lean drafts needed the right product namespace and an
explicit bilinear expansion. No continuum assertion follows yet.

## 05:23 UTC · Patch bound verified

Lean checked [best and squared](../lean/oblique/ArmResidual.lean),
[first_order and rotate_bound](../lean/oblique/ArmRotation.lean),
[force_bound](../lean/oblique/ArmForce.lean) and
[corrected_bound](../lean/oblique/ArmPatch.lean). For 1 ≤ β, q ≥ 3,
2q+3 < N and opposed walls starting at time 5, the translated
corrected score Z in direction 1 or 3 satisfies

    Q((D−C)Z) ≤ 32 β² · 51360 √(110592 β/q).

Q is the uncentered second moment. This is uniform in volume at fixed
β and q. It loses powers of β at weak coupling. The slope has zero
projection error and the magnetic multiplier costs at most one.
A kernel timeout on the weight proof was fixed by making the
translated fields explicit and increasing the local heartbeat budget.
Build logs in the scratch log directory, files named after each module.
Next use the reflected one-sided support to test the error against
a conditional prediction of the distant insertion. Its squared norm
should be a correlation at twice the distance.

## 05:25 UTC · Separated insertion

The next four ingredients now have Lean proofs on disk. For 4 ≤ t
and t+4 ≤ B on a period 2B lattice let H be the distant three-plane
test and translate both observables by 5. The reflected arm Z−P
belongs to the past. The prediction DH is even because the test
is deep enough for the projected gauge symmetry. Hence

    ⟨H,P⟩ = −⟨DH,Z⟩,    ‖DH‖² = ⟨H,θH⟩.

Here P is one oriented signal. The first equality uses link
integration by parts to remove ⟨H,Z⟩, conditional independence
to move Z−P across the cut and reflection to cancel ⟨DH,P⟩.
The second uses both time boundaries, including the one-link
shift of the reflected temporal links. Proof drafts needed site
types on sums, an explicit rewrite of the shifted zero site and
removal of unused instance arguments. Next assemble the orientations
and retain the reflected test norm throughout.

## 05:31 UTC · All orientations

Lean checked [loss_bound](../lean/oblique/ArmGram.lean) and
[insertion](../lean/oblique/ArmInsertion.lean) after factoring out
the nested projection identity and reducing the sums before additive
normalization. Let F = β clover and W be the sum of the projected
corrected scores, including both orientations with the same factor
1/4 as in four_terms. For every three-plane h,

    |⟨h_t,F+W⟩|² ≤ 9 cost · ⟨h_t,θ h_t⟩.

The time origin is now zero. For h = F the last factor is V(2t).
Try h = W as well. Gauge transformations trivial at the base of
the rotated link should remove every temporal link from W. This
would make W even and let us bound the doubled-distance readings
by the corresponding readings at the original separation. The
quantitative target is a uniform error on the square roots of the
two correlations.

## 05:33 UTC · Same-separation comparison and a scale check

Gauge symmetry at the tips removes the temporal links. Using
[decreasing](../lean/oblique/WilsonSliceSusConvex.lean) and
[time_mono](../lean/oblique/WilsonShearTimeLoss.lean) at distance 2d,
4 ≤ d and 4d ≤ B, Lean checked

    |√V(2d) − √G(2d)| ≤ 3√cost.

G is the ordinary even-time correlation of W. The mixed term
⟨F₂d,W⟩ has opposite signs in the two tests. The gauge proof
required the slope equation separately. Factoring the spatial sum
avoided another timeout. Logs ArmGauge.90f_faze, ArmSpatial.7qbhxinw
and ArmComparison.ju2tvrvs in the scratch log directory.

Unexpected limitation to check. On Circle.mesh put u = units n.
At reference separation u, q < u²+1. The estimated cost scales
at least as β²/u for β ≥ 1. The existing clover_decay bounds V
by 32β²/(u−7). Check the constants before using the estimate in
a relative argument. Retain the true squared projection losses
as separate inputs. They may be much smaller.

## 05:35 UTC · Resolution limit verified

For t ≥ 14, t ≤ B ≤ t²+1, all admissible q and 1 ≤ β,
[quadratic_volume](../lean/oblique/ArmResolution.lean) proves

    10⁶ |V(t)| ≤ cost.

In particular this holds at t = units n on Circle.mesh. The
constant 10⁶ is rounded down. The proof uses q ≤ t², the explicit
Tangent.price, and clover_decay before multiplication by β². Hence
the comparison with this allowance alone permits a zero correlation
on the plane even if V is positive. This is a failure of a bound.
It supplies no lower bound on an actual projection error and
excludes no field theory.

Generalized the insertion and comparison proofs to any nonnegative β
and an upper bound K on the six actual squared residuals. The proof
of [compare_at](../lean/oblique/ArmComparison.lean) now gives 3√K.
[Budget](../lean/oblique/ArmInsertion.lean) puts all six on a single
slab. Kept the explicit version. Rebuilt the affected dependency
chain. Logs include ArmComparison.suxfkkdl and ArmResolution.412h_1cc.
Next compare whole finite lists with a common K and a common patch
on a refinement. Keep the negative term and avoid division by any
potentially vanishing lag.

## 05:38 UTC · Relative transfer of a complete signed test

[cheap_of_plane](../lean/oblique/ArmMean.lean) now proves
Recovery.Cheap for Circle.localBlock from PlaneMean. For each
list of length m the absolute errors in the bare readings are
bounded by δ times the first spatial reading when 81K is at most
δ² times that reading. The list error is at most m·65·R(m)⁸
times this uniform error. Only at the end multiply by Z(n)².
There is no division by a lattice correlation. Draft repairs
included making the singleton index explicit, qualifying names
and supplying positivity of R. Logs ArmRelative.vksgchoo,
ArmSample.27luz1rd, ArmList.i_tk6w0w and ArmMean.q6b_jvvg.

Next test whether the relative loss condition can be removed
by choosing larger periods with a fixed clock, couplings and
normalizations. This changes the finite measures. Every matching
and decay statement would need to hold on the resulting sequence.
No transfer of a hypothesis from the smaller volumes is assumed.

## 05:40 UTC · Large volumes

[exists_wide](../lean/oblique/ArmVolume.lean) supplies a choice
of radii and periods for every Mesh. It preserves the time grid,
bare couplings, spacings, normalizations and timing equations.
At each fixed n choose q(n) ≥ 3 so Z(n)² cost(β(n),q(n)) < 1/(n+1).
Increase B by 2q(n)+10. For β eventually at least 1,
[limits](../lean/oblique/ArmLimit.lean) proves equivalence of any
finite normalized limits for the clover and spatial score at even
separations 2d with 4 ≤ d and 4d ≤ B+1 on this sequence.
This holds for varying d. A nonexistent limit remains possible.
The first volume draft used a missing limit lemma. The reciprocal
sequence limit works directly. Logs ArmVolume.vksnqenb and
ArmLimit.q34s2toi. Next apply the equivalence on the short tables.

## 05:42 UTC · Spectral implication

Lean verified [from_plane](../lean/oblique/ArmGrid.lean) and
[spectral_of_spatial](../lean/oblique/ArmSpectral.lean).
[PlaneTables](../lean/oblique/ArmGrid.lean) asks for convergence
of the normalized spatial readings Z(n)² G at the short table
positions. Timing makes the positions eventually even. For a
positive limiting reference, the relative price now tends to
zero. If the limiting reference vanishes, sixth-power monotonicity
gives nonpositive total cost at every list length, contradicting
the linear lower bound under absence of a gap. The remaining
finite lattice condition is [SpatialMean](../lean/oblique/ArmSpatialMean.lean).
This is a reduction. No matched theory or decay estimate has been
produced. Qualified width and alignment in the grid proof. Logs
ArmGrid.b53n59fq, ArmSpatialMean.b0q9fsm5 and ArmSpectral.zzn5631e.

Next use a different consequence of integration by parts. The
corrected score has zero prediction on distant walls. The
autocorrelation of the spatial score should therefore be bounded
by the increase of the score's squared prediction when those
walls are revealed in addition to the patch. This would convert a
decay question to one about conditional variances.

## 05:44 UTC · Prediction gain

[variance_bound](../lean/oblique/ArmVariance.lean) passed. At
separation 2d translate the patch to time 5 and add the two
planes at 5−d and 5+B−d modulo 2B. Let J predict on this union.
For each corrected score Zᵢⱼ measure

    Iᵢⱼ(d) = Q(JZᵢⱼ) − Q(CZᵢⱼ) = Q((J−C)Zᵢⱼ).

For β ≥ 0 and 4 ≤ d ≤ B−4,

    0 ≤ G(2d) ≤ 9 max Iᵢⱼ(d)

where the indices run over three colors and directions 1 and 3.
The prediction of W on the distant planes has squared norm G(2d).
Link integration by parts kills the full corrected score against
that prediction. Only the prediction difference survives. This
is a bound by an increment of squared conditional means, with no
clover term. The unused tactic in the first pullback proof was
removed. Logs ArmReveal.8ze1ifqx, ArmInnovation.rcax9h1p and
ArmVariance.pwdftj3t. Next sum these positive upper bounds as a
sufficient test, recording the lost cancellation.

## 05:46 UTC · Sufficient test and independent sign check

[GainMean](../lean/oblique/ArmCharges.lean) requires arbitrarily
small per-entry totals of Z(n)² R(j)⁸ times upper bounds on the
six prediction gains along the two successive frequent filters.
The letter Z(n) here denotes field normalization. The new test
drops the negative endpoint. The bound is stronger than needed.
It has no mixed correlation or unknown positive reference on the
right side. The uniform bound 1036802 per gain in
[cap_gain](../lean/oblique/ArmConsequence.lean) does not supply
the weighted estimate. Logs ArmCharges.jxh28_j1 and
ArmConsequence.b0m7a5d_. Check the full imported hypotheses of
spectral_of_gain during joint verification.

A different implementation in scratch chain.py inverted cyclic
Gaussian precision matrices over the rationals. It used Wick
moments and Gaussian regression for affine magnetic multipliers
with slopes 0, 1 and −2. This diagnoses the signs and projections
in a separate model. It supplies no Yang–Mills estimate.
The first run failed a mixed comparison beyond the theorem's
range. See log/chain-wide.txt. The second retained that test
separately. Of 54 runs there were 1584 in-range projection tests,
36 mixed comparisons with 4d ≤ B and 396 prediction gain tests.
All passed. Extending the two mixed error inequalities to 2d ≤ B
gave 114 violations outside the proven range. In particular take
B = 8, d = 4, precision diagonal 33/16 and neighbor entry −1,
constant multiplier. See log/chain-2.txt. Keep the original
separation restriction.

## 05:49 UTC · Direct variational test on the original boxes

At 820e31f10f4b8bc41b2b977f12bc18ae673e239a the scoped suite
matched all 1006 previous sources and checked 29 new files with
90 reports individually and in ArmBatch. Replay and joint imports
passed. Read the conditional signature of spectral_of_gain from
log/import-all-arm.log. See log/suite-820e31f10.txt.

A second route could remove the large-volume condition altogether.
Represent the difference of a function and its prediction on
the two walls by a finite sum of terms centered under local Wilson
resampling. Each resampling frees just the links out of one site
and its transverse mirror away from the walls. Multiply by the
density, telescope independent Haar averages, then divide by the
density. Reweighting is important because Wilson conditional
expectations on overlapping regions need not commute. If this
works, keep the negative endpoint by using the dual variational
principle there. The test would be exact. Its quantitative
construction would still need proof.

## 05:52 UTC · Exact finite duality

Lean checked the Haar intersection, reweighting, telescoping and
simultaneous attainment. For H at a fixed height and D the two walls,
let vₓ have zero Wilson mean when the links out of x and its
transverse mirror are freed outside D. Let g read D. Then

    2⟨g,H⟩ − Q(g) ≤ Q(DH) ≤ Q(H − ∑ vₓ).

The width is Q(H−∑vₓ−g). Equality at both ends is possible with
continuous functions at finite volume. A term vₓ can depend on all
links even though its centering is local. [resampling_iff](../lean/oblique/ArmEquivalence.lean)
uses the upper bounds on the positive terms, the lower bounds on
the subtractions and the lower reference. The resulting test is
equivalent to Cheap on the original mesh. No cost estimate, change
of period or matching assumption enters that equivalence. Drafts
needed a nonzero-period instance on the density and an explicit
argument to select which square to expand. Logs include
ArmReweight.fve3vnxm, ArmPeel.hkqzzzfk and ArmEquivalence.j7egfj7g.

Next test a necessary spatial extent for the trial. A nearer
translated pair of walls missed by all the centering sites
should give a lower bound by the reading at that shorter
separation, even if the coefficient functions are nonlocal.

## 05:57 UTC · Cost on the intervening slices

The equivalence is on branch at fb2c363d1. For a test of length
m+1 with m ≥ 1 at tolerance 1, assume the short tables, clock
alignment and positive continuum reference. For every fixed m,
eventually in n the following holds. At the last positive term m,
every centered trial v realizing the upper bound of a successful
test has

    Q(∑_{x on D+z} vₓ) ≥ L₀/64

for each z shifting the walls to within r steps of the insertion,
4 ≤ r ≤ step. Here L₀ is the positive normalized lattice reference.
See [necessary](../lean/oblique/ArmNecessary.lean). The proof uses
the fourth scale reading at most L₀/256, a signed prefix bound and
Cauchy–Schwarz against a translated wall prediction. It excludes
missing any such cut, even for globally dependent coefficients.
It does not preclude cancellations among cuts. Removed an unused
instance warning in the first slice proof. Lean checked the
conditional [spectral_of_resampling](../lean/oblique/ArmDirect.lean).
This implication does not need positivity of the reference.

For a separate check of the finite duality, scratch rational.py
used exact weighted Gram–Schmidt on contrasts in fibers of binary
and ternary sites with positive unequal rational weights. Across
40 masks it found rank equal to the number of configurations less
the number of wall states. In 160 tests, optimizing over that span
agreed with direct conditioning. Both bounds and the residual
identity passed. See log/rational-1.txt. This finite-state check
does not estimate the SU(2) observables.

## 06:00 UTC · Test a single widely separated pair

At proof revision 624060361f3d3f3f223e7c8319d2ef4040ae7a6e
the relative estimate is still open. Try a different consequence
of the rotation charge. Put hⱼ = 2^(6j) V(2ʲ). If there is no gap,
scale_hit from index one forces, for every sufficiently large s,
a k < s with 4^s times a positive constant below

    16^k ( hₖ − hₗ + 2^(k−l) hₖ )

for each l ≥ s. This uses drop with just the upper heat hypothesis.
Set s = 2i−a, l = 6i. For fixed a the k ≤ i part after division by
4^s tends to zero by convergence of h. The last term is bounded by
2^(−3a) h₀. The k > i part is bounded by 4^(−a) 16^i (hᵢ − h₆ᵢ).
Thus a bounded subsequence of that signed expression should suffice
by taking a large fixed a. No assumption h → 0. Test in Lean and
then pass just these two heights through the matched short tables.

## 06:03 UTC · An isolated pair suffices conditionally

Lean checked [peak](../lean/oblique/ArmPeak.lean),
[divergence](../lean/oblique/ArmDivergence.lean) and
[obstruction](../lean/oblique/ArmIsolated.lean). Start scale_hit at
d+1 after making the oscillation of h beyond d sufficiently small.
This eliminates the finite initial segment. If arbitrarily low
positive energies exist on the charge axis, the signed expression

    t^10 (V(t) − t^30 V(t^6)),   t = 2^i

tends to positive infinity. Assumptions here are Rotation with
D ≥ 6, Radial and the signal upper bound. With short tables and
alignment for a symmetric block the same divergence holds relative
to lag 1, first taking sufficiently fine meshes for each fixed i.
One bounded subsequence of that relative cost rules out the
gapless case. The y = t^6 endpoint cancels a possible constant
in y^6 V(y). Drafts needed a weak inequality, an unused binder
removed and explicit inclusion of the rotation. See logs
ArmPeak.y8dl9cue, ArmDivergence.wy00exem and ArmIsolated.rx1st6om.

Next check the one-lag corollary, the converse under physical
spectral support and a positive reference, and the precise
Wightman implication. No estimate for the relative cost on
refining Wilson measures has been established.

## 06:04 UTC · One-lag test and converse

Lean verified [alternatives](../lean/oblique/ArmSpectralTest.lean).
At D ≥ 6 with the same preparation, matching and radial assumptions,
it suffices to have one finite C and arbitrarily large j with

    t^10 lag(n,t) ≤ C lag(n,1),   t = 2^j

on arbitrarily fine meshes at each such j. Positivity at the fixed
farther lag permits dropping the subtraction. Conversely, under
spectral support of the measured law in the theory's energy set
and positive reference V(1), a gap gives this inequality for
all sufficiently large j and sufficiently fine meshes at each
fixed j for any C > 0. The two tests are then equivalent to the
spectral statement. No inference from the desired gap to the
physical premises has been used in the sufficient direction.
See logs ArmTen.wmqeqay8, ArmSupport.5eu87gvs, ArmSpectralTest.cel93fks.

Next check whether the single positive reading admits a better
exponent if the preparation estimates are available at D > 6.
The coefficient multiplying the old envelope is 2^(10−2D).
The proof so far used 1/4. Also test removing Radial by using
the first spectral moment directly for this positive test.

## 06:08 UTC · Use the full degree in the recurrence

The signed test was pushed at 9b95c6aa4. The positive test now
works without Radial. Fix a positive integer r with r+5 ≤ D for
the given preparation and rotation comparison. Put t = 2^j. Lean
verified [spectral_of_lag](../lean/oblique/ArmDegreeTest.lean).
It suffices to have a finite C with

    4^⌊j/r⌋ t^8 lag(n,t) ≤ C lag(n,1)

for arbitrarily large j and then arbitrarily fine n. The power
is 8+2/r up to a factor less than four. Thus r = 1 gives 10,
r = 2 gives 9 and r = 4 gives 8.5. One cannot change D or the
rotation identity without justifying the new data. The converse
uses positive V(1) and support in the physical energies.

The [first moment](../lean/oblique/ArmDegree.lean) gives
reading(k+1) ≤ 512 · 4^k hₖ. Retain 4^(−r) in the recurrence.
Absence of a gap forces [weighted](../lean/oblique/ArmWeighted.lean).
For each fixed d and all large s there is d ≤ k < s with

    4^((r+1)k) hₖ > price · 4^(rs).

Set s = i + ⌊i/r⌋ − a. The first small sample can make h at d as
small as needed. It controls k ≤ i with rounding loss at most
4^(ra+r). For k ≥ i use hᵢ at a later good sample. This proves
[growth](../lean/oblique/ArmGrowth.lean) in the absence of a gap.
An arithmetic tactic needed the natural order of i and i+⌊i/r⌋
explicitly. Logs ArmGrowth.i_5t_v65 and ArmLag.dkklb69a.

For Circle.localBlock, [trials_iff](../lean/oblique/ArmTrial.lean)
needs only an upper trial at j. Its price is the same multiplier
times Q(Hⱼ−∑vₓ), with the original lag at 1 on the right. No wall
trial g and no second distant lag. [range_required](../lean/oblique/ArmTrialRange.lean)
forces the cut bound even without matching, for all sufficiently
large j then sufficiently fine meshes at any fixed C. The bound
has content for a positive reference. See [spectral_of_trials](../lean/oblique/ArmPhysical.lean).
The proof of attainment still uses the exact wall prediction.

[critical](../lean/oblique/ArmEighth.lean) tests the endpoint
without the extra factor. The existing gapless control and its
circle comparison pass the eighth-power bound with C = 2.
The scaled payment for fixed r tends to 4^⌊j/r⌋ / 3 at each j.
This example is at the level of the numerical assumptions.
It is neither a Wilson realization nor a Wightman counterexample.
Logs ArmPhysical.9mo8hsro and ArmEighth.b45g8oxv.

## 06:11 UTC · Direct trial without the wall prediction

The scoped suite at 267af7def48a9caa6fbb1f0d2e9338c11129bd2c
passed. The first 58 modules built individually and in two batches
with 169 reports and joint signature checks. The independent
envelope.py ran the forward recurrence using exact rational numbers
on the largest nonincreasing profiles allowed by two point bounds.
For 10,931 cases with D from 6 to 14 and initial 1/2 the resulting
value was at most 1/8 against threshold 1. With the eighth-power
control profile the same upper envelope exceeded 1 in all cases.
See log/envelope-1.txt. These are scalar checks only.

Try applying peel directly to H, leaving the explicit residual
avg_D(W H)/W. Its squared size should equal the optimal squared
prediction reweighted by density(β) density(−β) on the walls.
For each fixed wall, apply the existing SU(2) coercivity estimate
at zero coupling to the sewn action. The difference from the full
action is exterior at every base with neighborhood avoiding the
wall. Use the log of W/density(β) to test whether the extra factor
necessarily diverges with the period. This would rule out the
direct construction even if correlations at fixed physical
separation are very small but positive.

## 06:15 UTC · A volume obstruction for the explicit trial

Lean checked that for f, with g the exact Wilson prediction on D,

    Eβ[stage(f)^2 | D] = g² density_D(β) density_D(−β).

Here stage is the terminal value after erasing all free sites.
[Product](../lean/oblique/ArmProduct.lean) bounds the factor from
below by 1 + |S| β²/76800 if every base in S has neighborhood
disjoint from D. Indeed, for V Haar and W the weight with retained
values fixed, set x = log(EW/W). Then x² ≤ 4(exp x + exp(−x) − 2).
The [conditional action estimate](../lean/oblique/ArmCoercivity.lean)
follows from Response.regression at coupling zero applied to the
full action minus an exterior function. Use one complete layer at
time 2 with |S| = N³ for walls starting at 5. This proves
[inflate](../lean/oblique/ArmInflation.lean).

If the short tables match with positive V(1), each fixed dyadic
reading remains a positive fraction of the reference. The fraction
need not be uniform in j. When N³β² tends to infinity, in particular
for β eventually at least 1, the raw upper trial therefore fails
at every fixed j, whatever the finite constant C. See
[failure](../lean/oblique/ArmFailure.lean). This concerns one choice
of trial. Exact attainment by peeling f−g still holds. Drafts needed
the nonzero period, a qualified local source, pointwise simplification
of integrals and removal of an unused instance. Logs include
ArmCoercivity.e53kylm1, ArmProduct.rni28kxt, ArmLayer.mk_8ccql,
ArmInflation.gaivpoxx and ArmFailure.db0163_o.

Next test how well a wall approximation a in place of g must
already predict f if the construction on f−a is to work.

## 06:16 UTC · Correction cost and a different update

For any continuous a on D, [accuracy](../lean/oblique/ArmCorrection.lean)
gives the cost of applying the same construction to f−a, then
adding a. It is at least Q(g) + N³β² Q(g−a)/76800. A good trial
of this form therefore needs an estimate on the error of a that
gets stricter as the box grows. No blanket impossibility for
wall approximations follows.

Instead take T to be the mean of all the conditional Wilson
resamplings used to define Centered. Try to prove convergence
to the exact prediction with a finite error estimate. For
F = ∑vₓ and S = ∑_{k<m} T^k F, test 2⟨S,F⟩ by the sum over sites
of twice the pairing of the local projection error with vₓ.
The corresponding quadratic form is ⟨S,(1−T)S⟩ = ⟨S,F−T^m F⟩.
Expect the sum of the squared iterates up to m to cost at most
the number of sites times ∑Q(vₓ). This would give a specified
sequence of trials with no wall prediction input.

## 06:21 UTC · Convergence of repeated Wilson resamplings

The raw-trial obstruction was pushed at a1a5cb7d1. For the
heat-bath update T, [descent](../lean/oblique/ArmDescent.lean)
proves m Q(T^m F) ≤ M ∑Q(vₓ) where M is the number of sites.
This uses positivity and symmetry of T and the telescoping
primitive. [speed](../lean/oblique/ArmIterate.lean) applies the
bound to F = f−g. The excess Q(T^m f)−Q(g) equals Q(T^m f−g).
For eventually positive reference, [mix_iff_trials](../lean/oblique/ArmBathTest.lean)
gives the test with a finite time depending on j and n.

I accidentally reused the tracked ArmSum filename in an uncommitted
draft. This made a circular import and stalled a check. Interrupted
that check, moved the new source to ArmBathSum, restored ArmSum
from the verified commit and rebuilt it. Source and object SHA-256
matched the earlier manifest at 820e31f10 exactly. No change to
ArmSum on the branch. Process listing was denied. Targeted file
handle inspection and the build logs sufficed. Other draft repairs
included unfolding bil and using subtraction cancellation explicitly.
See ArmSum.viq1w8wk, ArmBathSum.mn1cc9ku, ArmDescent.39lj0nyv,
ArmIterate.wjawpg4s and ArmBathTest.535mgf00.

Next bound ∑Q(vₓ) using Haar orthogonality after weighting by W.
Aim for κ Q(F), where κ is the ratio of largest to smallest
Wilson weights. This is likely expensive, but would specify a
finite number of updates without any unknown wall prediction.

## 06:25 UTC · Explicit duration and what it actually controls

Convergence was pushed at 423365e3e. In the auxiliary norm
∫(W f)² dHaar / Z the successive differences are orthogonal.
[bounded_decomposition](../lean/oblique/ArmWeightedPeel.lean)
gives ∑Q(vₓ) ≤ κ Q(F) whenever the conditional prediction of F
vanishes. Here κ = ‖Wβ‖∞ ‖W−β‖∞. Thus
[quantitative](../lean/oblique/ArmSpeed.lean) gives

    m (Q(T^m f) − Q(g)) ≤ M κ Q(f).

Choose m = ⌈w M κ Q(f) / L₀⌉ + 1 for the required multiplier w
and positive reference L₀. Then the weighted excess is at most L₀.
No value of g enters this choice. This can be very expensive.

Lean checked [gap_iff_schedule](../lean/oblique/ArmBathGap.lean)
with the same matching, continuum and support assumptions as
gap_iff_lag. The forward proof of sufficiency spectral_of_schedule
requires neither positive reference nor the support hypothesis.
[Scheduled](../lean/oblique/ArmSchedule.lean) asks for an upper
bound on w Q(T^m f) / L₀ in the positive case. It still costs
w Q(g) / L₀ however large m is. The remaining estimate concerns
correlations across physical distance. A rate for this auxiliary
sampler alone cannot supply it.

One draft needed an explicit type on an equality in if_neg.
Logs ArmWeightedNorm.wkt1mm4n, ArmOrthogonal.hpklypif,
ArmWeightedPeel.jfb8s_7w, ArmSpeed.pqghkxhd, ArmSchedule.c0yj0r_u
and ArmBathGap.6j6nutv_. Next check the assembled modules and
test the finite formulas with direct enumeration.

## 06:27 UTC · Existing derivative order may allow eleven more powers

At b7a742f29e34c2e4f20df3867b65b9268b74563e the scoped suite
passed with 1,087 sources and 3,219 axiom reports, including
81 new modules and 235 joint signature checks. See
log/suite-b7a742f29.txt. A finite binary analogue in enumerate.py
tested 224 cases with 3 to 5 sites and all wall assignments,
single sites or paired reflection. Exact stochastic matrices agreed
with direct minimization on each retained assignment. Detailed
balance, unchanged prediction, the raw density product and the
norm bounds held throughout 3,584 steps. This is a check of the
formulas, not a Yang–Mills estimate. See log/enumerate-1.txt.

The [rotation input](../lean/oblique/PrepareTurning.lean)
explicitly uses 2D+24 averages. Do not increase this order. But
[factor](../lean/oblique/ChargeScales.lean) uses two independent
bounds for the same order k. The physical iteration needs k ≥ 24.
Summing intermediate energies only needs k ≥ 2P+1, with P the
polynomial degree of the envelope. Try P = D+11. The original
operators meet looser polynomial bounds at P. Obtain the averaged
fields and local columns at P, keeping the original rotations.
If valid this permits r ≤ D+6 at fixed data, including D ≤ 5.
Check first that no change in time smearing enters the hypothesis.

## 06:30 UTC · More room in the physical rotation estimate

[separated](../lean/oblique/ArmJet.lean) uses k ≥ 24 and
k ≥ 2P+1 separately. At k = 2D+24 the powers of 2^i from the
iteration and 2^n from the intermediate energy occur in the
same product. P = D+11 still leaves a summable factor 2^(−n).
[summed](../lean/oblique/ArmShell.lean) and
[propagate](../lean/oblique/ArmTorque.lean) preserve the original
time averages. [enlarge](../lean/oblique/ArmReserve.lean) uses
identical operators and localization radii, checking the weaker
polynomial estimates at P. The weak translation and rotation
tests on the resulting averaged fields are the original ones at D.

Lean verified [spectral_of_sparse_lag](../lean/oblique/ArmImproved.lean)
and its converse with the additional positive reference and support
hypotheses. Now any 1 ≤ r ≤ D+6 works for the single-lag test.
For D = 5 one may use r = 11. This says nothing about existence
of the data at that degree. A draft needed Wightman.order fully
qualified. Logs ArmJet.2clx4yl1, ArmShell.bediui1o,
ArmTorque.v9p2jcoy, ArmReserve.mg33eaw5 and ArmImproved.yab3810b.

Next check admissible D from the physics. At arbitrary high cutoff
b, choose the rotation width 2/b. If all v ≥ b have N(v) ≤ c v⁵
then the quadratic comparison may improve c to K c². A small c
would force vanishing above b and hence at every cutoff. Can this
obstruction be carried to the vacuum heat and the reference lag?

## 06:33 UTC · Critical growth at high energy

The improved single-lag criterion was pushed at b7788b6f5.
For b > 0 use the rotation identity at time width 2/b, with
intermediate cutoffs 2·2^n b. If N(v) ≤ c v⁵ throughout v ≥ b
then [quadratic](../lean/oblique/ArmQuadratic.lean) gives
N(b) ≤ K c² b⁵ with K = 10 C·2⁵·4¹⁰, C the rotation cost input.
[zero_tail](../lean/oblique/ArmHighPeaks.lean) iterates this
inequality simultaneously above b for c ≤ 1/(2K). A vanishing
tail contradicts the translation response on an excited state.
The [degree floor](../lean/oblique/ArmDegreeFloor.lean) is D ≥ 5.
Thus the sparse lag test can always use at least r = 11 under
its physical hypotheses.

The first drafts needed a cancelled factor removed after field
simplification, the norm abbreviation reinstated for rewriting
and extraction of the starting cutoff from eventually_atTop.
Logs ArmHigh.2uznttlb, ArmQuadratic.8file6tw,
ArmHighPeaks.ncfch72n and ArmDegreeFloor.jpyxcat4.

To test whether this persists on vacuum columns use only energies
at or above the input cutoff in the norm and time variation
bounds. A global polynomial bound still supplies convergence.
This distinction is proved in [map_high](../lean/oblique/ArmTailMap.lean)
and [vacuum_high](../lean/oblique/ArmTailColumn.lean). Qualified
the pulse constants to avoid a name clash. Logs ArmTailMap.q3j4z02d
and ArmTailColumn.1d33q2by. Next compare a nearly maximizing
operator on that tail to its vacuum response.

## 06:36 UTC · Vacuum and reference are live

For the same nontrivial theory the vacuum cannot avoid all
high energy peaks. At every a ≥ 1, compare N(a)/(1+a)^D to
the supremum of the three vacuum column norms divided by
(1+v)^D on v ≥ a. [tail_output](../lean/oblique/ArmTailSelect.lean)
selects an input near the supremum for the operators. Apply the
local comparison at this input. [fifth](../lean/oblique/ArmTailVacuum.lean)
shows that a tail bound V v⁵ on the vacuum implies
N(a) ≤ 8 K cost(D) 2^D V a⁵. This uses D ≥ 5. Hence a fixed
fraction of v⁵ is attained by a vacuum column at arbitrarily
large v. [high_heat](../lean/oblique/ArmHighVacuum.lean)
and the first moment give, for some c > 0,

    c v⁸ < V(1/(2v)) at arbitrarily large v.

Here V(t) is again the continuum coefficient of the reflected
odd square. Thus [positive_signal](../lean/oblique/ArmSignal.lean)
holds at every positive time. This removes the reference
positivity assumption under the physical data. It does not
identify the support with the physical energies. Drafts needed
a redundant ring removed and explicit power multiplication.
Logs ArmTailSelect.5hgpv24d, ArmTailVacuum.ff5wkwsf,
ArmHighVacuum.vlul4vgf and ArmSignal.g6pdrbgp.

Next investigate a consequence on the original lattice. The
short tables only match at and just beyond time 1. A positive
polynomial comparison could give lower bounds at times below
1, where high_heat forces growth. An upper bound at these
times would require a separate justification.

## 06:40 UTC · Earlier Wilson readings from the short tables

Pushed the ultraviolet and reference results at ccf11e2c0.
Fix an earlier time δ = tick k. Write h = tick(k+i) and use
the integer n = (1−δ)/h and odd m = 2i+1. For all x ≥ 0,

    x^n (1 + (n/m)(1−x))^m ≤ 1.

If the base is negative, odd m suffices. Otherwise bound both
powers by exponentials. Their exponents cancel. Substitute the
square of the real transfer parameter. Apply the resulting
nonnegative polynomial to the exact Hankel form starting at δ
using [lattice](../lean/oblique/ArmEarlierLattice.lean). This
provides a signed lower bound using just the table entries
1+s h for 0 ≤ s ≤ m. No spectral representation on a time circle
or inequality x ≤ 1 was assumed.

For x = exp(−h E), u = (1−δ) E, the polynomial without x^n lies
between exp(u/(1+h E+u/m)) and exp u. After multiplication by
exp(−E) use dominated convergence at positive δ. Take the mesh
limit for each fixed polynomial first. [earlier](../lean/oblique/ArmEarlierBound.lean)
shows that any strict lower bound on V(δ) relative to V(1)
holds eventually on the Wilson lattice, for every sufficiently
large k. No symmetry beyond the block data and no positivity
at time 1 required in this step. Logs ArmBackward.tr22s218,
ArmMinorant._njs7mzr, ArmEarlierTime.2ryzxx26,
ArmEarlierLattice.6tyus8uu, ArmEuler.gzshf0m6,
ArmEarlyKernel._dhagfmw, ArmEarlyIntegral.5h4phowp and
ArmEarlierBound.qzo_5rq_. Drafts needed a direct degree
bound, a real power limit by comparison and redundant
arithmetic tactics removed.

Next combine this with the ultraviolet peaks and the bare
clover bound to constrain the normalization of the matched
observable.

## 06:42 UTC · Bare reference and the resulting gap criterion

Earlier-time extrapolation pushed at b4ffeb42d.
[mandatory](../lean/oblique/ArmForced.lean) gives c > 0 and
arbitrarily small δ = 1/(2·32^k) with

    c lag(n,1) < δ⁸ early(n,k)

for every sufficiently fine n at each such k. The actual time
index on the right is L.t n δ. This holds for any matched block
with the clock alignment and stated continuum inputs. For the
single clover [early_cost](../lean/oblique/ArmEarlyCost.lean)
bounds that index times the early reading by 5374781568 Z(n)²,
uniformly in the nonnegative bare coupling. At time 1 the
reading equals Z(n)² bare(n,0), where bare includes β² and
omits Z(n)². Thus [bare_decay](../lean/oblique/ArmPhysicalScale.lean)
gives bare(n,0)/a(n) → 0. For any additional table scale w at
which the reference tends to a positive finite limit,
w(n) Z(n)² a(n) → ∞. One cannot drop w without specifying the
normalization. These are necessary conditions for matching.
They only give upper control of the bare denominator.

At fixed continuum assumptions and short tables, the two
sufficient tests are [spectral_of_eleven](../lean/oblique/ArmPhysicalScale.lean)
and [spectral_of_updates](../lean/oblique/ArmCriterion.lean).
The converse in [equivalence](../lean/oblique/ArmCriterion.lean)
uses physical spectral support. The positivity at the reference
and the minimum degree follow from the other assumptions.
A draft used Raw.fixed outside its imports. The reference
argument now uses Recovery.normalize directly and drops the
timing premise for that step. Logs ArmShortTicks.qwrih8wy,
ArmForced.f93ajrb0, ArmEarlyCost.7aflt930, ArmShrink.h9ex4zgf,
ArmPhysicalScale.y0r9c48f and ArmCriterion.zlm_qfiy.
Next verify the assembled declarations and check the one-sided
formula independently on finite data.

## 06:47 UTC · Checks through 1bd03aa2e and a further Wilson test

The assembled suite at 1bd03aa2e passed. Scratch logs for this
step are under the existing arm-7iPDC5 scratch directory. See
log/suite-1bd03aa2e.txt, digest
e995f85d1428f8371fcac598e5cf1ad5c7ce40332f693d7d991802125002bf09.
All 110 new modules checked individually, then in batches with
kernel replay. Joint imports check 300 reports on this work,
3284 in the 1116-module heat and oblique scope, all confined to
propext, Classical.choice and Quot.sound. Prior sources checked
against recorded builds. A scratch signal.py collided with the
Python module before Lean could run. See log/name-collision.txt,
corrected to check_signal.py. In log/backcheck.txt a separate
rational calculation with repeated two-point filters checked
5760 Hankel trials, including 960 equalities and 2263 strictly
negative lower bounds. The even alternative fails already at
degree two, x = 4, shift 2. Also 4096 degree comparisons.
These finite tests cannot supply the Wilson inequality.

Next test small |β| on the actual time cuts. Try to avoid a
wall volume factor in the oscillation estimate, first for the
clover at a single site. If the bare reading decays exponentially
in the time index even there, matching at all fixed times with
positive signal should force a very large normalization. A
relative estimate would be stronger still.

## 06:49 UTC · Volume independent exponential estimate on time translates

[Footprint](../lean/oblique/ArmFootprint.lean) places the actual
shear clover in Local.patch N. Reflection centers all its time
translates. [TimeRadius](../lean/oblique/ArmTimeRadius.lean)
uses cyclic time alone for the depth. Updates inside price < 1
leave the translated clover unchanged. Apply the single site
comparison to both signs of the source. Thus for |β| ≤ 1/64000
and 2t ≤ N the [finite estimate](../lean/oblique/ArmSmallBeta.lean)
is 2^t |V(β clover,t)| ≤ 64000 β². This includes all real β
in that interval. No wall volume enters. Logs ArmFootprint.z5b9q0v4,
ArmTimeRadius.7yzpcmzu, ArmOscillation.35ljmu5e, ArmSmallBeta._5unll3p.
Drafts had an unused instance and an ambiguous Pi.single domain.
This uses the existing WilsonInfluence constants. Larger β and
relative estimates are outside this step. Next apply Raw.fixed
at arbitrarily large fixed times.

## 06:52 UTC · Normalization forced in the small coefficient region

The finite time estimate was pushed at 4fa354ac6. On any
aligned mesh with short tables and V(1)>0, [tiny](../lean/oblique/ArmSeparation.lean)
proves for every fixed natural K and real C, eventually in n
whenever the coefficient is small,

    C 2^(K step) bare(n,0) < β(n)².

Take j fixed with 2^j > K, apply Raw.fixed and absorb its
possibly tiny positive constant as step increases. Thus
[huge](../lean/oblique/ArmNormalization.lean) forces
w Z² β² > C 2^(K step) under any normalization w giving a
positive limit at unit time. With any fixed exponential ceiling
for that product, [away](../lean/oblique/ArmNormalization.lean)
excludes the entire interval and [unavoidable](../lean/oblique/ArmPenalty.lean)
rules out the raw trial even without a lower coupling hypothesis.
These implications allow the ceiling to fail. The tables permit
an arbitrary normalization. Iterating projections on translated
pairs of opposed walls would require nesting. The far wall moves
in the wrong direction, so I did not infer relative decay that way.
Logs ArmSeparation.6ex91f_2, ArmNormalization.oah49ccf and
ArmPenalty.vj_h1nm5. Fixed an ambiguous step and a wrong namespace
in drafts.

Next use the charge recurrence at a finite scale. Test if one
upper estimate at one dyadic lag can certify a specific energy
band with explicit tolerances on finitely many short samples.
This would remove the need for arbitrarily many infrared scales
in a sufficient test with known comparison constants.

## 06:56 UTC · Finite band and short sample bound

Small coefficient consequences pushed at 45fe068d5. With a
rotation comparison J of degree P put F = budget(J)² / J.C,
U ≥ V(1), Z ≥ V(2^i). [Pass](../lean/oblique/ArmSingle.lean)
requires r+5 ≤ P and

    1024 J.B ≤ 4^(rs) F
    524288 · 4^(ri+i) U ≤ 4^(rs) F
    524288 · 4^s · 2^(6i) Z ≤ F.

If W(s+1)>F the last peak before s gives a contradiction
from the second test for k<i, the third for k≥i. Thus
[clear](../lean/oblique/ArmBand.lean) forces the field norm
at 1/(2 R(s+1)) to vanish. This calculation stays at one
finite scale.

[forecast](../lean/oblique/ArmForecast.lean) is the short
polynomial estimate plus its cost times the first second
difference. It bounds the remote continuum value above
without any V(1/2) input. Absolute per-entry errors ε cost
ε times the sum of absolute coefficients plus 4ε times the
cost, by [certified](../lean/oblique/ArmTolerance.lean).
There is no small conditioning constant assumed. Logs
ArmSingle.2m4hcbrm, ArmBand.4jk3z2d6, ArmForecast.cr4b3z12,
ArmTolerance.1doooac2. Fixed ambiguous namespaces,
normalization at index zero and positivity of R in drafts.

Next expose the continuum constants and pass to the physical
energy projection. For the converse test whether a spectral
gap and supported matched law ensure the finite test can pass
despite the coefficient cost.

## 06:57 UTC · An explicit interval in the original physical measure

Finite inequalities pushed at 303d9f9cc. Under [Calibrated](../lean/oblique/ArmCalibration.lean),
[interval and wilson](../lean/oblique/ArmInterval.lean) give
E((0,2^(−s−2)))=0 together with SpectralGap E, for one
[Test](../lean/oblique/ArmRecord.lean). No spectral support,
alignment, extra infrared samples, limiting table match or
energy input for p besides its intrinsic heat law in this
implication. The error must bound the difference from p's
continuum samples. The new finite part cannot check that
difference without information about the physical theory.

The calibration contains the actual averaged corners and
thermal comparison. One can use B from UV, and

    C = max((8 K Pulse.cost(P))² exp(1), rotationCost(P,A))

given the inputs to of_bounds including LocalEstimate at K,
the temperature bound, rotation and translations. Calibration
exists for P=D+11 under the earlier ShortDistance assumptions.
The proof does not compute these constants for Yang–Mills.
Logs ArmRecord.9pnnovug, ArmCalibration.g592wnpz and
ArmInterval.og32vcl5.

## 07:00 UTC · Finite criterion in both directions

Physical interval pushed at 2abf075f0. In [finite_test](../lean/oblique/ArmFiniteTest.lean)
the gap is equivalent to existence of a passing row at some
s for every calibrated B,C at P=D+11, under table matching
and spectral support. No clock alignment or symmetry of the
block is used here. [Slack](../lean/oblique/ArmAttain.lean)
takes r=2 and s=2i. The edge beats t^10, so the third test
allows a strict margin for all sufficiently large i. The
first two are eventually automatic with U=V(1)+1. For each
i choose a sufficiently fine short grid, then choose the
[positive tolerance](../lean/oblique/ArmMargin.lean) before
the refinement. Convergence of that fixed finite list
supplies [a witness](../lean/oblique/ArmOneMesh.lean).
This is existence conditional on the stated data. The
coefficient growth may make the required precision extreme.
Corrected the direction of a denominator inequality and
an exponent split in drafts. Logs ArmMargin.gche0xuh,
ArmOneMesh.k4qmsbut, ArmAttain.7ij9h5l4 and ArmFiniteTest.dul188si.

New approach to the actual Wilson observable. Put
qₙ(x)=(1+bendₙ(x))/2. For 0≤x≤1 I get qₙ₊₁≥qₙ⁴.
The numerator of the difference is
(1−b)² (15−6b−b²) at b=bendₙ. Also q₀²≥x. Try using
qₙ^(2m) as a square majorant for x^(m·4ⁿ). It may give
a finite criterion using a positive Wilson packet with no
second-difference correction. Check whether the same upper
estimate from the current forecast proves completeness.

## 07:05 UTC · Square majorant with the exact time and no additive correction

Finite converse pushed at 757aaf221.
[cover](../lean/oblique/ArmCover.lean) proves qₙ(x)² ≥ x^(4ⁿ)
on the unit interval. The quartic inequality in the previous
entry has denominator 16. Also qₙ²−bendₙ=(1−bendₙ)²/4,
bounded above by 16ⁿ(1−x)². Hence for m=2k·2^j and n=2j,

    x^(m 4ⁿ) ≤ (qₙ^m)² ≤ bendₙ^m + m 16ⁿ (1−x)².

[Enclose](../lean/oblique/ArmBend.lean) proves this on [0,1].
At 2k≤2^j the half polynomial has degree at most width j.
[Bounds](../lean/oblique/ArmWindow.lean) integrates the
inequality with the full positive heat law. The middle term
becomes a single short quadratic form between V(1+k) and
the previous forecast. The analytic bound concerns the
continuum law. Applying it to arbitrary finite-volume spectral
modes above one would be wrong.

Logs ArmCover.5ecgjhd6, ArmBend.pn0rbmis,
ArmShortSquare.p42di7jr, ArmFunctional.jtg2ggl_,
ArmWindow.u28657i3. Drafts needed explicit exponent
rewrites, a qualified count_cost and lambda reduction.

## 07:06 UTC · One filtered Wilson trial on a single mesh

Square estimate pushed at 2eb7c79be. [gram](../lean/oblique/ArmCompressed.lean)
writes the short quadratic form as the Wilson prediction
of an explicit source, squared and averaged. The source uses
the coefficients of q₂ⱼ^m, the block X, and only the original
grid. [best](../lean/oblique/ArmOnePacket.lean) permits any
sum of terms centered by conditional expectation on site pairs
outside the retained region. Its squared residual majorizes
the prediction and the best value is attained.

[Check](../lean/oblique/ArmOnePacket.lean) uses a positive
reference, scale V(1)/lag(1), and a one-sided error ε for that
filtered reading, at most its normalized lattice value. This
fixes the scale and prevents using a zero reading with large
additive slack. An earlier draft left both adjustable. Under
calibration, [exclude](../lean/oblique/ArmPacketTest.lean)
gives the open interval directly. The reverse uses full
table matching and physical support. [Fit](../lean/oblique/ArmFit.lean)
first fixes j, then uses scalar convergence of the short form.
No bound on the error at a specified refinement follows from
that convergence alone.

Logs ArmCompressed.af1cilc7, ArmOnePacket.enhar4qq,
ArmFit.671x06mv and ArmPacketTest.6qs_34xm.
Next compare with a separate rational calculation using
Chebyshev polynomials and run the assembled scope.

## 07:07 UTC · Combined-build correction and independent diagnostics

Packet criterion pushed at 0689a93e5. The combined run failed
in ArmMargin even though individual files had passed. With
both import paths open the name vanishes resolved to the
spatial estimate in ArmVolume. Qualifying Recovery.vanishes
identifies the intended short-grid limit. Failure logs in
log/suite-0689a93e5.txt and log/failed-0689a93e5.log. Rebuild
the affected chain and check the combined declarations again.

In packet_check.py the three-term recurrence computes the
coefficients of (3+T_{2ⁿ}(2x−1))/4 independently. Exact
convolution, powers and finite moments checked 25 mixtures
and 75 mode bounds (56 strict lower inequalities). For j=k=1
the lower bound fails at x=4, outside the stated domain.
The coefficient 1-norm of the full square already exceeds
2^5111 at j=3, k=1. Direct entry errors can be enormously
amplified. A separate forward calculation of the recurrence
with threshold one and the largest profiles allowed by the
inequalities reached at most one in 6045 boundary tests.
See log/packet-check.txt. These diagnostics have no role as
proof steps.

## 07:09 UTC · Verification after the name correction

The build of ArmMargin and its twelve affected successors passed.
The combined build, LeanChecker replay and joint imports passed
at 42d82b4b1. Earlier logs are retained, including the failure.

## Verification

All 137 added Arm modules built individually under Lean 4.33.1,
using the sa-ym4-lean-3932084a fixture with Mathlib. The same
sources were also built in five cumulative batches with kernel
replay from imports. Checked 363 exported reports from this work
by joint import, including the signatures of exclude, packet_test
and finite. Across the 52 heat and 1091 oblique files the 3347
axiom reports used only propext, Classical.choice and Quot.sound.
For 1006 inherited sources the scoped suite matched source texts,
manifests and prior build and replay records. Those modules were
not rebuilt from scratch. For a clean build put a fresh output
directory first in LEAN_PATH and in local import order use
`lean -R "$(dirname "$f")" -o "$out/$m.olean" "$f"` with source
path f and module stem m. No compiled evaluator in the new proofs.

Under the scratch directory listed at the start, the runner is
check_mixing.py. SHA-256 for log/suite-42d82b4b1.txt is
2604c1b9fd799a40a7f3f850ce45c403023d483fad107708eb449bf738af6554.
See log/import-all-mixing.log and log/replay-MixingBatch.log.
The digest of log/proofs.sha256, one SHA-256 and two spaces
before each target-relative Arm source path in sorted order, is
178320402e122550f9c0d022eee42a7c5fa3c15f236e083a3f8d8f23236095b8.
Build products and full logs stay local. The arithmetic checks in
this file are separate implementations on finite examples. They
do not check the continuum construction. No monorepo-wide build,
vocabulary lint, external review, publication or PR. No process
rules changed. The combined check caught a real name collision
missed by individual builds.

## Next decision

Use [the explicit field](../lean/oblique/ArmCompressed.lean)
for X = Circle.localBlock on a physical mesh. For k = 2^i−1
and 2k ≤ 2^j, put w = V(1)/lag(1), F = threshold(P,C),
H = field(n,j,k). The main unresolved dynamical inequality is

    524288 · 4^s · 2^(6i) · (w Q(H−∑vₓ) + ε) ≤ F

with site-pair centering on the stated mask, the two earlier
bounds of Pass, and the same ε satisfying Check. The best
residual equals the conditional prediction. A proof needs an
upper estimate relative to lag(1) with control of the error
for that same short combination. Merely changing the filter,
choosing a larger resampling time, or tightening constants in
the bare bound supplies none of this. The existing absolute
patch estimate loses the reference on the quadratic mesh.
The raw Haar trial incurs the volume cost. The critical example
survives an eighth-power test.

The next hard calculation is to estimate the conditional
second moment of the combined clover after Wilson integration
by parts, keeping its extra arm and the mixed terms between
times. A bound on each summand with absolute coefficients
would pay the large coefficient norm. An alternative is the
original unfiltered relative test if a weak-coupling estimate
at separated times becomes available. No such estimate or
physical calibration was obtained. These are research gaps,
with no impossibility claim. More changes of powers or
equivalent scalar tests would not address them.

Resume on astra/mass-gap-mini with
`$physics-loop --mode resume --loop ym4d-hard-route-20261030`
and this part file. The campaign branch is on the local mirror.
