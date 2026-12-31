lead: OpenAI/GPT-6/configured plane-20261231
lease_until: 2026-12-31T11:33Z

# Nonlinear tests on a time plane

## State of attack

Started 2026-12-31 at 08:24 UTC, no user deadline. The source is
b101e2014041079c1993984b07e0528bab7e311e on astra/mass-gap-mini.
Target [G with E, F and S](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
for each group. Research in progress. No claim of a gap.

**Main estimate.** At fixed positive β in the SU(2) Wilson law,
one spatial patch at time zero recovers the transverse correlation
difference for every pair of lags in a fixed finite range. The error
can be made arbitrarily small uniformly on sufficiently large even
tori. See [the trial](../lean/oblique/WilsonPlaneZeroPatch.lean),
[the error identity](../lean/oblique/WilsonPlanePatchScore.lean),
[the estimate](../lean/oblique/WilsonPlaneLocalLags.lean) and
[the weighted grid](../lean/oblique/WilsonPlaneLocalGrid.lean).
The patch can grow with the cutoff. The
[conditional criterion](../lean/oblique/WilsonPlaneLocalCriterion.lean)
still requires control of the size of the correlations themselves.

Other results include a [shrinking patch for one mixed observable](../lean/oblique/WilsonPlaneSubquarter.lean),
[the endpoint limitation of that bound](../lean/oblique/WilsonPlaneEndpoint.lean),
[a transfer counterexample](../lean/oblique/WilsonPlaneInvisible.lean)
and [a diagonal selection for the fixture](../lean/oblique/WilsonPlaneFixture.lean).
See [verification and open work](#verification-and-open-work) for
the tested revision and the remaining proof obligations.

## Repo search

Searched the available Lean, parts, library and CA index for one-plane
tests, nonlinear slice estimates, curvature, affine trials, mass gap
and gapless controls. CA-III 10.7 in the index uses a gap as input.
The [slice attempt](gap--slices.md#remaining-decisions-in-order) leaves
a lower estimate open. [Curvature.bounds](../lean/oblique/WilsonSliceCurvatureWall.lean)
bounds the trial from above by the squared difference of two predictions.
[Time.gram](../lean/oblique/WilsonTimeGram.lean) computes that square
using both planes. [Curvature.gap](../lean/oblique/WilsonSliceCurvatureGap.lean)
requires an excess above 72, with a fixed order of limits.

The local origin advertises only this branch. Main, the planning ref,
the PR inventory and vocabulary lint are unavailable. No novelty claim.
Used cached workflow, skill, premise registry and lab tools after git
blob checks. Dry push and machine preflight passed. Model floor untested,
ulimit unavailable. Branch lock and one Lean job at a time, 7000 MB.
Logs in /tmp/ym4d-plane/log.

## Obligations

- gap: prove enough loss of the transverse Wilson correlation in physical
  units as the spacing goes to zero, starting with SU(2).
- gap: realize the continuum data and full spectral threshold, establish
  matching and construct the common theory with the required fields
  and short-distance laws for every target group.

## Plan

Start from the finite Wilson law on the even periodic cube. Use no
framework axioms or primitives, fitted scales or assumed gap. First,
test the nonlinear conditional mean of the translated difference on
the near plane. Bound the cost of omitting the other plane in units
of the signal. Check vanishing signals and the wrap around the torus.
Second, test whether multiple time separations let the trial profit
from cancellations between the two predictions. Third, seek a direct
estimate on the scale dependence of the mark using the local action.
The target is a lower estimate that survives refinement. Optimizing
a trial or repackaging the same open estimate alone cannot settle G.

## 08:28 UTC · Lower bound on the first entropy increments

For a block of n consecutive time planes let J(n) be the Wilson
expectation of the log of its unnormalized marginal. Put W=J(N)
and Z=exp J(0), N=2H. For every t≥4 up to H, try to prove

    H (J(t+1)−J(1)) ≥ t (W−log Z)/2.

Convexity alone gives the opposite comparison with the slope
to the midpoint. The new ingredient is a variational comparison
with a path formed from successive Wilson block conditionals.
Partition a half-period into widths h_j between 2 and t. Multiply
the upper Wilson weights across that path. Put the square roots
of the original plane densities at its two ends. The Haar integral
is at most Z√Z by Cauchy on the opposed path. From below use the
log inequality with one Wilson block conditional at a time, working
backwards. The endpoint logs cancel after expectation. This should
give ∑(J(h_j+1)−J(1)) ≥ (W−log Z)/2. Convexity bounds each term by
h_j/t times the desired increment. A remainder of one requires
a split into t−1 and 2. No uniform spectral estimate is used.

For t much smaller than H the price of keeping [0,H] instead of
{0}, for a bounded mark on [−t,0], involves

    I = J(H+1+t)−J(H+1)−J(1+t)+J(1).

Try to bound qI by the same thermal cost as in
[Partition.curvature](../lean/oblique/WilsonSliceThermal.lean) for
q t ≤ H−2s and partition widths s,H−s. Earlier estimates there
control displacement near the midpoint. Here one of the intervals
starts at a single plane. Pass to normalized observations if the
error survives the scale factors. First test the finite estimate.

## 08:31 UTC · Conditional inequality and joining

Lean checked [Region.variational](../lean/oblique/WilsonPlaneVariation.lean)
and [Strip.chain](../lean/oblique/WilsonPlaneChain.lean). For retained
sets A⊆B, positive continuous f on B and Haar averaging P on A,
the Wilson expectation of log(f/Pf) is at most K(B)−K(A).
The ratio f m_A / ((P f) m_B) has mean one by integrating first
off B and then off A. Here m denotes unnormalized marginal density
and K its expected log. Take f to be the weight of a slab times
a function of its right plane. Averaging on the left composes
across adjacent intervals. The shared faces receive two halves.
Initial rewrites of integrals needed explicit functions. The second
file needed an unused instance removed. The next estimate concerns
the full half-period and both endpoints.

## 08:33 UTC · From one plane to any block

[Endpoints](../lean/oblique/WilsonPlaneEndpoints.lean),
[Slope](../lean/oblique/WilsonPlaneSlope.lean) and
[Floor](../lean/oblique/WilsonPlaneFloor.lean) passed. Fourteen
axiom reports through Floor. Fixed a cast in Cauchy, the reflection
orientation, a missing left margin in the split, an implicit period
and unused instances. Only propext, Classical.choice and Quot.sound.

Write v=(W−log Z)/N and G(t)=J(t+1)−J(1)−t v. Strip.floor
proves G(t)≥0 already for 3≤t and t+1<N. It assumes the partition
of one half-period, trace continuity, cyclicity, inversion symmetry
and the countability and probability instances. No sign of β is
required. The split takes min(t,n−2) when n>t, leaving at least
two sites of width. At the far end take g=√m_b. If S denotes the
integrated upper weight between opposite planes, reflection and
gauge invariance give S²=m_{a,b}. On the starting plane the square
of the integral of S g is bounded by m_a Z by Cauchy. Translation
makes the two mean endpoint logs agree.

Independent check of the slope, on a finite symmetric positive
transfer matrix. For a positive Perron vector u and eigenvalue λ,
use the Markov transition T(x,y)u(y)/(λu(x)). The relative entropy
of the periodic t-step conditional against these transitions is
J(t+1)−J(1)−t W/N+t log λ. The log u terms cancel by stationarity.
The even trace satisfies Z≥λ^N. This uses a different derivation
on finite states only. It supplies no premise to the Wilson proof.
Next price the loss on the whole second plane.

## 08:34 UTC · The cost of the opposite block

[Budget](../lean/oblique/WilsonPlaneBudget.lean) passed with three
reports. Strip.cost restores the two discarded lower terms in the
derivation of Partition.curvature. For the partition p of widths
s,H−s with cost T=log B(s)+log B(H−s)−log Z,

    G(N−2s)+G(2s) ≤ T.

B is the Haar integral of the squared path in the designated strip.
For d,t≥3, q≥1 and d+qt+2s≤N, Strip.bound proves

    q (J(d+1+t)−J(d+1)−J(t+1)+J(1)) ≤ T.

Indeed convexity bounds the left side by G(d+qt)−G(d)−qG(t).
The slope result bounds this by G(d+qt). Convexity and G(0)=0
give G(d+qt)≤G(N−2s). This controls all increments from just one
plane without a factor proportional to its area. T still depends on
the lattice. Next attach the mark to the plane and pass to the
weighted curvature sum.

## 08:39 UTC · A nonlinear trial and its loss

[Halves](../lean/oblique/WilsonPlaneHalves.lean),
[Marks](../lean/oblique/WilsonPlaneMarks.lean) and
[Optimal](../lean/oblique/WilsonPlaneOptimal.lean) passed with 13
reports. Corrected the block namespace, a residue cast and implicit
projection arguments. Let X=M(−a)−M(−b) for the transverse mark M.
For trace bounded by one and times a,b≥5 satisfying Ready and
max(a,b)+2≤t, take the conditional mean g of X on all links
based at time zero. For H+qt+2s≤N and q≥1,

    0 ≤ q (C(2a)−2C(a+b)+C(2b)−evidence(g)) ≤ 256 T.

The lower and upper estimates concern actual finite periodic Wilson
expectations. The full forward half prediction has the stated norm
squared by reflection. Orthogonality identifies its loss on the plane
with the squared difference of predictions. The conditional inequality
for any observation of absolute value ≤M on [−t,0] gives 4 M² T/q.
Here |X|≤8. The plane trial attains the maximum over continuous wall
tests, even at zero energy. This does not show the maximum is positive.
Next sum over the grid and identify a sufficient scale condition for
the error to vanish.

## 08:42 UTC · Recovering the full curvature at fixed grid size

[Grid](../lean/oblique/WilsonPlaneGrid.lean) and
[Limit](../lean/oblique/WilsonPlaneLimit.lean) passed with six reports.
Resolved the half-period name and the order of a dependent rewrite.
For q=multiples(c,m), t=4 shell(c,m) and s=⌊H/4⌋ every mark on the
grid fits. With S the weighted signal, T the unmarked thermal cost,
D the full measured curvature and P the best plane measurement,

    0 ≤ q (D−P) ≤ 256 T ∑ U_i.

For SU(2), if w² T=o(length) in the sense of Dyadic.sublinear_cost
and the grid eventually fits, recover proves w² (D−P) tends to zero
for every fixed m. The full surplus D−72 S equals 362880 C_4 minus
the right endpoint by Curvature.telescope. The estimate does not
bound S or the endpoint, or prove the cost hypothesis. No uniformity
in m is asserted.

Next try to avoid using the total entropy of a thermal partition.
The loss equals a conditional covariance of reflected differences
given just the near plane. A general obstruction for the loss of
a single insertion need not work on a difference. In the four-state
example in the slice notes at 01:05 the commuting contribution cancels.
Examine a direct bound for differences before claiming any relative
control.

## 08:43 UTC · A test of relative recovery

There is a four-state candidate with both physical length and steps
per unit length tending to infinity. Use a common and a rare sector,
each with two signs. In the sign-even space let the transfer act as
the stochastic projection of weights 1,r², normalized, plus u times
its complement. In the odd space take (1−r²) times the projection
on (1,r) with these same weights. The mark is sign on the rare
sector and zero on the common sector. Put H=k², r=1/(4H), u^k=1/2.
The coupling of the surviving odd mode to the fast even mode should
give a correlation of order r⁴. A single plane sees a further small
factor from the small value of the odd mode on the rare sector.
Try to show this with a bounded trace at every time, nonzero limiting
correlations in units k^8, and vanishing scaled one-plane power
even on translated differences. This tests only general transfer
arguments. The four states have no Wilson action or spatial locality.

## 08:46 UTC · Positive kernels and the ring trace

[Transfer](../lean/oblique/WilsonPlaneRare.lean),
[parameters](../lean/oblique/WilsonPlaneParameter.lean),
[positivity](../lean/oblique/WilsonPlanePositive.lean) and
[ring](../lean/oblique/WilsonPlaneRing.lean) passed with 17 reports.
Used the sign basis, the intermediate value theorem and Bernoulli's
inequality. Fixed sign simplification, the order of addition in the
power bound, an unused hypothesis and the scalar inverse lemma.
For k≥1 all positive powers have strictly positive entries. The
transfer is reversible, stochastic and positive semidefinite in
its invariant metric. At any positive n its trace is between one
and three. With v=1−r², Z=1+u^n+v^n, and 0<i<n, the normalized
correlation at separation i is

    r⁴ ((r²+u^i) v^(n−i) + v^i (r²+u^(n−i))) / ((1+r²)(1+r⁴) Z).

Now test the recovery loss on n=2k², first for a single difference
and then for the physical mesh.

## 08:49 UTC · The full difference can be missed

[Pin](../lean/oblique/WilsonPlanePin.lean),
[Score](../lean/oblique/WilsonPlaneScore.lean),
[Modes](../lean/oblique/WilsonPlaneModes.lean) and
[Invisible](../lean/oblique/WilsonPlaneInvisible.lean) passed with
14 reports. Fixed positivity goals, a tactic indentation, unused
simplifications, division in the scale limit and a closed goal.
For any g on the four states let Q be its squared pairing with the
difference of two marks divided by its second moment, zero at zero
denominator. The unnormalized pin mass at x is (T^n)_{xx}.
Every common state has mass ≥1/4, every rare state ≥r²/4.
The corresponding first moments for a single insertion are at most
2r³ and 2r⁴ in absolute value. Rare.uniform proves

    0 ≤ Q ≤ 256 r⁶

for all pairs of insertion times strictly between zero and n. Take
n=2k². In units of 512 k^8 the correlation at any fixed positive
integer m times k tends to 2^(−m). At a=k and b=2k the scaled
C(2a)−2C(a+b)+C(2b) thus tends to 1/16. The scaled Q tends to zero
even when the test changes with k. Rare.retained_loss checks the
limit of the deficit directly.

Independent calculation of the surviving term. In the sector inner
product of weights 1,r² use the even eigenvector (−r,1/r) divided by
√(1+r²) and the odd vector (1,r) divided by √(1+r⁴). Their squared
matrix element of the rare sign is r⁴/((1+r²)(1+r⁴)). The squared
element from the constant even vector is smaller by r². The fourth
mode has eigenvalue zero. Only the first element in the direction
with u on the short arc survives. The remaining denominator is
asymptotically two. This eigenvector check uses the same example,
independently of multiplying the marked diagonal entries.

So bounded unscaled thermal traces, strict positivity and
reversibility cannot by themselves eliminate the loss even on a
nonzero scaled exponential signal. This does not disprove the
Wilson estimate, and the example itself has decaying limiting
correlations. A successful relative argument must use more input.
Next look for a bound that uses the spatial distribution of the
Wilson mark or suppresses rare events in the scaled prediction.

## 08:53 UTC · Use spatial translations before spending information

A way to beat the bounded-mark estimate in the Wilson law. Sum the
squared losses for all spatial translates and for L consecutive times
in the past. They can share one conditional information estimate.
For the two conditional laws P,Q, Hellinger and Cauchy give

    ∑ (P f_j−Q f_j)² ≤ 2 (P∑ f_j² + Q∑ f_j²) KL(P|Q).

For a whole slab of marks, control the conditional mean sum of squares
uniformly by filling just that slab with links in a small Haar patch.
The plaquettes at the two seams cost area. No estimate of the global
partition function should enter the conditional energy bound. The
cost per mark should tend to zero when β and L both diverge. Use
translation invariance and time regularity from reflection to transfer
this gain back to a fixed point. If successful it would allow bounded
w² T / length in the previous sufficient condition. It would still
leave the thermal estimate and the long-distance decay open.

## 08:55 UTC · Conditional second moments

[Variance](../lean/oblique/WilsonPlaneVariance.lean) and
[Array](../lean/oblique/WilsonPlaneArray.lean) passed with five reports.
Used a free scalar t in the Hellinger inequality, integrated first
and took the discriminant afterwards. Corrected the pointwise form
of the sums and differences inside the integrals. For the Wilson
diagram it suffices to bound the sum of conditional second moments
by C under either conditioning. Then the sum of all losses is at
most 4 C times the information. No independence between marks.
Next establish a bound that is uniform in the exterior field.

## 08:58 UTC · Filling a region at fixed exterior

[Fill](../lean/oblique/WilsonPlaneFill.lean),
[Exterior](../lean/oblique/WilsonPlaneExterior.lean),
[Frame](../lean/oblique/WilsonPlaneFrame.lean) and
[Condition](../lean/oblique/WilsonPlaneCondition.lean) passed with
eleven reports. Fixed integral types, evaluation of the patch set,
period instances, projection through a subtype and the energy namespace.
For positive β let S be the sites whose four outgoing links are
resampled, I the set of bases including all affected plaquettes,
E a set of bases covering the seams. Choose an open neighborhood O
of the identity of Haar measure v, such that four links in O cost
at most δ in plaquette energy. For any fixed exterior field, the
expected sum of energies on I is at most

    16 |I| δ + 32 |E| − 4 |S| log(v) / β.

The proof compares every filling with all fillings in the patch of
Haar probability v^(4|S|). The inequality log z ≤ z−1 with z the
conditional partition function divided by the weight gives the bound
after integration. It persists if only a subset of the exterior is
fixed. Thus any array whose sum of squares is bounded by L times
the energy on I costs at most four times this display times L times
the information. Next supply the geometry and count the mark terms.

## 09:03 UTC · Moving the estimate back to one mark

[Slab](../lean/oblique/WilsonPlaneSlab.lean),
[Contrast](../lean/oblique/WilsonPlaneContrast.lean),
[Cheap](../lean/oblique/WilsonPlaneCheap.lean),
[Spatial](../lean/oblique/WilsonPlaneSpatial.lean),
[Parity](../lean/oblique/WilsonPlaneParity.lean),
[Select](../lean/oblique/WilsonPlaneSelect.lean) and
[Move](../lean/oblique/WilsonPlaneMove.lean) passed with 18 reports.
Resolved the translation of membership, cast order, a weight name,
instance scope, an import and the explicit trace hypothesis.

Resample L layers with lags a through a+L−1. Charge plaquette bases
on L+1 layers with two seams. The sum of squared marks on the slab
is at most 16 times this energy by separate injections at each
orientation and corner. For any ε>0 one can fix the patch, L and
a threshold on β to make the conditional energy at most ε per
resampled site independently of the volume and the exterior.
The time sets are invariant under spatial translations, so all losses
at the same lag agree.

A parity issue matters. The available monotonicity is for correlations
at even separations. The first selection over the full slab would not
suffice. Use every other layer starting at a. This preserves at least
half the count. Let ℓ(a) denote the loss for just one mark, T the
unmarked cost. For a fitting interval the selection gives

    a ≤ j < a+L, j−a even, q ℓ(j) ≤ 128 ε T.

For 3≤u, 2u≤a, 2j+3≤H, reflection and a secant estimate give

    u ℓ(a) ≤ 2 u ℓ(j) + 2 L C(2u).

Indeed the difference of predictions costs at most
C(2a)−2C(a+j)+C(2j) ≤ C(2a)−C(2j), since a+j is even.
Next take u equal to the first grid spacing and compare with the
earlier bound on the whole grid.

## 09:06 UTC · Bounded rescaled cost now suffices

[Fine](../lean/oblique/WilsonPlaneFine.lean),
[Refine](../lean/oblique/WilsonPlaneRefine.lean) and
[Bounded](../lean/oblique/WilsonPlaneBounded.lean) passed with six
reports. Targeted the rewrite at grid index one, renamed a theorem
that would collide with the affine file and qualified the diagonal.

The unconditional finite statement refine_grid is as follows. Use
a continuous normalized trace equal to one at the identity, bounded
by one in absolute value, cyclic and invariant under inversion.
For every ε>0 there are B and J depending only on this gauge model
and ε. Whenever β≥B and the first spacing u≥J in lattice steps,
for **every** fitting m,

    0 ≤ D−P ≤ ε (∑ U_i) (T/q + C(2u)).

Indeed take the slab price per site at most ε/1024 and u large
enough compared to its width divided by ε. Combining the two
insertion losses costs another factor four. The sum of weights
grows with m. This is a result about the finite Wilson integrals.

In recovery take each m fixed, β and u tending to infinity with
room, and w² C(2u) bounded. **Bounded** w² T / length suffices
to get w² (D−P) → 0, since length ≤ 16 index(m) q. The SU(2)
specialization recover_matched takes the first correlation bound
from dyadic matching. This strengthens the thermal rate from 08:42
in the regime of large β and fine spacing. It does not prove that
rate. A surviving loss with bounded first signal now requires
unbounded rescaled cost per length. Next check consistency across
all Lean modules and examine the separate long-distance condition.

## 09:10 UTC · Combined imports

At 949e20afe, individual checks passed. Grouping the new modules
above the existing 491 exposed a name collision with the spatial test
and two ambiguous references. Renamed the projection to planeMean and
qualified Information.linear and Information.shifted. The combined
35 passed with 107 axiom reports. The 21 affected individual objects
also rebuilt cleanly. Prior groups regenerated in manifest order.
Kernel replay and comparison of grouped and individual results pending.

## 09:14 UTC · Local perturbation of the shared plane

At 94336a8f1 all 35 groups replayed. The 107 new signatures imported
together and all 1696 axiom reports were confined to the three
standard axioms. See log/suite-final.log and log/replay-base.log.

Next test a different approach to removing the far wall. The sum of
the conditional variances of many marks can scale with the spatial
volume. A local change of variables has an extra identity. If a
spatial link at the shared plane is moved by a Haar symmetry, the
ratio of Wilson weights has mean one. Write it as a product of two
mirrored half ratios. Under the trial with independent halves given
the near plane, the mean drops by exactly the loss of the single
ratio's prediction. For many disjoint moves, average over random
subsets of changes of variables. The true integral is unchanged.
Apply the variational inequality along the trial path to test all
moves together. Each loss enters at first order and the penalty
should be quadratic in the activation probability. The needed
entropy direction is trial relative to true. Ordinary conditional
mutual information has the opposite direction. This would be a
bound for local weight changes. Transfer to separated marks would
still require a separate proof.

## 09:18 UTC · Paying once per plane

[Trial](../lean/oblique/WilsonPlaneTrial.lean),
[Reverse](../lean/oblique/WilsonPlaneReverse.lean),
[Join](../lean/oblique/WilsonPlaneJoin.lean),
[Repeat](../lean/oblique/WilsonPlaneRepeat.lean) and
[Area](../lean/oblique/WilsonPlaneArea.lean) passed with 12 reports.
Fixed the law instance, projection simplifications, the implicit
period of earns and a successor cast. Write the trial expectation
with density m_D m_A/(Z m_E) for two consecutive strips D,A of width
t, with common plane E. Let v be a positive multiplier preserving
the integral of the strip weight times any positive terminal test
at every initial plane field. Suppose the trial mean of log v is
at least z at each such junction. The multiplier may vary by position.
For N=4qt, t≥2, q≥1, Lean proves

    q z ≤ 2 q G(t) ≤ G(H) ≤ 2 (W−log Z)/N ≤ 64 β N³

for positive β and the trace hypotheses. The proof uses the density
of the normalized perturbed strip against the trial, integrated
before taking logs. The two marginals are preserved. Iterate along
a half-period, then use convexity up to N−2 and compare the last
entropy with W. This needs no thermal convergence. Next implement
the actual moves. Since their trial mean ratios should be below one,
the multiplier must be 1+δ(1−ratio), with the sign opposite to an
ordinary mixture of changes of variables.

## 09:26 UTC · The local Wilson estimate

[Rotate](../lean/oblique/WilsonPlaneRotate.lean),
[Insert](../lean/oblique/WilsonPlaneInsert.lean),
[Uniform](../lean/oblique/WilsonPlaneUniform.lean),
[Stake](../lean/oblique/WilsonPlaneStake.lean) and
[Local](../lean/oblique/WilsonPlaneLocal.lean) passed with 14 reports.
Qualified gauge and send, fixed extensionality, instance scope,
a tokenization of absolute value, a cast and a cancellation.

At each site x of the seam, multiply its four outgoing links on
the left by an arbitrary fixed tuple r. Write R_x for the ratio of
new to old Wilson weights. For the trial on strips of width t let

    d = 1 − trial(R_x),     C = exp(160 |β|).

By translation d is independent of the site and seam. Each R_x has
true mean one and |1−R_x|≤C by the 80-face bound. On a set of at
least N³/25 origins, no plaquette meets two changed origins.
The multiplier ∏(1+δ(1−R_x)) is admissible by integration at one
origin at a time. Take δ=d/(4 C²), so every factor is positive.
The log estimate log(1+u) ≥ u−2u² for |u|≤1/2 gives expected log
gain at least d²/(8C²) per site. For N=4qt≥12 and β>0 this proves
local_bound

    q d² ≤ 12800 β C².

No bounded partition ratio, gap, continuum input or small β is
assumed. The bound is poor for simultaneous growth of β and q.
Next identify what this controls under the true law.

## 09:28 UTC · Exact loss for a moved endpoint

[HalfRatio](../lean/oblique/WilsonPlaneHalfRatio.lean),
[PathRatio](../lean/oblique/WilsonPlanePathRatio.lean),
[Deficit](../lean/oblique/WilsonPlaneDeficit.lean) and
[Short](../lean/oblique/WilsonPlaneShort.lean) passed with eleven
reports. Cleaned up the retained-field arguments and the explicit
positive factors in cancellation. All 49 modules up through Short
built together with 144 reports.

Take the near plane at 5 and the far plane at 5+H, N=8q, q≥2.
Write S(X,Y) for the integrated path between them. If T changes
the outgoing links at one near site and R± are the half weight
ratios, predict_half and wall_unit prove

    E[R± | X,Y] = g(X,Y) = S(TX,Y)/S(X,Y),   E[g²] = 1.

Indeed, at fixed boundaries each side integrates to the same
positive path under reflection. The two boundary densities are
related by g². The ratio of weights for the entire torus is R−R+.
By splitting the long path at time 7, R+ only needs [5,7].
The product ratio uses [3,7] and splitting there shows R− only
needs [3,5]. The independent trial gives their product expectation
as E[E[g|X]²]. Hence identify proves

    d = E[(g−E[g|X])²]  for t=2.

Second calculation of the normalization. Write S(X,Y)=a(X)u_X(Y)
with u_X of unit Haar norm in Y. Integration over Y leaves
a(TX)² for the true squared ratio and a(TX)² times the squared
inner product of u_X and u_TX for the predicted square. Haar
invariance in X gives the unit normalization. Thus d prices the
change of the conditional law of the far wall when one near site
is rotated. This statement concerns normalized positive paths.

Next extend to products of moves without a separation condition
or a new packing argument. The compensated action on wall functions
f is g times f after the change. It preserves the norm. Approximate
each g by its conditional mean. Check growth in the number of moves.

## 09:33 UTC · Words on the near plane

[Isometry](../lean/oblique/WilsonPlaneIsometry.lean),
[Clamp](../lean/oblique/WilsonPlaneClamp.lean),
[Compose](../lean/oblique/WilsonPlaneCompose.lean),
[Word](../lean/oblique/WilsonPlaneWord.lean) and
[Volume](../lean/oblique/WilsonPlaneVolume.lean) passed with 13
reports. Removed unused conditions on the site for preservation
of support, corrected a division lemma and targeted a power rewrite.

Consider a sequence of n changes at arbitrary sites of X. Let T be
their composition. Each step maps f to g(f∘T_step) on the two walls.
Its isometry follows from E[R|X,Y]=g² and the change of variables
formula for true R. The near-plane approximation replaces g by
E[g|X] at each step. Its supremum after n steps is at most (1+C)^n.
Under the same conditions as above fixed_volume gives the following
comparison for the resulting estimate f_n, even for overlapping sites

    q ( E[(S(TX,Y)/S(X,Y) − f_n(X))²] )²
        ≤ (4(1+C)²)^(2n) 12800 β C².

uniform_limit proves convergence to zero for fixed n and β. No
uniformity as n and β grow is asserted. Next try to remove the
artificial source. For a temporal SU(2) plaquette in the first
layer, rotating the spatial link multiplies the half weight by a
factor on X times a ratio of exponentials of the trace. Seek
uniform approximation of the trace by those ratios, with coefficients
independent of N. This would directly cover a physical insertion,
still at one lattice step.

## 09:41 UTC · Approximating the trace

[Taylor](../lean/oblique/WilsonPlaneTaylor.lean),
[Gram](../lean/oblique/WilsonPlaneGram.lean),
[Exponential](../lean/oblique/WilsonPlaneExponential.lean) and
[Approximation](../lean/oblique/WilsonPlaneApproximation.lean) passed
with eleven reports. Used the normed space series for exp, made
reduction under sums explicit and targeted the denominator rewrite.

Write τ for the real part of the upper left entry in SU(2), and use
the four real coordinates of the first column. At positive β,

    K(x,y) = exp(β τ(x⁻¹y)) = exp(β ⟨x,y⟩).

For every finite family of points xᵢ and real coefficients cᵢ,
nonnegative shows that the following expression D is nonnegative

    exp(β)(1+1/β) − 2 ∑ cᵢ τ(xᵢ) exp(β τ(xᵢ)) + ∑ cᵢ cⱼ K(xᵢ,xⱼ).

Indeed the degree n Gram matrix dominates the rank-one contribution
of the first coordinate raised to n. This leaves a square with
center n/β in the exponential series. Its first and second moments
are given by shifting that series. Near the infimum of D we can
append an arbitrary y with coefficient equal to the residual there
divided by exp(β). D falls by the squared residual divided by exp(β),
hence this residual is uniformly small. Divide by exp(β τ(y)) and
put rᵢ=xᵢ⁻¹. For every a>0 approximate_trace gives

    |τ(y) − ∑ cᵢ exp(β (τ(rᵢ y) − τ(y)))| ≤ a    for all y.

The family is independent of the volume. This argument leaves
its coefficient cost unspecified.

## 09:42 UTC · A temporal plaquette

[Edge](../lean/oblique/WilsonPlaneEdge.lean),
[SpatialCost](../lean/oblique/WilsonPlaneSpatialCost.lean),
[Multiplier](../lean/oblique/WilsonPlaneMultiplier.lean),
[Projection](../lean/oblique/WilsonPlaneProjection.lean),
[Combination](../lean/oblique/WilsonPlaneCombination.lean),
[Face](../lean/oblique/WilsonPlaneFace.lean) and
[FaceLimit](../lean/oblique/WilsonPlaneFaceLimit.lean) passed with
nineteen reports. Made the group and matrix types explicit after
a reduction timeout, fixed lattice arithmetic, real coercions and
the qualified bill. All 65 modules together passed with 187 reports.

Use SU(2), N=8q, β>0. Take a face at any x on the near plane X
at 5, oriented (i,2) with i=0 or 1 and 2 the time direction. The
walls specify all outgoing links at their origins. Rotating the
spatial link by r multiplies the loop y by r on the left. The
other affected terms of the forward half are spatial faces on
X. Thus exp(β(τ(ry)−τ(y))) is the forward half ratio times a
correction measurable on X bounded by C. Projection commutes
with this correction. For f the plaquette energy, face_le gives

    ℓ = E[(E[f|X,Y]−E[f|X])²]
      ≤ 8 a² + 2 (number of terms) (∑ cᵢ²) C² D′

when D′ bounds the corresponding d for all the rotations.
vanishing and scaled show that for every fixed β>0, w real
and tolerance ε>0, eventually in q we have w² ℓ < ε uniformly
in those sites and orientations. This controls one layer. It
does not estimate correlations at long physical distances.

Next bound the coefficient cost. If a uniform approximation
fails at a point, try a fixed step in the direction of the
residual. The decrease of D should pay for the step count.

## 09:44 UTC · Rate uniform over the first layer

[Greedy](../lean/oblique/WilsonPlaneGreedy.lean),
[Charge](../lean/oblique/WilsonPlaneCharge.lean),
[Trade](../lean/oblique/WilsonPlaneTrade.lean) and
[Rate](../lean/oblique/WilsonPlaneRate.lean) passed. Factored
divide out of the first approximation proof. Fixed reduction of
the loss inside the arithmetic step. All 69 modules compiled
together, 195 axiom reports.

Let u=a exp(−β). If the weighted trace still has uniform error
greater than u, insert a point with coefficient ±u/exp(β) in
the direction of its residual. D drops by at least u²/exp(β).
Even with repeated points the n terms accumulated satisfy
n u²/exp(β) ≤ exp(β)(1+1/β). Thus the process must reach uniform
accuracy u in finitely many steps. Put B=exp(2β)(1+1/β). Then

    a² n ∑ cᵢ² ≤ B².

Use this in face_le with a²=ℓ/16 when ℓ is positive. It gives
ℓ² ≤ 64 B² C² D′. Take D′²=12800 β C²/q by local_bound. For all
q≥2, N=8q, the theorem rate gives

    q ℓ⁴ ≤ 64² · 12800 β B⁴ C⁶.

In particular sufficient allows w, β and q to vary simultaneously
if q ε⁴ exceeds w⁸ times this right side. The large exponential
price is a sufficient condition. It gives no lower bound on the
necessary volume. The separation from X is still microscopic.

## 09:48 UTC · Removing an interior link

Plan for fixed finite separation at fixed β. Let Y be the opposite
plane as above. Read an observable using a fixed finite number of
links at bounded lags, allowing arbitrary spatial locations. Eliminate
the latest links first. At the latest time a rotation at the next
vertex can average an outgoing time link by gauge invariance. For
a spatial link use the loop on the temporal face just behind it as
the variable y. It determines the link given three earlier ones.
Every other plaquette of the preceding spatial link is earlier.
Approximate continuous functions of y and auxiliary parameters
by sums of exp(β(τ(ry)−τ(y))) times continuous coefficients of the
parameters. A change of variables at the preceding spatial link
should then remove the latest one in each summand. When the
preceding link is on X, use the isometric action on (X,Y) and
the one-site estimate instead. The issue is to keep all auxiliary
functions and support sizes independent of the period at each
fixed elimination. First test the required density assertion.

## 09:50 UTC · Density with continuous coefficients

[Monomial](../lean/oblique/WilsonPlaneMonomial.lean),
[WordDensity](../lean/oblique/WilsonPlaneWordDensity.lean),
[Coordinates](../lean/oblique/WilsonPlaneCoordinates.lean),
[Stone](../lean/oblique/WilsonPlaneStone.lean),
[Coefficients](../lean/oblique/WilsonPlaneCoefficients.lean)
and [Universal](../lean/oblique/WilsonPlaneUniversal.lean) passed
with eleven reports. Corrected the side of multiplication, the
determinant coercion, induction hypotheses and a compactness instance.

A coordinate word of length n contributes its own square in the
Gram sum at n, with weight β^n/n!. Replacing the initial cost by
n!/β^n gives uniform approximation of the word by kernel translates.
The four coordinates separate SU(2) points by the adjugate formula.
Use Stone–Weierstrass on P × SU(2) for any compact Hausdorff P,
with coefficients in C(P,ℝ). Divide the approximation of the
weighted observable by the Wilson factor. For any continuous F,
positive β and a>0, universal proves

    |F(p,y) − ∑ cᵢ(p) exp(β (τ(rᵢ y)−τ(y)))| ≤ a

simultaneously for all p,y. The cᵢ are continuous and the finitely
many rotations rᵢ are independent of p. No size estimate here.

## 09:56 UTC · Eliminating the latest time link

[Reader](../lean/oblique/WilsonPlaneReader.lean),
[Bundle](../lean/oblique/WilsonPlaneBundle.lean),
[Replace](../lean/oblique/WilsonPlaneReplace.lean),
[Expose](../lean/oblique/WilsonPlaneExpose.lean),
[Gauge](../lean/oblique/WilsonPlaneGauge.lean),
[Integrate](../lean/oblique/WilsonPlaneIntegrate.lean),
[Average](../lean/oblique/WilsonPlaneAverage.lean) and
[Predict](../lean/oblique/WilsonPlanePredict.lean) passed with
nineteen reports. Fixed a local instance collision, type aliases
in the slot and integral proofs, the continuity of a Boolean
choice and pointwise identification inside Fubini.

A Reader is one continuous expression on a compact Hausdorff
parameter space and a fixed finite collection of SU(2) slots.
The parameters, the link supplied to each slot and any constant
slots may vary with the box. The support can always be reduced to
at most the number of slots. Exposing a link as a free argument
removes all occurrences from that support.

Suppose all observed origins are at times ≤t, t>5, t+1 before Y.
A gauge change at the tip of a time link at t fixes all other
observed links and both walls. Average this transformation over
the group. Invariance of the Wilson weight and of Haar, followed
by Fubini, replaces that argument by a fresh Haar variable inside
the observable without changing the two-wall prediction. The
one-wall prediction factors through this projection. Thus last_time
eliminates the link with exact equality of the two losses, including
for observations without gauge invariance.

## 10:06 UTC · Carrying an observation through a link move

[Carry](../lean/oblique/WilsonPlaneCarry.lean),
[Act](../lean/oblique/WilsonPlaneAct.lean),
[Propagation](../lean/oblique/WilsonPlanePropagation.lean),
[Oriented](../lean/oblique/WilsonPlaneOriented.lean) and
[Debit](../lean/oblique/WilsonPlaneDebit.lean) passed. Resolved the
two meanings of both, the direction of identify, the third spatial
orientation and the use of a prior link inside the slab. Replaced
matrix reduction by multiplication in the gauge group.

Let T act at a single site between X inclusive and Y exclusive,
and R+ be its forward half ratio. Write A for prediction given
(X,Y), and P for prediction given X. For forward f the projected
observable A(R+ (f∘T)) is g (Af)∘T. Indeed the opposite half factors
out of the numerator, leaving one path with the insertion divided
by the path alone. Changing variables in both the retained and the
averaged arguments proves the formula. In the interior this equals
Af. On X use the isometric action and its one-plane estimate.
Writing ℓ(f)=E[(Af−Pf)²], D′ an upper bound on d and |f|≤M,

    ℓ(R+ (f∘T)) ≤ 2 ℓ(f) + 2 M² D′.

For any spatial direction i, orient the temporal loop y with the
spatial link first. This includes direction 3 by trace inversion.
When that link is rotated by r, the effect on its temporal face
is τ(ry)−τ(y) in the exponent before multiplying by β. All other
forward contributions of the move depend only on links whose
origins occur no later than the moved link. corrected gives the
exact factor that cancels these other contributions.

## 10:07 UTC · Eliminating the latest spatial link

[FaceRead](../lean/oblique/WilsonPlaneFaceRead.lean),
[Pad](../lean/oblique/WilsonPlanePad.lean),
[Solve](../lean/oblique/WilsonPlaneSolve.lean),
[Expand](../lean/oblique/WilsonPlaneExpand.lean) and
[Eliminate](../lean/oblique/WilsonPlaneEliminate.lean) passed.
After timeouts, separated evaluation from slot assembly. Supplied
the topology for inversion from the selected gauge model, avoided
mixing carrier aliases in group expressions and fixed an index scope.

Let the latest spatial link be c, with y=a b c⁻¹ d⁻¹ the temporal
loop. Then c=d⁻¹ y⁻¹ a b. Substitute into the free link argument and
apply universal. Each term has a continuous coefficient depending
on earlier links and the remaining observations. Multiply by the
correction and precompose with T⁻¹. This gives an observable w
without c, and R+ (w∘T) is the desired term exactly. The correction
uses at most 80 weighted differences padded with zeros. Thus the
readers for w are fixed before the period, even with arbitrary
coincidences of the slots. The support can increase at earlier
times but it strictly decreases at the latest one.

## 10:07 UTC · Every fixed lattice depth

[Level](../lean/oblique/WilsonPlaneLevel.lean),
[Control](../lean/oblique/WilsonPlaneControl.lean),
[Sum](../lean/oblique/WilsonPlaneSum.lean),
[Induction](../lean/oblique/WilsonPlaneInduction.lean) and
[Cylinder](../lean/oblique/WilsonPlaneCylinder.lean) passed.
Fixed the nonzero period instance, a plane index and a definitional
equality at the base case. The joint check of all 98 modules passed
with 263 reports.

At a fixed latest time t, induct on the number of available links
there, allowing all earlier links from 5 onward. The time case uses
last_time. For a spatial link choose a uniform approximation of
accuracy √ε/4, making the cost of its projected residual at most
ε/2 after the triangle inequality. Each of the finitely many new
observables uses fewer latest links. The induction and propagation
make their combined cost arbitrarily small using a single volume
threshold. At zero latest links lower t. Thin the actual support
to at most the number of slots before starting the next induction.
At 5 both predictions agree.

Consequently for every fixed β>0, t≥5, reader R and real w, on
periods N=8q tending to infinity, recover proves

    w² E[(E[f | X,Y]−E[f | X])²] → 0

uniformly over all placements of the finitely many slots of R at
times in [5,t] and its compact parameter set. The sites can even
diverge from one another spatially. This requires no estimate on
unmarked thermal partition functions. It has no rate uniform as
t or β diverge. Next connect to the actual mark at negative lags
and the curvature sum, paying attention to time reversal of the
outgoing links on the wall.

## 10:13 UTC · The actual transverse mark

At fixed depth the abstract cylinder proof now applies to the Wilson
observable in the curvature test. A gauge change supported at the tips
of the outgoing time links erases the dependence of the projected mark
on those links (Invariant). Reflection therefore fixes the projection
(Reflect). Same and Offset compare the two prediction norms under
reflection and translation. In Match, the squared norm read on the two
opposite planes is exactly C(2a) − 2C(a+b) + C(2b). The difference
between this and the best single-plane evidence equals the extra
prediction variance of the positive-lag difference based at 5+a and
5+b. Corners implements the four orientations and their corner averages
as a fixed continuous reader with all slots in [5,t+6] for 3 ≤ a,b ≤ t.

Cylinder.lags (Transverse) bounds that difference times any fixed w²
by any positive tolerance for all sufficiently large q with N = 8q,
uniformly over these lags at fixed positive β and fixed t. Individual
Lean checks passed on the seven modules (17 axiom reports). During
development I fixed implicit casts in the modular arithmetic and
removed an unused instance, an extra rewrite and a redundant abel.

The divisibility condition misses the contract boxes, whose half-period
is odd. Next handle the remainder in the entropy comparison, then take
the volume limit on a fixed physical grid. No estimate uniform as the
grid or β grows has been inferred here.

## 10:16 UTC · Remainders and the cutoff periods

[Remainder](../lean/oblique/WilsonPlaneRemainder.lean) applies a
different comparison at the last cut. For H ≥ 4q+2 concatenate q
double strips of width four and a last strip of width j=H−4q.
The fee for the last strip is at most J(j+1)−J(1). The other 2q
width-two increments, each priced by J(3)−J(1), fit into
J(H+1)−J(j+1) by block convexity. As a result qz ≤ G(H) for the
same trial gain z per junction. [Even](../lean/oblique/WilsonPlaneEven.lean)
recovers the identical one-site constant 12800 for every such H.
A first attempt at cancellation needed explicit positivity of N³.
The dependent observations through Transverse passed again for the
new theorem statements. This covers all sufficiently large even N.

[Boxes](../lean/oblique/WilsonPlaneBoxes.lean) passed. For each cutoff
c with base L>1, β>0, any fixed scale w and any m,

    lim_{j→∞} w² missed({c with volume exponent j},ct,m) = 0.

The sum ranges from 5 through 2^m. Use uniform lags to 4 shell(c,m)
and tolerance ε/(1+Σ U_i). This removes the thermal assumption in
the order where volume goes first. No convergence of the individual
pairings or estimate of the surplus has been used.

## 10:17 UTC · Can one finite list suffice?

At n=2^m let D_m = 9! C_4 + 72 S_m − P_m, with P the best
one-plane sum. By telescoping D_m is the edge term plus missed.
Seek D_m ≥ n^8 C_n / 128 on every fitting box. For the upper bound
try D_m ≤ (2n)^9 C_n + missed. Test n=4 first. Here S=P=0,
U_4=0, U_5=9!, so the signs agree. The bounds are homogeneous and
both hold at this first index even at C_4=0. If edge cannot be
controlled on both sides, keep the fixed-volume result and locate
the missing endpoint term before applying any continuum argument.

For Rotation P with exponent at least 6, use the actual previous
dyadic data to control W(8+m) in units of floorW. Aim for a waiting
time r with W(8+m) ≤ 4^r floorW. If 1024^r times the current reading
is ≤ floorW, monotonicity of Q should bound all r subsequent inputs
to the envelope. This gives a threshold at 8+m+r. The reverse test
is whether gapped support already implies passage at r=0 for every
large m on the volume-first family. No assumption of positive Z_2.
Neither the continuum identification nor a passing list is known.

## 10:20 UTC · A quantitative test with a fixed list length

[Envelope](../lean/oblique/WilsonPlaneEnvelope.lean),
[EdgeBounds](../lean/oblique/WilsonPlaneEdgeBounds.lean),
[Shortfall](../lean/oblique/WilsonPlaneShortfall.lean),
[Earlier](../lean/oblique/WilsonPlaneEarlier.lean) and
[Threshold](../lean/oblique/WilsonPlaneThreshold.lean) passed
individually. Fixed multiplication grouping in two comparisons and
qualified the diagonal and reading. At n=2^m, m≥3, with room,

    n^8 C_n ≤ 128 D_m,
    D_m ≤ (2n)^9 C_n + missed.

For A, P, d≥6, p and curl as in Dyadic.growth, write F=floorW(P),
K=factor(8), z_k=w² C_{2^k}. The following test on fixed integers
m≥3 and r≥0 is sufficient if it holds frequently along the cutoff
with room, and only the first m+1 dyadic pairs converge as specified.

    W(P,8) ≤ 4^(m+r) F,
    K 1024^k z_k ≤ 4^(m+r) F for k<m,
    K 1024^r w² D_m ≤ F.

Then every positive energy of A is ≥ 1/(4 R(8+m+r)). This is
conditional, with no instance of a passing list or construction of
the physical energy set. The proof uses scale_hit before and after
8+m. After that scale the reading can grow by at most 1024 per
step, by decay of Q. The geometric factor pays even for a last hit
at r−1. The lower bound on D_m transfers the current reading without
dividing by a possibly vanishing pairing. At r=0 the earlier readings
alone suffice, so the stronger converse should give any fixed r.

## 10:23 UTC · Converse on the actual SU(2) boxes

[Secants](../lean/oblique/WilsonPlaneSecants.lean) and
[LastPair](../lean/oblique/WilsonPlaneLastPair.lean) improve the upper
bound. On a fitting grid put n=2a, a=2^k≥4. From nonnegativity
of evidence and detected, the discrete second differences are
nonnegative from a+1 through n. Thus
a(C_n−C_{n+1}) ≤ C_a−C_n. Also
(n+5)(U_{n+1}−U_n)=9 U_{n+1} and U_{n+1}≤(4a)^9.
Consequently

    edge ≤ 9 · 4^9 a^8 C_a,
    D_{k+1} ≤ 2359296 · 256^k C_{2^k} + missed.

This eliminates the extra power of n without assuming any rate
of decay. Added an explicit inclusion of trace continuity in the
midpoint proof after the first Lean check.

[History](../lean/oblique/WilsonPlaneHistory.lean),
[Converse](../lean/oblique/WilsonPlaneConverse.lean),
[Iterated](../lean/oblique/WilsonPlaneIterated.lean) and
[Criterion](../lean/oblique/WilsonPlaneCriterion.lean) passed.
With positive-energy spectral support and a gap, the previous
Regular.weighted gives 256^k Z_k → 0. Separate the finitely many
early points from the tail discounted by 4^(k−m). The first two
conditions at 10:20 hold eventually even without delay. The last
one follows for any fixed delay from the improved upper bound
and volume_loss. Therefore under the stated matching, Rotation,
curl and support assumptions, for each fixed r, Gap A iff there
exists a single m≥3 passing the test frequently in the outer
cutoff and frequently in the inner volume. In the forward direction
every sufficiently large m passes eventually in both parameters.
The inner volume uses the odd half-period family when L is odd.
This is an exact conditional result. All conditions on the continuum
data and the required finite-list estimate are open.

## 10:24 UTC · Verify and test the fixture's centered moments

At db99592d4 the scoped check regenerated the 491 prior sources in
their groups and verified the 119 new modules with 311 matching axiom
reports individually and grouped, 1900 reports overall. Kernel replay
and combined imports passed. Log /tmp/ym4d-plane/log/suite-even.log.
The conditional equivalence by itself earns no closure. The proved
input is one-plane recovery. Try it directly on the periodic smears
and centered products of the fixture, for compactly supported tests
on opposite sides of coordinate 2. Target a vanishing absolute error
at fixed spacing for replacing the joint expectation by the product
of the two conditional expectations integrated over a single slice.
The two independent limits of scalar moments in ContinuumLimitFor do
not assert stress matching. Never identify the two.

Test wrapping first. At a temporal barycenter one half-step before
zero the base is −1 and the latest possible link origin is 0. At
a spatial barycenter exactly at zero the whole plaquette lies on
the wall. Use the integer lifts of all face bases and a compact
support bound to include periodic images exactly once. Stop this
argument if the count or any coefficient bound depends on volume.

## 10:28 UTC · Integer cover of the periodic smear

[Lifts](../lean/oblique/WilsonPlaneLifts.lean),
[Bary](../lean/oblique/WilsonPlaneBary.lean) and
[Periodize](../lean/oblique/WilsonPlanePeriodize.lean) passed.
The inverse of the lift uses Euclidean division, also at negative
coordinates. A compact support bound on each barycenter gives a
finite box of integer bases at fixed K. Reindexing the periodic
sum exactly gives the finite sum of plaquette energies times test
values, with all face directions kept. Fixed product extensionality,
real casts and an implicit summation filter. Removed an unused simp.

[Signed](../lean/oblique/WilsonPlaneSigned.lean),
[Windows](../lean/oblique/WilsonPlaneWindows.lean) and
[LiftRead](../lean/oblique/WilsonPlaneLiftRead.lean) passed. With
all bases in [−n,n], tests on x₂≥0 use only link origins at times
0 through n+1, tests on x₂<0 use −n through 0 modulo the period.
Translate the layout by 5 to use the existing slab convention.
Each energy in the lift is read by the same four slots even when
some sites coincide. Added the nonzero period and decidability
instances and qualified the energy and field move.

## 10:31 UTC · One-plane recovery of centered scalar moments

[SliceSum](../lean/oblique/WilsonPlaneSliceSum.lean),
[Centered](../lean/oblique/WilsonPlaneCentered.lean),
[Products](../lean/oblique/WilsonPlaneProducts.lean),
[Past](../lean/oblique/WilsonPlanePast.lean),
[ConditionPair](../lean/oblique/WilsonPlaneConditionPair.lean),
[Proximity](../lean/oblique/WilsonPlaneProximity.lean) and
[Moments](../lean/oblique/WilsonPlaneMoments.lean) passed.
Avoided a timeout with explicit congruence, closed a definitional
equality and fixed absolute value and nonzero-base syntax.

For any finite family of compactly supported real tests partitioned
into functions on x₂≥0 and functions on x₂<0, form F and G as the
respective products of centered smears. Translate everything by five
lattice steps. The mean in each factor is a compact parameter of
a fixed continuous reader. Translation invariance identifies E[FG]
with centeredMoment in the fixture. Write P for projection on the
common near plane and A for projection on both opposite walls.
In the finite Wilson law, conditioning F on the whole past gives
AF exactly, by factoring out the past weight. Thus

    |E[FG] − E[(PF)(PG)]|² ≤ E[G²] E[(AF−PF)²].

The first factor is bounded by the squared reader norm. Hence
Smeared.centered_loss gives a vanishing error as the physical side
diverges, with fixed K, L and positive β, along every such volume
sequence. No differentiability, stress matching, spectral gap or
limit of the separate predictions is needed.

Next use the integer cover to attack the scalar volume limits in
the fixture. At fixed cutoff the centered products have countably
many lifted cell coefficients. Extract one subsequence for all of
them. At varying cutoff try controlling all products up to order j
with tests bounded by j and supported in a cube of radius j. This
must pay for the number of lifted terms as K grows. Failure to
control it would preclude the simultaneous diagonal claim.

## 10:34 UTC · Simultaneous inner limits

[CellTable](../lean/oblique/WilsonPlaneCellTable.lean),
[Compact](../lean/oblique/WilsonPlaneCompact.lean),
[Evaluation](../lean/oblique/WilsonPlaneEvaluation.lean),
[Polynomial](../lean/oblique/WilsonPlanePolynomial.lean) and
[Thermodynamic](../lean/oblique/WilsonPlaneThermodynamic.lean)
passed. Fixed a missing namespace, an unused instance and a local
abbreviation blocking substitution in the product.

For every second-countable gauge model with continuous trace, any
β, L>0 and K, and any sequence of volume exponents, there is a
single strictly increasing subsequence of indices on which every
centeredMoment for compactly supported tests converges. Its index
set of tests includes coincident supports. This proves existence
of the inner volume limits along subsequences. It does not give
uniqueness or any outer convergence as K grows.

Use the countable table of expectations of products of centered
plaquette energies at tuples of integer lifts. Each entry at order
k is bounded by (2(1+‖trace‖∞))^k. A compact product of intervals
therefore gives a subsequence for all entries. The finite expansion
on the cover applies also to the means. For each test family all its
volume dependence lies in a finite set of those table entries.

## 10:38 UTC · One volume choice for all cutoffs and tests

[Exhaust](../lean/oblique/WilsonPlaneExhaust.lean),
[Accuracy](../lean/oblique/WilsonPlaneAccuracy.lean),
[UniformMoment](../lean/oblique/WilsonPlaneUniformMoment.lean),
[Rows](../lean/oblique/WilsonPlaneRows.lean) and
[Diagonal](../lean/oblique/WilsonPlaneDiagonal.lean)
passed individually. Smeared.simultaneous takes arbitrary sequences
K(j), β(j), a fixed L>0 and rows of volumes v(j,t) with physical side
tending to infinity in t. There are increasing subsequences in each
row and one choice m(j) on them of physical side ≥ j. For every
continuous compactly supported test family of any finite order there
are inner limits z(j) along those subsequences. The difference of
the moment on m(j) from z(j) tends to zero in j, even if z diverges.

At row j exhaust tests by order k ≤ j, amplitude ≤ j and radius ≤ j.
For each such k sum the absolute errors of the table over all tuples
of integer lifts in the cube of radius j L^K + 1 and multiply by j^k.
This finite sum tends to zero at fixed j. Pick a single volume with
all these bounds below 1/(j+1). A continuous compactly supported
family eventually enters the test class. No estimate uniform in j on
the required volume was used.

Next check that this supplies exactly the simultaneous diagonal
clause of ContinuumLimitFor when the iterated limits are given.

## 10:39 UTC · Check against the unmodified fixture

[Witness](../lean/oblique/WilsonPlaneWitness.lean) and
[Fixture](../lean/oblique/WilsonPlaneFixture.lean) passed.
Uniqueness of complex limits on the selected subsequences
identifies each inner value. Adding the vanishing complexified
error proves agreement of the diagonal with the specified S.
Smeared.of_iterated concludes the original ContinuumLimitFor G
conditional on its remaining requirements, with the same v, K,
couplings, S and test class. This discharges the choice of the
diagonal m once the iterated statement holds.

Checked the idea of deriving the least positive coupling on a fixed
torus from continuity and the cold limit. In the local release,
Formulation/GibbsCalibration.lean and
YangMills/ContinuumLimit/ReferenceRoots.lean already use this
route for SU(2), with the latter also addressing a common window.
Source inspection only here. Repeating that argument would not
supply an infrared estimate.

## 10:42 UTC · Can one use only a finite part of the plane?

The prediction proved above can read N³ sites. Try to prove a
stronger statement uniform in N. On a spatial cube of width s and
a time interval of length s make cuts at separated times. Keep all
links outside the cube fixed in the sampling step. At a cut keep
the past D and redraw the future A inside that cube from its true
conditional law given just its first plane E. Each step preserves the
future marginal. It also preserves adjacent layer marginals strictly
inside the cube. Hence the total change in expected Wilson action
costs at most a boundary of order s³. Test order s⁴ separated local
changes of variables. Their log gains should bound the squared
prediction deficit at a single site using only a patch of radius s.

Test the key entropy step first. P is the true Wilson probability,
W its Haar weight. Q is the current trial. Maintain for every
continuous positive f the inequality

    Q(log f) ≤ P(log W) + (∫ f / Z − 1).

Let k be the conditional density of A given E. The new expectation
Q' acts by Q(D.avg(k f)). Conditional Jensen gives
Q'(log f) ≤ Q(log(D.avg f)) + Q'(log k). Both Q and Q' have the
true marginal on A. Use the old inequality for k (D.avg f),
whose Haar integral equals that of f. This avoids a Markov chain
construction and the need to bound the entropy of a marginal at
the spatial edge. Check the gain first at one cut and ensure that
every later cut preserves the earlier gains. The desired radius
must be independent of the period.

## 10:44 UTC · Repeated sampling without an entropy surcharge

[Refresh](../lean/oblique/WilsonPlaneRefresh.lean),
[Jensen](../lean/oblique/WilsonPlaneJensen.lean),
[Plan](../lean/oblique/WilsonPlanePlan.lean) and
[Resample](../lean/oblique/WilsonPlaneResample.lean) pass.
The invariant above is needed only for ∫ f = Z. Plan stores
a positive normalized linear expectation with this bound.
Patch.original constructs the true expectation. Patch.redraw
proves the bound for one update, preserving correctness on A
and keeping every D-local observation. The kernel is k=m_A/m_E.
For the pointwise log estimate compare f/(k D.avg f) with 1
and integrate conditionally against k. For the entropy step the two
expectations of log k cancel by correctness on A. Fixed rewriting
of a marginal and the exact subtraction in the Jensen estimate.

Next iterate inside one cube. At the jth cut, any term wholly
in the cube on two adjacent layers lies either in D or in A.
Exterior terms stay in D. For a compensated ratio at an interior
site the product joins two local terms from opposite sides of
its cut. Track all such expectations through the iteration.

## 10:49 UTC · An explicit surface bound

[Territory](../lean/oblique/WilsonPlaneTerritory.lean) and
[Sweep](../lean/oblique/WilsonPlaneSweep.lean) pass. Use all four
coordinates from 1 through s, s<N, and cuts at t(j)=2j+2 for
1≤j≤q. D keeps the exterior and all times ≤t(j). A is the cube
from t(j) onward. The intersection E is the cube on that plane.
The previous A includes the new A. The next D includes the previous
D. For a product of a left reader on [t(j)−2,t(j)] and a right
reader on [t(j),t(j)+2] in the cube, the final expectation is
trial at that cut. This holds for all products and cuts at once.

[Shell](../lean/oblique/WilsonPlaneShell.lean),
[Interior](../lean/oblique/WilsonPlaneInterior.lean) and
[Surface](../lean/oblique/WilsonPlaneSurface.lean) pass. Every
plaquette with base in [1,s−1]^4 lies inside two consecutive
layers of the cube. Bases outside [0,s]^4 have one coordinate
which stays above s or wraps to 0. These two classes of plaquettes
keep their true expectations. Counting at most 16 orientations per
remaining site gives at most 256 s³ terms, each of range 2. Thus
P(log W)−Q(log W) ≤ 512 |β| s³ under the normalized trace bound.

[Compensate](../lean/oblique/WilsonPlaneCompensate.lean) and
[DebitBound](../lean/oblique/WilsonPlaneDebitBound.lean) pass.
For a fixed r and D a spaced set of changes anywhere, suppose
0≤d≤1 and 1−Q(R_x)≥d on D. The same change of variables at
each site shows that multiplying W by the product of the factors
1+δ(1−R_x) preserves Z. The entropy estimate at δ=d/(4C²)
then gives |D| d² ≤ 4096 |β| C² s³, C=exp(160|β|).
Fixed an axis involution name, explicit casts at periodic wrap,
namespace clashes and integrability of a composition. Next show
the left and right ratios really are local and compare the varying
patch positions to one common radius.

## 10:54 UTC · A fixed spatial radius independent of the volume

[Vicinity](../lean/oblique/WilsonPlaneVicinity.lean),
[Positions](../lean/oblique/WilsonPlanePositions.lean),
[Placed](../lean/oblique/WilsonPlanePlaced.lean),
[Backdrop](../lean/oblique/WilsonPlaneBackdrop.lean),
[Radius](../lean/oblique/WilsonPlaneRadius.lean),
[Captured](../lean/oblique/WilsonPlaneCaptured.lean),
[EveryOther](../lean/oblique/WilsonPlaneEveryOther.lean) and
[FiniteRadius](../lean/oblique/WilsonPlaneFiniteRadius.lean)
pass. Fixed a shadowed name, explicit types at site sums and
field arguments on a placement proof that hit the default timeout.

For any second-countable model with continuous cyclic inversion
symmetric normalized real trace of absolute value at most one, any
real β and tuple r at the origin of plane 5, let g be the two-wall
ratio S(TX,Y)/S(X,Y) above, with L starting at 5 and opposed.
Let P_s project on the outgoing links based at plane 5 and spatial
coordinates with representatives in [−s,s]. Put d_s=E[(g−P_s g)²].
For every q≥3, s=2q+3<N, Patch.finite_radius proves

    q d_s² ≤ 110592 |β| exp(320 |β|).

Only faces containing a changed link survive the log ratio on
each half. Their origins and the other links in the face are
within one unit per coordinate, with the shared plane charged
according to the split. Translate the two half ratios into the
trial at equally spaced even sites from 4 through 2q+2 on
all four axes. For such a site x pull its cube seam prediction
back to the original coordinates, say h. The trial expectation
of R_x is E[h²]=E[h g] by the two half projection identities.
The translated seam is contained in the patch. Hence
E[h²]≤E[(P_s g)²], so every trial deficit is at least d_s.

There are q⁴ such sites, already separated. The previous estimate
gives q⁴ d_s² ≤ 4096 |β| C² (2q+3)³. Use 2q+3≤3q and cancel q³.
At fixed β the radius now depends just on accuracy, independently
of N subject to fit. At varying β the exponential price remains.
This proves spatial localization of the source prediction. It
does not bound the physical decay of the transverse stress pair.

## 10:56 UTC · Pair opposite small rotations

A finite patch at a price exponential in β might be very large
in physical units. Try to remove that price for the tangent
coordinates of an SU(2) time plaquette at its first layer.
Apply opposite rotations on one spatial leg with sine t and
cosine √(1−t²). Each deficit is nonnegative. The combined test
2−R₊−R₋ should have norm ≤ C β² t² for β≥1 and 160 β t≤1.
The linear terms cancel. Charge the combined test directly using
the entropy argument, then divide by (βt)² after correcting the
two-wall ratio by its purely spatial factor. Seek a bound on
q times the squared mean-square prediction error of coord_j
(j=1,2,3) by a constant times β, keeping the finite patch. This
targets individual frame coordinates. It would give neither the
scalar coordinate nor a bound on correlations at physical depth.

## 11:01 UTC · Quadratic cancellation without a β exponential

[Symmetric](../lean/oblique/WilsonPlaneSymmetric.lean),
[JointCost](../lean/oblique/WilsonPlaneJointCost.lean) and
[TwoMoves](../lean/oblique/WilsonPlaneTwoMoves.lean) pass. The
simultaneous changes now use 1+δ(2−R₊−R₋). Each of the two
differences integrates to zero against the density times the
other factors, by separation. The trial deficits are both
nonnegative. Thus q d_s² ≤ 110592 |β| B² holds for the first
change alone if |2−R₊−R₋| ≤ B everywhere. B must be positive.

[Leg](../lean/oblique/WilsonPlaneLeg.lean),
[Angle](../lean/oblique/WilsonPlaneAngle.lean),
[SignedChange](../lean/oblique/WilsonPlaneSignedChange.lean),
[Quadratic](../lean/oblique/WilsonPlaneQuadratic.lean) and
[Localize](../lean/oblique/WilsonPlaneLocalize.lean) pass. For
a rotation of a single outgoing SU(2) link write t>0 for the
sine, and require a nonnegative cosine. The trace is cyclic and
invariant under inversion. Each affected plaquette can be oriented
starting with that link. Its trace changes by (cos−1) τ ± t v,
v a coordinate. Each change is bounded by 2t. The sum of opposite
changes is bounded by 2t². Summing over at most 80 faces gives
160t and 160t². For β≥1, 160βt≤1, the two exponential remainders
are bounded by (160βt)² each. Hence B=51360(βt)² works.
The spatial correction for a temporal face with first direction
i<2 is bounded by 3. It reads the patch for every radius ≥1.
Fixed cast and subgroup elaboration issues, a partition function
rewrite and a local abbreviation. A process status query was
unavailable during the longer check. The Lean exit was successful.

## 11:07 UTC · Polynomial radius at variable coupling

[Residual](../lean/oblique/WilsonPlaneResidual.lean),
[Secant](../lean/oblique/WilsonPlaneSecant.lean),
[AngleBound](../lean/oblique/WilsonPlaneAngleBound.lean) and
[Component](../lean/oblique/WilsonPlaneComponent.lean) pass individually.
Take the plane at coordinate x₂=5 and the temporal face at its
specified point in directions (i,2), i=0 or 1. Let v be any of
the three nonscalar SU(2) coordinates in the chosen frame. Write

    R = (I − P_s) P_{X,Y},   a = β t.

P_s reads the outgoing links of the spatial patch on X. For
β≥1 and 0<160a≤1, f is the positive half ratio multiplied by
the spatial correction. It equals the exponential of β times
the change of the single normalized temporal face trace. Then

    |a v − (f−1)| ≤ 5 a²,    E[(R f)²] ≤ 9 d_s.

Indeed the correction passes through both projections. Use R1=0,
E[(R u)²]≤4 ‖u‖∞² and the quadratic bound of the preceding entry.
For q≥3 and s=2q+3<N this gives

    E[(R v)²] ≤ 200 a² + 18 · 51360 √(110592 β/q).

For any ε>0 take a=min(1/160,√(ε/200)) and t=a/β with nonnegative
cosine. Remove ε to get Tangent.component_bound. No scaling
hypothesis enters this inequality.

[ScaleChoice](../lean/oblique/WilsonPlaneScaleChoice.lean),
[Schedule](../lean/oblique/WilsonPlaneSchedule.lean) and
[Shrinking](../lean/oblique/WilsonPlaneShrinking.lean) pass individually.
Given integer L>1, K→∞ and g² K log L → A>0, eventually
1≤β=1/g²≤(2 log L/A) K. Fix any natural k. With q=K^(4k+2),

    (2q+3) L^(−K) → 0,    E[(R (K^k v))²] → 0.

The latter bound is O(1/√K). Tangent.shrinking_patch gives
both ε bounds for every outer volume exponent m≥0 at once,
with opposite planes in N=2 L^(m+K). This consequence assumes
the scaling of g. It concerns a gauge-covariant plaquette in a
frame one layer from a plane. The scalar trace, the physical
stress normalization and prediction over a fixed physical time
remain open. Fixed simplification, an extra tactic and a
reciprocal inequality in the small-angle and scaling proofs.

## 11:09 UTC · Combined elaboration

At 5e887e003 the 178-file batch failed to elaborate one simp
argument. The import set also exposes Response.relative. Qualified
Junction.relative at both occurrences in
[Quadratic](../lean/oblique/WilsonPlaneQuadratic.lean). This leaves
the ratio and the estimates unchanged. The corrected individual
module passed with three reports and no warnings. Failure log in
/tmp/ym4d-plane/log/suite-shrinking.log.

## 11:10 UTC · From coordinates to a gauge invariant

Take two forward plaquettes Aᵢ=(i,2) and Bᵢ=(i,3) with the same
origin, i=0 or 1. Try the single mixed observable

    J = Σᵢ [τ(Aᵢ⁻¹ Bᵢ) − τ(Aᵢ) τ(Bᵢ)].

It tests the contraction of the two nonscalar parts with time
index 2 and spatial index 3. The Bᵢ lie wholly in the patch.
First check the trace expression, exact gauge invariance and
the support of the spatial coefficients. Then pass the bound
to J and check whether the predictor can also be chosen gauge
invariant. A local lattice representative does not identify a
continuum momentum density or the four-plane mark.

## 11:12 UTC · A gauge-invariant predictor on the shrinking patch

[Contract](../lean/oblique/WilsonPlaneContract.lean) checks that
the displayed expression is the sum over three paired nonscalar
coordinates for each i. Both loops transform by the same
conjugation. Cyclicity gives exact invariance at every field.
[SpatialLeg](../lean/oblique/WilsonPlaneSpatialLeg.lean) checks
that each B coordinate is bounded by one, is read by the patch
at every radius ≥1 and factors through R. If the six scaled A
coordinate errors each have squared norm at most D, then
[MixedBound](../lean/oblique/WilsonPlaneMixedBound.lean) gives

    E[(R(w J))²] ≤ 36 D.

Use Cauchy for the three terms of each i and then the squared
triangle bound for the two i. [Nested](../lean/oblique/WilsonPlaneNested.lean)
proves the pointwise tower formula for nested Wilson projections
and preservation of gauge invariance. Thus the predictor is
exactly E[w J | patch]. [Current](../lean/oblique/WilsonPlaneCurrent.lean)
gives Tangent.shrinking_current. With the scaling and radius
above, for every fixed k and w=K^k, uniformly in m≥0,

    E[(E[w J | X,Y] − E[w J | patch])²] → 0.

All five modules passed individually. Fixed group types, spatial
support rewrites and the identifier of a projection axiom report.
This is an estimate for a gauge-invariant single-site insertion.
The error is relative to the prediction from two full planes,
an absolute mean square. No lower bound on the signal follows.
Physical normalization by a power of the inverse spacing and the
identification with a continuum stress insertion remain open.

Before this extension the corrected combined build at 4d18f48e1
passed kernel replay and joint imports for all 178 new files with
425 reports. See /tmp/ym4d-plane/log/suite-qualified.log.

## 11:13 UTC · Test the full range of amplitudes

The mean-square bound has a stronger consequence. With M=L^K,
let w be arbitrary with β w⁴ / M → 0 and β≥1 eventually.
Take x=√(β w⁴/M), q=3+⌈Mx⌉ and s=2q+3. Then

    s/M ≤ 2x + 11/M,      β w⁴/q ≤ x.

Try to prove the same gauge-invariant conclusion with this one
choice of radius for every tolerance. Under linear growth of β
this would allow any fixed power of M strictly below 1/4, even
times any fixed power of K. This still falls short of a pointwise
stress normalization of order M⁴.

## 11:15 UTC · Powers of inverse spacing

The prior suite passed at 1f2641bc0 with 183 new sources, 440
new reports and joint imports. See /tmp/ym4d-plane/log/suite-current.log.

[Adaptive](../lean/oblique/WilsonPlaneAdaptive.lean) and
[Allowance](../lean/oblique/WilsonPlaneAllowance.lean) give the
two inequalities above and the following bound on fitting tori

    E[(R (w J))²] ≤ 36 · 18 · 51360 √(110592 x).

[Amplified](../lean/oblique/WilsonPlaneAmplified.lean) gives a single
patch schedule tending to zero in physical units whenever
β w⁴/M→0, β≥1 eventually and K→∞. All outer volumes fit eventually.
The predictor is still the conditional mean on that patch.

[PowerLaw](../lean/oblique/WilsonPlanePowerLaw.lean) and
[Subquarter](../lean/oblique/WilsonPlaneSubquarter.lean) pass. Fix
k natural and r real with r<1/4. For w=K^k M^r, an eventual bound
β≤bK gives

    β w⁴ / M ≤ b K^(4k+1) / (L / L^(4r))^K → 0.

Tangent.subquarter uses the original positive scaling limit for g.
It therefore covers positive powers of the inverse spacing as well
as the earlier K powers. Fixed a reciprocal limit by using the
zero-degree power lemma, two simplification issues and the choice
of power for a rewrite. No estimate of optimality for the true
prediction error follows from this exponent.

## 11:17 UTC · Endpoint obstruction for this estimate

[Barrier](../lean/oblique/WilsonPlaneBarrier.lean) and
[Endpoint](../lean/oblique/WilsonPlaneEndpoint.lean) pass. Write
B for the upper bound before choosing the radius. On a fitting
box, with q≥3 and β≥1,

    E[(R (w J))²] ≤ B = 36 · 18 · 51360 w² √(110592 β/q).
    B² (q/M) = (36 · 18 · 51360)² · 110592 · β w⁴/M.

If q/M→0 and eventually M,β≥1 and w≥M^(1/4), then B→∞.
For each real c, eventually c² q/M<1, so the identity and
nonnegativity force B>c. This rules out reaching the endpoint
by changing the patch width in this bound. It is silent on
the actual error. Fixed the ordering of product expansions
and a redundant tactic in the identity.

## 11:19 UTC · Fixed physical separation with volume first

The endpoint suite passed for b4ea0cb64 with 190 new modules
and 453 reports, 681 and 2042 across the two directories.
The mixed observable covered just one layer. The older transverse
result at physical lags uses all N³ origins of the plane. Ask
whether a radius independent of N suffices there, still at fixed
cutoff. Take an arbitrary finite reader in a cylinder of bounded
spatial extent d. In the elimination of a latest link, the cost
of sending its rotation to a preceding plane is supported within
one lattice step in every coordinate. Freeze links outside d+1
in the resulting expansion. Try to induct while enlarging d
only by one per elimination. When the moved link reaches the
bottom, translate the local ratio bound inside a common centered
patch of radius 3q+3 for d≤q. In the interior the change of
variables is exact. The number of eliminations can depend on
depth and reader. Such a result could give a local trial for the
actual transverse difference without a volume-dependent radius.
It would give no control on that radius under refinement.

## 11:22 UTC · Translation and restriction of an expansion

[SpatialShift](../lean/oblique/WilsonPlaneSpatialShift.lean) uses
the identity g²=E[relative | X,Y] for the positive wall ratio
g to translate it parallel to X. [Spread](../lean/oblique/WilsonPlaneSpread.lean)
and [Common](../lean/oblique/WilsonPlaneCommon.lean) fit every
translated radius 2q+3 centered at distance ≤q into radius 3q+3.
Projecting there costs at most the original error by optimality.
This bound is uniform over r. [LocalMove](../lean/oblique/WilsonPlaneLocalMove.lean)
checks the propagation estimate with that common patch. In the
interior the prediction is unchanged and on the wall transfer
is isometric, with the local loss paid once.

[Freeze](../lean/oblique/WilsonPlaneFreeze.lean) sends all links
outside d+1 to the identity. For a move within d this commutes
with the move and preserves its forward ratio because both
weights cancel off the local neighborhood. Freezing just changes
outside reader slots to constants.
[Confined](../lean/oblique/WilsonPlaneConfined.lean) handles the
support count at the latest time before and after restriction.
Qualified the two meanings of act and isometry. Replaced costly
implicit unifications by explicit arguments after two timeouts.
Fixed reduction under applications and removed an unused instance.

## 11:25 UTC · Arbitrary fixed depth with a finite spatial patch

[Peel](../lean/oblique/WilsonPlanePeel.lean) removes a spatial
link after temporarily filling all earlier levels. Restricting
the expansion to the original radius plus one preserves the
approximation and lowers the count by at least one. For a
temporal link the two-wall conditional mean is unchanged.
[LocalSum](../lean/oblique/WilsonPlaneLocalSum.lean),
[UniformStep](../lean/oblique/WilsonPlaneUniformStep.lean),
[Recurse](../lean/oblique/WilsonPlaneRecurse.lean) and
[PatchCylinder](../lean/oblique/WilsonPlanePatchCylinder.lean)
give the induction. Each expansion has fixed finitely many
readers before increasing q. At zero latest links, thin to
the slot count and lower t. Start at t=5 where the patch
eventually contains everything read by the expression.

For fixed β>0, t≥5, d, reader R, real w and tolerance ε>0, all
large q work for all periods fitting 2q+3<N with opposed planes
at 5 and beyond t+1. For any expression f read by R with link
origins in [5,t] of spatial radius at most d, patch_cylinder gives

    w² E[(E[f | X,Y] − E[f | patch of radius 3q+3])²] < ε.

[MarkRange](../lean/oblique/WilsonPlaneMarkRange.lean) verifies
that spatial radius 3 suffices for the translated four-plane
mark difference with lags 3 to t, using time range [5,t+6].
Fixed a constant in the finite sum, unfolded the window at
the base case and supplied the predicate decision for filtering.

## 11:29 UTC · Actual curvature grid, finite spatial extent

[ZeroPatch](../lean/oblique/WilsonPlaneZeroPatch.lean),
[PatchScore](../lean/oblique/WilsonPlanePatchScore.lean) and
[LocalLags](../lean/oblique/WilsonPlaneLocalLags.lean) pass.
Take the conditional mean g of M(−a)−M(−b) given the patch
of radius 3q+3 at time zero. This is a continuous gauge-invariant
trial. Its evidence equals E[g²], including at zero. Translate
the endpoints to 5 and 5+H and reflect to positive lags. The
score loss equals the error in patch_cylinder. For every positive
β and fixed w and t, uniformly in 3≤a,b≤t and H≥4q+2 on N=2H,

    w² [ C(2a)−2 C(a+b)+C(2b) − evidence(g) ] → 0 as q→∞.

[LocalGrid](../lean/oblique/WilsonPlaneLocalGrid.lean) and
[GridPrice](../lean/oblique/WilsonPlaneGridPrice.lean) pass.
For every fixed cutoff with L>1 and β>0, grid length m and
scale w, let P_q be the U-weighted evidence sum using these
trials and D_q=9! C₄+72 S−P_q. Given ε>0, for all sufficiently
large q, for all sufficiently large volume exponents j,

    0 ≤ w² (D_q − D_m) < ε,

where D_m is the previous full-plane shortfall at the same m.
Here q denotes the patch parameter and m the grid exponent.
The support radius can be fixed before increasing the volume.
The conditional mean itself still uses the finite-volume law.

[LocalCriterion](../lean/oblique/WilsonPlaneLocalCriterion.lean)
then checks the precise quantifiers under the same open continuum
hypotheses. One m≥3, frequently a cutoff i, some q depending on i,
then frequently a volume j passing the list with D_q suffices
for the threshold 1/(4 R(8+m+r)). Given a gap and support,
eventual passage holds in m, i, q, j in that order. The conditional
equivalence gets no credit toward proving passage. The estimates
on the finite Wilson law precede it and need no spectral input.
Qualified the Dyadic namespace and the transverse factor.

The precommit diff caught reuse of the existing Score filename.
Restored the counterexample module byte for byte from f5da3d36d
and named the new module PatchScore. Recompiled both and the
affected imports through LocalCriterion. No overwritten version
was committed.

## Verification and open work

2026-12-31, suite complete at 11:31 UTC. Science revision
171ee79c6a40eb07086da3908425985ac4d9f798 on astra/mass-gap-mini.
Lean 4.33.1 at 819816b2e0a3bf405af45ae5c7af2491d8f5bee6,
fixture sa-ym4-lean-3932084a, mathlib
0df444a360eaa60ab8c11dca51a86af692955474.
Formulation/WilsonDefinitions.lean SHA-256
459555bb5c673a4d395d784b2e563dedcb99747299adee73d13fbe56b723c3f2.

The scoped suite covered all 52 files in lean/heat and 647 in
lean/oblique. Regenerated the previous 34 groups from 491 sources,
checked the hashes and exact group text, reused their builds and
checked their logs. Replayed those groups with
`LeanChecker.replayFromImports`. Built the 208 new WilsonPlane
modules individually during the work and together in PlaneBatch.
The final check matched their sources to committed bytes and their
objects to the individual receipts. The 493 new `#print axioms`
reports agreed individually and grouped. The 2082 distinct reports
across both directories used only propext, Classical.choice and
Quot.sound. PlaneBatch replay passed. A joint import of the 208
individual modules checked all 493 selected signatures. These are
checks with the same Lean kernel. No separate provider review.

To rebuild individually, put a fresh output directory first in
LEAN_PATH with Mathlib and Formulation.WilsonDefinitions from
the pinned build available. Order the files from both directories
by local import dependencies. For each file f with basename m
without the extension, run
`lean -R "$(dirname "$f")" -o "$out/$m.olean" "$f"`.
A separate clean individual rebuild of all 699 files was not run.
No monorepo build, Python physics diagnostics, vocabulary lint,
PR or external publication. Pushed to the local origin only.

Local scratch in /tmp/ym4d-plane includes compile.py, suite.py,
out/PlaneBatch.{lean,json,log}, the individual logs under log/,
and log/{suite-local-grid,replay-base,replay-PlaneBatch,import-all}.log.
SHA-256 of suite-local-grid.log
460a63cc23ecdf3ed825e6b06db7e10794b5a16a6528c796f2d2f4656af257ea.

### Remaining decisions in order

1. Bound the actual late-time transverse Wilson pairing through
   refinement. The most useful unproved step would be an estimate
   on the signed response of the four-plane mark under successive
   changes of scale, strong enough to control 256^k w² C_{2^k}.
   [Two sides](../lean/oblique/WilsonPlaneShortfall.lean) and
   [the secant estimate](../lean/oblique/WilsonPlaneLastPair.lean)
   bound the full-plane shortfall from below by the current
   weighted pair divided by 128 and from above by 2359296 times
   the preceding weighted pair plus the projection loss, in the
   same units. [The patch price](../lean/oblique/WilsonPlaneGridPrice.lean)
   makes the additional loss small. To pass the list one still
   needs the absolute bound on w² D_q and the earlier readings
   at the same m and r. I could not derive these inequalities.
2. Optimizing the projection again, approximating its finite
   reader by polynomials, or enlarging the patch only attacks
   the error term. Even zero error would leave the pair above.
   No cutoff-independent physical radius is required in the
   volume-first test. The four-state example concerns general
   transfers with a simultaneous limit. It gives no obstruction
   for the Wilson law. The exponent 1/4 concerns the one-layer
   estimate alone. None of these is a general impossibility result.
3. Realize the continuum stress axis, Rotation with d≥6, the
   curl identity and spectral support, and match the dyadic
   moments of that same theory. Diagonal selection assumes the
   iterated limits. It constructs neither the required limiting
   fields nor the stress normalization. The common Wightman
   theory, Yang–Mills field identification, short-distance laws
   to every finite order and full-spectrum gap with an excitation
   remain open for the target groups.
