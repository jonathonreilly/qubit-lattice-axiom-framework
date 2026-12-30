lead: OpenAI/GPT-6/configured front-20261230
lease_until: 2026-12-30T13:30Z

# Wilson correlations at the outermost layer

## State of attack

2026-12-30 03:30 UTC. Continue on astra/mass-gap-mini from
f2b4d4de45b75a1e0817e2a9ec7654f03672f4fa. No user deadline.
Use [contract §0.1](../library/cmtev-contract-r8.md#01-done-the-clay-contract).
Need E, F, S and G in the same vacuum for every compact connected
group with simple Lie algebra. [Port map F1](../library/port-map.md)
places G beyond CA-I Theorem 0. No endpoint or queue change here.

## Verified findings and open inputs

The mass-gap problem is open in this work. The strongest conclusions here concern finite periodic Wilson fields and a conditional implication for the energy set of [StressCharge.Axis](../lean/heat/StressCharge.lean). All continuum data would have to be realized in one theory.

Write $h=L^K$ and $t_k=h\,2^{k+7}$ in lattice units. Pₖ is the mean square, under the original Wilson law, of the conditional expectation of the central difference of plaquette sums given the exterior at depth tₖ. That prediction depends only on the box layer. Here w is a hypothetical common field normalization, so the normalized square is w²Pₖ. In the field estimates below the gauge group is second countable and the normalized real trace is continuous and invariant under inversion. Odd means that swapping axes 0 and 1 negates the observable.

- For $|\beta|\le 1/64000$ and trace bounded in absolute value by one, the actual field satisfies $2^{t_{k+1}}P_{k+2}\le P_{k+1}$ at every k. See [exponential](../lean/oblique/WilsonRelativeDecay.lean). With h tending to infinity and a persistent matched signal at arbitrarily large fixed scales, w²Pⱼ would have to grow faster than every fixed $2^{bh}$ along such cutoffs. See [prediction_escape](../lean/oblique/WilsonPredictionEscape.lean).
- [restrict_gauge](../lean/oblique/WilsonGaugeCorrelation.lean) proves for cyclic trace that the best squared L² correlation bound between turn-odd functions on layers at least three depth units apart can be tested on gauge-invariant functions alone. This holds at every real β. The [projection proof](../lean/oblique/WilsonGaugeLayers.lean) works pointwise.
- [comparison_drop](../lean/oblique/WilsonGaugeCriterion.lean) turns that bound rₖ on successive dyadic surfaces into $P_{j+k+1}\le r_k P_{j+k}$. See the entries below for signed sweep estimates, event tests, and the separation example on an abstract spectrum.
- [finite_mass](../lean/oblique/WilsonFiniteMass.lean) gives a conditional lower bound $2^{-(j+m+10)}$ for every positive energy. This requires the charge data, a common stress signal, and a calibrated list satisfying the two numerical inequalities below. [gap_of_product](../lean/oblique/WilsonGaugeRate.lean) gives a limiting version. Neither produces the required physical estimates.
- The [SU(2) counterexample](../lean/oblique/WilsonClosedLayer.lean) applies at $\beta\ge192/p$, where $p>0$ is a four-link [Haar probability](../lean/oblique/WilsonStarMass.lean) independent of the period N. It rules out the particular local oscillation bound even for gauge-invariant odd tests on any box layer $2\le r\le N/2$. It leaves the two-layer correlation test open.

For the finite test take $P$ a rotation witness for the same axis, with $D\ge6$. Fix j and a list of length m with room on the torus. Let $Z_n$ be the transverse stress coefficient at $2^{n+8}$, with the charge signal identified with H as in the theorem. For each $k<m$ require the ratio bound above and
$256^k (Z_{j+k}-w^2 C_{j+k})\le\varepsilon$
where $C_n$ is the lattice mark pair separated by $2t_n$ along axis 2 and $\varepsilon\ge0$. With $B=P.B$ and $b=\mathrm{floorW}(P)$ the two inequalities are

$$
1024^{j+8}B\le 4^m b,\qquad
20480\,(2^{j+8})^8\left(w^2P_j\prod_{k<m}\max(1/4,256 r_k)+\varepsilon\right)\le b.
$$

All of these must hold together. The required error estimate is a continuum statement. A numerical lattice calculation alone cannot certify it.

## Obligations

- gap: the physical Wilson estimate in [§8](../library/oblique-fold.md#8-alternating-conditional-expectations-at-fixed-physical-spacing),
  or a sufficient bound for the signed pair itself.
- gap: construction, field and stress identification, common
  normalization, charge estimates and physical spectral transfer.

## 03:30 UTC · Static test at the last cut

[The previous attempt](gap--sweep.md#0325-utc--verification-and-next-test-on-the-minimal-grid)
asks about the error of an odd estimator H outside the open strip
(r,s), r=(4+2j)b and s=r+b. It uses the density transported for
j sweeps. I will try to remove that transport exactly. Write f for
the prediction at 4b and q for the response keeping just r,s.
The proposed finite bound for every grid and every such H is

    exposure(j) ≤ E[f²(1−q)²] ≤ E[f²(1−H)²].

Project f²H onto just r,s. It should still be odd there. For
the first inequality use q as the test at the moving boundary.
Since its error uses only r and s, every preceding update should
preserve the expectation against that error. Check this on a sign
chain, including the first cut where the invariance can fail.
This tests the positive product method only. It gives no sign or
decay of the stress pair by itself.

Next pursue signed decay. Use propagation of the two reflections
in §8 to localize the signed source on the diffusive scale. Test
against critical chains and compare the resulting cost with the
fourth moment criterion. Also try radial steps of variable width
to avoid comparing whole surfaces at a fixed separation.

Searched the branch with rg for transported weights, conditional
signs, pathCost, sweep propagation and strip_odd in the gap parts,
Lean, library, the CA index and the open lists. Found the strip
and contact results above. The search of the literature on lattice
decay supplied no premise. No claim of novelty. No fitted input,
framework axiom (Lattice, Qubit, Admissibility, Record) or registered
primitive (scale, kinetic isotropy, realized state) used here.

The local origin advertises only this branch. No main, planning ref
or live PR inventory. Direct workflow reads failed in the partial
clone. Checked local copies under /tmp/ym4d-slab-sign/docs against
the branch blobs before use. The cached lab preflight with the
matching lock module passed the machine and push checks. No model
floor check, no ulimit cap. Use this part lease, the serial Lean
wrapper and /tmp/ym4d-front for local builds and logs. The vocabulary
YAML is missing. Work here remains research on this branch.

## 03:34 UTC · First check and the cross term

[checks/oblique_front.py](../checks/oblique_front.py) summed all
1024 paths of a five-site chain with an odd sign and a second sign
per site. The second sign sets the next bond. After one sweep from
site zero the weighted error for q agreed exactly at r=2 for both
choices of s>2 and both couplings. At r=1 the error changed in all
six comparisons. Direct summation also gave a positive excess
E[f²(H−q)²] for the chosen H and exact equality with the difference
of errors in all ten cases. See log/front1.log. This check uses
another law and does not supply the Wilson estimate.

For the algebra, take Y=g(H−q) with g nonnegative, even and supported
off the open strip. Its projection to the endpoints is odd. Exchange
at r and test against 1 and q to get E[Y]=E[Yq]. Hence the difference
of weighted errors is exactly E[g(H−q)²], even for continuous weights with zeros.
Lean checks in progress. For development I checked 161 heat and
oblique source digests against the previous run's grouped manifests
and used the prior individual module cache.

## 03:36 UTC · Static estimate proved at every cutoff

Lean 4.33.1 accepted [WilsonFront](../lean/oblique/WilsonFront.lean)
and [WilsonStripError](../lean/oblique/WilsonStripError.lean).
See log/WilsonFront-2.log and log/WilsonStripError-1.log. The first
front build and Joint1 needed explicit coercions, qualification of
Fold.shift and a rewrite at the initial projection.

Orbit.front proves exact equality of the two weighted pairings
for any continuous test supported from (4+2j)b out. For each half
sweep, add the exterior temporarily to the conditioning mask.
The last preserved layer shields the interior, so the projection
stays the same. Its pairing with the exterior test also stays the
same. Iterate this identity. In Orbit.strip_bound use the test
(1−q)² at r=(4+2j)b and any grid layer s≥r. Orbit.strip_optimal
proves the exact identity at 03:34 for s>r. Taking g=f² gives
Orbit.strip_error and the proposed bound at 03:30 for every grid.

The source fourth moment and time evolution have both disappeared
from this test. Cross correlations under the original Wilson law
remain. No bound on the size of the optimum as b grows follows here.
The five axiom reports in the individual passing logs use only
propext, Classical.choice and Quot.sound. No separate provider review.

Try to improve the additive lower bound in Orbit.exposure_lower.
For a mean loss u one expects an exponential lower bound on the
product by Jensen's inequality. This would require a logarithmic
sum of the static errors for the positive product criterion.

## 03:39 UTC · Test at one sequence of update times

The logarithmic test is queued behind another Lean job. Start a
positive estimate for [the signed samples](../lean/oblique/WilsonScale.lean).
The critical example at the end of oblique-fold §8 has sweep moments
of order j⁻⁴. Target a gap when those moments dip below this order
at selected scales, even if the mean cost per scale stays positive.
No new Wilson law assumption in the finite comparison. Searched the
branch for six averages, higher sweep moments and dyadic sweep tests.
The closest estimate found was WilsonGreen's bound on the whole
fourth-power sum. The following is a probe.

Use n=2ᵏ, J=n², S=1+A+…+A^(J−1), A=(2+T+T⁻¹)/4, T the product of
reflections in §8. Six averages of (1−T)⁶ give a factor n⁻⁶.
Split the source as (1−A^J)³f and its remainder. Try to prove

    n¹² P(128nb) ≤ C ∑_{j<J} ((j+1)⁶−j⁶)cⱼ.

The extra four powers of n allow a geometric weight toward the
final scale. The hoped-for sufficient test involves only the moments
at j=0 and j=4ᵏ, with a sum weighted by 2ᵏ. Test the inequality
first at T=1, T=−1 and on rotations, then compare the quantifiers
with gap_of_sweeps. Establish strictness on a named class before
claiming any weakening. Smallness on the refining theory stays open.

## 03:45 UTC · A floor for the product and a finite rotation check

Lean accepted [WilsonSurvivalFloor](../lean/oblique/WilsonSurvivalFloor.lean).
Put c₀=E[f²], Xⱼ equal to the squared minimum loss and use the
path law in [the sweep notes](gap--sweep.md). Write Y(j,n) for
the product integral with factors 1−Xᵢ/256 in the interval
j≤i<j+n. The proof keeps the conditional averages, including on
non-independent paths. For any real t,

    Y(j,n) ≥ exp(−t) ((1+t)c₀ − ∑ᵢ exposure(i)/128).

For a separate derivation when c₀>0, normalize the initial f²
weight and use the conditional laws as a path measure. Integrate
the derivative of log(1−x/256) on [0,x] for x≤1 to bound this log
below by −x/255. Jensen gives the stronger exponential with the
sum of the marginal means divided by 255. The Lean argument
instead propagates the supporting line backward. See
log/WilsonSurvivalFloor-3.log after two failed rewrite attempts.

[checks/oblique_six.py](../checks/oblique_six.py) checked the
operator estimate on rotations by exact arithmetic (log/six1.log).
All five rotations passed on all five scales. Lean accepted
WilsonSix and WilsonScaleSum individually. The common toolchain
is Lean 4.33.1, fixture sa-ym4-lean-3932084a, WilsonDefinitions
SHA-256 459555bb5c673a4d395d784b2e563dedcb99747299adee73d13fbe56b723c3f2,
Mathlib 0df444a360eaa60ab8c11dca51a86af692955474 from the fixture
manifest. Started a grouped replay from sources in an empty local
output folder. The shared lock has delayed the individual checks.

## 03:46 UTC · A necessary static inequality for the product test

[WilsonStripRate](../lean/oblique/WilsonStripRate.lean) uses the
previous floor at t=2 log n. Suppose n=2ᵏ, k<2m, m≤n², c₀>0,
blockCost≤m c₀. Then on every such block,

    256 (log n) c₀ < ∑_{n≤j<2n} E[f² (1−Hⱼ)²].

Here each continuous Hⱼ avoids the open strip from (4+2j)b to
(5+2j)b and is odd under the flip at (4+2j)b. Otherwise the
survival integral is at least c₀/n² while a single term of
blockCost requires 7680 n⁴ Y(n,n) ≤ n² c₀. This is a restriction
on a proposed sufficient method. A violation would give no
disproof of a spectral gap. The first Lean run expanded the wrong
power under a logarithm. The second passed with one unused grid
assumption on required_exposure. Removed it for the third run.

Next check the new signed estimate against the old one. Seek a
single nonnegative spectral measure for which the old normalized
sum stays positive but the new one has arbitrarily deep drops.
The Wilson estimate itself stays open.

The final individual run (log/WilsonStripRate-3.log) passed
without warnings. Its two axiom reports and the three for the
survival floor use only propext, Classical.choice and Quot.sound.

## 03:48 UTC · Signed estimate and forward comparison proved

Write Rₖ=2ᵏ. [WilsonSix](../lean/oblique/WilsonSix.lean) gives
the trial calculation from 03:39. Its main term costs at most
the sixth moment sum after multiplication by Rₖ¹². The squared
norm of the remainder after averaging is at most 74 c_{2J}.
By monotonicity the same moment sum covers J⁶ c_{2J}.
[WilsonSixBound](../lean/oblique/WilsonSixBound.lean) proves
the estimate at 03:39 with C=150. It applies at all radii
at least (4+12Rₖ)b. With room at the requested offset it
bounds the absolute pair at that offset.

Define Lₖ=Rₖ⁸ c_{4^k} and Zₘ=(c₀+∑_{k<m} Rₖ Lₖ)/Rₘ.
[WilsonScaleSum](../lean/oblique/WilsonScaleSum.lean) sums the
sixth moments against Rₖ⁻³, at total cost ≤1024 Rₘ Zₘ.
[WilsonSampleGap](../lean/oblique/WilsonSampleGap.lean) therefore
bounds Bridge.raw by 300 R₇⁸ 1024 Rₘ Zₘ. In gap_of_samples,
one needs for every ε>0 arbitrarily large m at each of which
frequently in the cutoff filter there is room through m−1 and

    Zₘ ≤ ε |bare pair at index 0|.

This gives StressCharge.Gap for an Axis under Rotation (D≥6),
the common curl and matchOne. None of these physical inputs,
existence of the theory or this smallness is proved here.

[WilsonSampleMean](../lean/oblique/WilsonSampleMean.lean) checks
2 Z_{k+1}=Zₖ+Lₖ and ∑_{k≤m} Zₖ ≤ 4 W_{4^m} in the notation
of §8. Indeed each new block in W pays at least (255/256)L_{k+1}.
A good old window pays for a good new one in its second half.
Take a frequently successful scale in a finite set, keeping
exactly the cutoff filter and reference of gap_of_sweeps,
even for zero reference. This proves samples_of_sweeps.

All five files passed individually. See log/Wilson{Six,ScaleSum,
SixBound,SampleMean}-1.log and log/WilsonSampleGap-2.log after
a style warning in the first run. Only the three standard axioms.
The 161 pre-existing modules passed the fresh grouped replay, with
526 axiom reports and no warnings. See out/{Basics,HeatBatch,
FoldBatch,MoreBatch}.log. Next try a spectrum supported on disjoint
blocks of scales and a test at just one time under a critical upper
bound.

Tightened the two constants in the separate rotation calculation
to 150 and 150·1024 after obtaining the final Lean bounds. All
25 cases still passed (log/six2.log).

## 03:50 UTC · Isolating one update time

Lean checked [WilsonDip](../lean/oblique/WilsonDip.lean) with
standard axioms (log/WilsonDip-1.log). For m,d≥0,

    Z_{m+d} ≤ Zₘ / R_d + R_d⁸ Lₘ.

The proof uses only nonnegativity and monotonicity. If Zₘ has
a fixed bound B in reference units and Lₘ is arbitrarily small
at arbitrarily late m on the same cutoffs, first choose d to
suppress B, then the required smallness of Lₘ. Room at every
fixed radius must hold eventually. A bound B on c₀ and all
preceding Lₖ controls Zₘ by the same B. Under this additional
bound the remaining Wilson target is smallness at one time
4^m. These are still joint conditions on the refining family.

For a test outside the Wilson system take spectral masses 2^(-8i)
at exp(−4^(-i)) for i in [a,2a), a=4^s, all s≥0. On these
scales the normalized moment is at least exp(−1). Near 3a
the contribution of all occupied scales should be exponentially
small in a. Check convergence and the quantifiers in Lean.

## 03:54 UTC · A direct test with two disjoint sets of layers

Search for disjoint masks and nearly agreeing wall functions in
the branch found the whole-field density comparison and estimates
on individual conditional projections and strip patches. Try a
different test on the original law with no conditional dynamics
in the hypothesis. Pick 2n strictly increasing radii between a>2
and z, n=2ᵏ. Use even and odd positions on this list for masks
E and O. Target continuous observables g,h retained respectively
by E and O with

    E[M₀ g] = P(z),   max(E[g²], E[h²], n² E[(g−h)²]) ≤ P(z).

Take the prediction at z and average n backward powers of the
product of the two reflections. The two projections of this
average are the proposed witnesses. Their difference should
telescope to a boundary term divided by n. Pairing the first
with M₀ amounts to forward propagation of the prediction at a.
If P(z) is comparable to P(a) the witnesses must agree to
relative error of order 1/n in the L² norm. Such a comparison
is expected at persistently critical scales. Check the finite
result and its consequence for the signed test. The spectral
model checks are waiting on a separate Lean job.

## 03:56 UTC · Strict separation on one positive spectrum

Lean accepted the example at 03:50, including summability,
[geometric mode decomposition](../lean/oblique/WilsonSpectrum.lean),
[hole estimate](../lean/oblique/WilsonSpectralHole.lean) and
[strict comparison](../lean/oblique/WilsonSeparation.lean).
For an occupied scale i its own atom gives Lᵢ≥exp(−1).
For each m≥2 choose the largest a=4^s with 2a≤m. Then m<8a
and [a,2a) lies in the prefix. Summing the lower bounds gives

    m exp(−1) ≤ 32 W_{4^m}.

If no occupied i is less than d steps from k, Lₖ≤3127/2ᵈ.
On the low side use exp(−x)≤5⁵/x⁵, on the high side just
exp(−x)≤1, then sum two geometric series. This bounds all Lₖ
by 3127 and yields arbitrarily deep drops at k=3a. WilsonDip
gives arbitrarily small Z at arbitrarily large scales. Both
tests here have reference one. No atom at one, no selection
of a different measure for different m. This proves strictness
on a class of scalar positive moment sequences. It establishes
no strictness for Wilson action families.

See log/WilsonSpectrum-2.log after fixing a geometric sum,
log/WilsonSpectralHole-1.log, log/WilsonSeparation-1.log, all with
standard axioms only. For the new layer test, WilsonBand passed
and the first run of WilsonBandWitness missed a continuity
hypothesis in the scope of the proof. Added it explicitly.

## 03:58 UTC · Turning the witnesses into a static inequality

Band.witness passed (log/WilsonBandWitness-2.log), as did
Band.backward_mean. Now strengthen the conclusion to odd g,h
for symmetric trace. Try a test involving just original
expectations and only these pairs. At an annulus from a to z
ask for E[M₀ g]² ≤ B E[g²] whenever the odd observables on
the alternating lists satisfy n² E[(g−h)²] < 1024 E[g²].
If the witnesses meet this threshold, then P(z)≤B. Otherwise
Cauchy against the prediction at a should give 1024 P(z)≤P(a).
This gain beats the 512 factor per radius in Bridge.raw. Seek
a two-way cost comparison with the static prediction test
and a bound using only absolute first moments in the annulus.

## 04:01 UTC · Independent enumeration

[checks/oblique_band.py](../checks/oblique_band.py) enumerated six
sign chains (16, 128 or 2048 paths each) including irregular lists.
The projection tables are conditional averages computed from the
full joint mass, with nonuniform signed couplings. The correlations,
norms, odd parity and disagreement met the proposed bounds exactly
in rational arithmetic. After one extra backward step the endpoint
identity for the projected iterate failed in every case. That is a
control for using the finite range, not a proof of sharpness.
See log/band1.log. This law is only a diagnostic.

## 04:05 UTC · Probability formulation to test

The third witness build covered both oddness and the original
estimates, with a redundant probability hypothesis for one lemma.
[WilsonBandPrice](../lean/oblique/WilsonBandPrice.lean) passed
individually, including the proposed alternative at 03:58.
In the special case B=0 try the following local assumption,
n=2^j≥32. For all open events A and B on the two lists, each
disjoint from its own image under the axis swap, ask that

    96 Pr(A) ≤ n Pr(A Δ B).

Positive and negative level sets of odd u,v would give
96 E|u| ≤ n E|u−v|. Apply this to g|g| and h|h|. Pointwise,

    n |g|g| − h|h|| ≤ 32 g² + (n²/16)(g−h)²

where the outer bars denote absolute value. This excludes the
near-agreement threshold in the 03:58 test. The dynamic variables
no longer occur in the proposed condition. Need to check the set
and integral steps and the limit quantifiers, including the cost
at the first radius.

## 04:07 UTC · Limit quantifiers under test

Start from a fixed bound P₀≤C times the absolute reference
pair, on sufficiently late cutoffs, and room eventually for
each fixed k. If every sufficiently late annulus admits lists
satisfying the probability bound eventually in the filter,
iterate the proposed contraction. For the finite prefix before
that, prediction power can only decrease with radius. No
volume-independent small coefficient required at those early
scales. With Rotation, matchOne, the curl identification and
a nontrivial filter, test the contrapositive too. No gap would
force arbitrarily late annuli on which frequently every
choice of lists fails. The lists and violating events may
depend on the cutoff. Still need the uniform Wilson estimate.

Current commits 503c46cd4 (product floor), 6945b3e58 (signed
test), 4fb635528 (separation), each pushed to the local origin
on astra/mass-gap-mini. The new band calculations are uncommitted
pending the remaining checks. No continuum claim.

## 04:08 UTC · Local inequality checked

[WilsonBand](../lean/oblique/WilsonBand.lean) and
[WilsonBandWitness](../lean/oblique/WilsonBandWitness.lean)
give the estimates at 03:54 for r(0)=a and r(2n)≤z.
There are 2n sites on the radial list, with the next unused
radius also bounded by z. For a symmetric trace the two functions
are odd under turn. With P,Q the conditional projections and
S=(2Q−1)(2P−1), w the n-term average of powers of S applied
to the outer probe, set g=Pw and h=Qw. Reflection by 2Q−1
sends (1−S)w to −2(g−h). Telescoping the average proves
the squared disagreement estimate. The adjoint identity and
forward motion from r(0) give the exact readout.

[WilsonBandPrice](../lean/oblique/WilsonBandPrice.lean) proves
the 03:58 alternative. [WilsonBandL1](../lean/oblique/WilsonBandL1.lean)
gives zero price from the absolute moment inequality of 04:05.
[WilsonThresholdSets](../lean/oblique/WilsonThresholdSets.lean)
gives the positive-part integral comparison. The first L¹ proof
had a parsing error, a commuted product and a missing measure
annotation. The threshold proof needed explicit indicators
and a finite-interval bound. Passing logs WilsonBand-1,
WilsonBandWitness-4, WilsonBandPrice-2, WilsonBandL1-2 and
WilsonThresholdSets-2 under log/ have only standard axioms.
The first cost run still needed to unfold the shell radius
in the proof of the initial estimate.

## 04:11 UTC · Gap sufficient condition with open event probabilities

The individual Lean files now check. See log/WilsonBandCost-2.log,
log/WilsonBandGap-1.log, log/WilsonBandEvents-3.log and
log/WilsonBandLimit-2.log. Only standard axioms. The first combined
run used the old shell calculation. It also exposed an integral
rewrite failure. Supplied the pointwise integrability type, removed
redundant grind arguments, and generalized monotonicity to all
pairs of radii.

[WilsonBandCost](../lean/oblique/WilsonBandCost.lean) and
[WilsonBandGap](../lean/oblique/WilsonBandGap.lean) establish the
following quantitative comparison. Put wₖ=R_{k+1} R_{k+7}⁸. For
a list of m nonnegative bounds Bₖ as in the 03:58 test, use the
full odd shell test at k=0, then the two lists between successive
shells. Write Pₖ for the power at radius 128 Rₖ b.

    ∑_{k<m} wₖ Pₖ ≤ 2 ∑_{k<m} wₖ Bₖ.

Conversely there is a list with ∑ wₖ Bₖ ≤ 513 ∑ wₖ Pₖ.
Use P₀ then P_{k−1} and apply Cauchy. The two smallness tests
are equivalent with the exact cutoff quantifiers. Room and
the separation theorem give the bound on the signed pair.
This comparison concerns sufficient tests. No necessity for
a physical gap has been shown.

[WilsonBandEvents](../lean/oblique/WilsonBandEvents.lean) proves
the implication from the probability bound by integration over
open level sets at positive and negative thresholds.
[WilsonBandLimit](../lean/oblique/WilsonBandLimit.lean) proves
the 04:07 claim. The event bound for one choice of lists gives
P_{k+1}≤Pₖ/1024. The remaining early terms cost only a fixed
multiple of P₀. No rate is proved for the actual cutoff family.

Try counting exceptions. With the sum through m−1, keep also
2wₘPₘ. Success costs no increase and failure costs a factor of
at most 513. This should give a lower bound on the number of
exceptions in every long enough prefix if there are soft states.

## 04:12 UTC · Conditional lower bound on simultaneous failures

[WilsonBandDensity](../lean/oblique/WilsonBandDensity.lean) passed.
Let bₘ be the number of intervals k<m without any increasing
choice of radii satisfying expanded. Define

    Tₘ = ∑_{k<m} wₖ Pₖ + 2 wₘ Pₘ.

When the interval at m satisfies expanded, T_{m+1}≤Tₘ.
Otherwise monotonicity of prediction gives T_{m+1}≤513 Tₘ.
Hence Tₘ≤2^(10 bₘ) 2w₀ P₀. With room for each fixed radius
eventually and the fixed P₀ bound from 04:07, it suffices
that for every L, arbitrarily large m have m≥10 bₘ+L frequently
in the cutoff filter. This applies at fixed m before passing to
the limit. There is no uniformity requirement in m on those
cutoffs. For the contrapositive keep these room and P₀
assumptions as well as the charge and matching hypotheses.

If the resulting Axis has no gap, then for some fixed L,
for every sufficiently large m, eventually in the cutoff
filter one must have m<10 bₘ+L. The failures counted at each
prefix occur on the same lattice. They concern every admissible
design in each failing interval. The test includes events of
arbitrarily small positive probability. No uniform lower bound
on a violating event’s probability was derived. This is a constraint on possible soft spectra subject
to the physical hypotheses. It does not show this constraint is
violated by a physical Wilson family. See log/WilsonBandDensity-1.log.

## 04:14 UTC · Verification

The clean grouped build of 184 heat and oblique source files
passed with no warnings. The five groups are Basics, HeatBatch,
FoldBatch, MoreBatch and FrontBatch. The initial FrontBatch failed
on the older shell proof and the integral pattern noted above.
The corrected group of 23 files passed (log/replay-front2.log).
All 602 axiom reports use only propext, Classical.choice and
Quot.sound. Rechecked all SHA-256 digests against the source files
and all 76 new reports against standalone module builds
(log/audit.log). Ran leanchecker -v FrontBatch on its compiled
declarations against the imported environment. It exited 0
(log/leanchecker.log). This uses the same Lean kernel. The
help probe had no help mode. After the shell could not signal
it, interrupted that probe from its own session and supplied
the explicit module. No separate-provider check or fresh kernel
replay of Mathlib or the construction fixture.

All nine checks/oblique_*.py passed (log/suite.log). These are
the full local diagnostics for the line. Logs and grouped sources
are in /tmp/ym4d-front. No whole monorepo run, PR, milestone gate,
external submission, or change to endpoint status.

## 04:16 UTC · Trying to remove arbitrarily rare events

After 0480c0aec searched the branch for conductance, disagreement,
conditional independence, clipping and uniform integrability.
The fixed-density argument in oblique-fold §8 cannot supply a
uniform estimate through its global ratio. The finite margin
in WilsonFiniteDelay has no scale-independent bound. A direct
attempt to compare via an exchange of one whole list would pay
the overlap with the conditionally turned law. It must work on
A itself, which may be very rare. The patch calculations in
gap--sweep show why one should not expect a large overlap from
such a pointwise comparison. This is a difficulty of the
attempt and gives no decision on the event test.

Try to use the size of the stress readout to avoid small sets.
Let F be the fourth moment of the prediction at the first shell.
For each interval k require only 384 Pr(A)≤n Pr(A Δ B) when
Pr(A)≥δₖ, n≥128. For the witnesses at p=P_{k+1}>0 clip g,h to
[−t,t] with t²=p/(65536 δₖ). Call these G,H. Integrate threshold
events for their signed squares. The target estimate is

    E[G²] ≤ p/16384 + 3δₖ t² ≤ p/8192.

Pair G with the inner prediction, and g−G with the prediction X
at the very first radius. Both pairings use the same mark. Try

    X(g−G) ≤ g²/2 + 4 X⁴/t².

If p>Pₖ/1024 then E[M₀ G]≤3p/8, so p²≤2²¹ δₖ F.
Taking δₖ=1/(2²¹·1024^(2(k+1))) would give a mesh-independent
probability threshold at fixed k for a family with a uniform
first-shell fourth moment in reference units. This assumption
does add a tail requirement. It too has to be proved for the
Wilson family. The comparison itself is now the issue.

## 04:21 UTC · Integrating a probability threshold

Generalized the positive threshold integral to carry an integrable
error function. WilsonThresholdSets and WilsonBandL1 each pass
individually. The first cap_tail attempt bounded |cap t x| while
needing |x−cap t x|, corrected by splitting the real order.
On |x|≥t one can pay just X⁴/t², using

    (x−cap t x) X ≤ (x−cap t x)²/4 + X²,
    X² ≤ t²/4 + X⁴/t².

This would replace 2²¹ by 2¹⁹ in the floor. Checking the signed
integral, clipping and the original zero-error special case.

## 04:24 UTC · Counting with a moving floor

Lean verifies clip_loss and test_of_majorant. The main idea is
to control max(Pₖ,H/1024ᵏ), H=|C| times the absolute value of
the reference pair. This avoids accumulating the same fourth
moment error afresh at each step. The first new threshold
calculation missed a rewrite for an empty event and had a
nested absolute value parse error. Checking the corrected version,
the single-annulus alternative and the abstract gap implication.

## 04:25 UTC · Tail control matters for the witness argument

[Four states](../checks/oblique_frequent.py) give a control with
full support. Rare signs have combined mass δ/4, ordinary signs
are refreshed independently. Add independent noise at rate
1/(4·512²). Use the rare sign (zero otherwise) as mark, its
projection on the second observation as h and the projection
of h back on the first as g. For k=0,1,7 the test enumerates
all 81 eligible event pairs. At each k exactly two fail and
both have first mass below δ. The readout, norms and agreement
bounds hold for n=512. With p=E[h²], v and F the second and fourth
mark moments,

    p>v/1024,      2¹⁹δ v² < p² ≤ 2¹⁹δ F.

Thus the two-observable estimate alone cannot give the proposed
bound with v² substituted for F. This checks a simplification
outside Wilson theory and says nothing against the Wilson estimate.
The exact arithmetic log is /tmp/ym4d-front/log/oblique_frequent.log.

## 04:27 UTC · Trying the annulus inequality on Wilson fields

One can try to prove the unthresholded absoluteGap on the actual
Wilson law in the small |β| interval of WilsonDecay. Generalize
the local comparison from a single mark to an arbitrary integrable
continuous odd f kept on E. For |v|≤1 kept on O, aim for

    E[f v] ≤ 2 card(O sites) 2^(−separation) E|f|.

Assign each site the price 2^(−distance to E) in depth, and
improve v by Wilson updates everywhere the price is below one.
Then take v=g/(|g|+ε). Separation of order the logarithm of the
number of O sites should suffice. I want a bound independent of
the period at fixed radius. This would test a conditional gap
input at strong bare coupling, a regime that does not cover
the contract's continuum scaling.

## 04:30 UTC · Frequent events proved conditionally

[WilsonFrequentSets](../lean/oblique/WilsonFrequentSets.lean),
[WilsonFrequentStep](../lean/oblique/WilsonFrequentStep.lean) and
[WilsonFrequentGap](../lean/oblique/WilsonFrequentGap.lean) pass
individually with only propext, Classical.choice and Quot.sound
in the reports. Removed an unnecessary unfold and two letI warnings.

At fixed k take δₖ=2^(−19−20(k+1)). Under the earlier mask geometry,
n=2ʲ≥128, test 384 Pr(A)≤n Pr(A Δ B) only for Pr(A)≥δₖ. The
comparison pays for both signs. It implies

    P_{k+1} ≤ Pₖ/1024   or   P_{k+1}² ≤ 2¹⁹ δₖ F.

Here F is the fourth moment of the prediction on the very first
shell of the same cutoff. No normalization occurs in the finite
inequality. If eventually F≤(C |reference|)², even zero reference
is allowed. Under the room, trace, charge, signal and matching
hypotheses, gap_of_frequent proves Gap A for the same count condition
as test_of_counts with covered replacing expanded. No estimate of
F in reference units or of that count has been proved at physical
coupling.

First Wilson check of the other route succeeds. relative_mix
compares E[g f] for a bounded g to E|f| times the weighted
oscillation cost. This uses oddness of f, a vanishing mean
obtained by projection on the empty mask, and the small-|β|
update theorem. The first run needed a tactic indentation fix.

## 04:34 UTC · Transverse test and the decay exponent

For small |β| try rᵢ=(1024+i)t, t≥128, n=512. The price
2^(a−t) uses the smallest a≥0 for which a+dist(x,E)≥t. Thus
it is one on E, 2^(−t) on O and at most quadruples between
neighbors. The number of O sites is at most (4096t+1)^4
by injection into a signed coordinate box. The target is
P(2048t)≤P(1024t)/1024 with no dependence on period. This is
a test of the mechanism. WilsonRefine.escape already forces w²
above any fixed exponential in the mesh factor under the stated
small coupling and nonzero oblique matching hypotheses.

A different physical input could improve the fraction 1/10.
Assume matching directly along the spectator axis e₂, at distance
2 shell(k). The mark swaps sign in axes 0 and 1, both transverse
to this displacement. In the FaceRay tensor the corresponding
pair(0,0)=Z is nonnegative, and H≤5Z by the six coefficients.
This matching is a new open assumption. The previous oblique
matching alone does not give it. It uses one straight axial pair
and no reflection argument or tilted period.

In the recurrence for StressCharge.W at D≥6 the old value pays
at most 1/4. At step k multiply by 4ᵏ. The new contribution is
bounded by a constant times 1024ᵏ w² Pₖ, since 4·2⁸=1024.
The recurrence uses max, so no summation loss. Each exception
in a decreasing majorant can cost at most another 1024. Thus a
necessary condition for no gap should be

    m < 5 bₘ + L

eventually, assuming one bounded renormalized prediction, even
at a later fixed radius. Check this route under the exact
physical assumptions. It asks for no division by a bare reference.

## 04:36 UTC · Finite Wilson contraction verified

Under continuous normalized trace of absolute value at most one,
trace inversion symmetry and the topological hypotheses in
[WilsonBandMix](../lean/oblique/WilsonBandMix.lean), if |β|≤1/64000,
the proposed comparison holds in the original lattice units.
[WilsonBandDistance](../lean/oblique/WilsonBandDistance.lean)
proves the volume and separation bounds.
[WilsonBandSmall](../lean/oblique/WilsonBandSmall.lean) gives

    E|f| ≤ 4 E|f−g|

for arbitrary continuous f on E odd under turn and continuous g
on O when 4 card(O sites)≤2^b and separation in depth is at
least b. [WilsonBandRadius](../lean/oblique/WilsonBandRadius.lean)
takes b=t and proves grid_drop for every t≥128. Thus small_drop
gives P_{k+1}≤Pₖ/1024 for every cutoff in this region and k≥10.
Resolved two shadowed names in the neighborhood proof, missing
namespace for R and natural number normalizations. The individual
Lean files pass without warnings. No extrapolation to large β.

Transverse.charge_le, lattice and peaks also pass individually.
If Gap A fails under the transverse hypotheses then for each fixed
starting index j, for all sufficiently large m there is some k<m
such that eventually in the cutoff

    4ᵐ floorW(P) < 20480 R(j+8)^8 · 1024ᵏ · w² P_{j+k}.

The index k is fixed before taking this limit. No volume factor.
Next test the count consequence and what is forced if strong
coupling meets a bounded prediction in physical units.

## 04:38 UTC · One fifth, conditional on axial matching

WilsonTransverseCount passes individually after enabling classical
decisions for the finite count. For every bound C and starting
index j, failure of Gap A forces m<5 bₘ+L on all sufficiently
large m and sufficiently late cutoffs for each such m, simultaneously
for all designs passing control with that C. Control asks for
a decreasing majorant of w² P_{j+k} starting below C and dropping
by 1024 on the successful annuli. In particular count_max compares
1024ᵏ times that majorant with 1024^bₘ times its first value.
Testing actual drops, clipped event tests, and small |β|.

Next question. Does a live transverse pair force the prediction
in physical units to diverge at strong coupling even if the
theory is gapped? Try to prove exponential *relative* decay of
P₂ᵣ/Pᵣ, without dividing by Pᵣ, using relative_mix in both
directions. A bare absolute mixing estimate would still cost w².

## 04:42 UTC · Alternating two layers

The concrete transverse lists pass in WilsonTransverseGap,
including gap_of_coverage with the first fourth moment in
renormalized units and escape under failure of Gap A.

WilsonMomentRate and WilsonTwoMasks pass individually.
Suppose |E[fv]|≤r E|f| for odd f on one layer and |v|≤1
on the other, both directions. Approximate the sign of the
projection with v to get an L¹ contraction with factor r.
On f living on E, the symmetric T=P_E P_O P_E therefore has
moments ≤r^(2n) ‖f‖∞ E|f|. A first moment greater than
r² E[f²] would contradict Cauchy–Schwarz along n=2^k. This
proves the squared norm bound with no uniformity required
in ‖f‖∞ / ‖f‖₂. Fixed an implicit natural index, projection
typeclass inference and sign simplification.

Applying this to just two dyadic shells should give relative
decay exponential in the smaller radius. First application
needed the trace continuity hypothesis explicitly included,
then simplification on both sides of the square comparison.

## 04:44 UTC · Relative obstruction verified

The individual Lean files WilsonRelativeDecay and
WilsonPredictionEscape pass. For every cutoff with |β|≤1/64000
and k≥0,

    2^shell(k+1) P_{k+2} ≤ P_{k+1}.

The proof uses the two-layer comparison with factor 2^(−t)
from 2t to 4t, where t=shell(k)≥128. No division by P.
For a fine family with mesh factor h=Lᴷ tending to infinity,
assume that at arbitrarily late fixed k some εₖ>0 eventually
satisfies εₖ≤w² Pₖ. Then for each fixed j,b, eventually

    |β|≤1/64000  ⇒  2^(b h) < w² Pⱼ.

A matched live oblique Offset signal gives this assumption, as
does a matched transverse pair positive at arbitrarily late indices.
This strengthens the normalization-only obstruction for this method.
It does not exclude a normalization or construct any continuum fields.

Reopening the large β problem. The current update has acceptance
exp(β Δ/2−80 |β|), so its own loss of speed can reflect the
choice of clock. To separate this from a real local obstruction,
test the exact outgoing-star conditional expectation, with the
outside field flat and then gauge transformed. The two endpoint
gauge changes of a single link use disjoint sets of other sites.
A link trace should be predicted nearly perfectly in either
case as β grows. If so, the total oscillation paid at those sites
alone is too large for the small-coupling argument, even if the
conditional update is exact. Uniformity in volume matters.

## 04:46 UTC · Lower partition mass independent of volume

WilsonStarMass passes Lean. For any chosen site define good
proposals on its four outgoing links by testing the finite list
of all plaquette patterns against the identity exterior. Require
energy <1/640 for each pattern. Continuity and trace(1)=1 imply
positive probability p under four-link product Haar. Evaluation
at the chosen site preserves this probability in every volume.
At most 80 affected faces imply action ≤1/8. The first proof
needed the probability instance for Haar and rewriting the
location of the active slot inside each conditional.

For the real trace of link 1 an incoming 01 face gives A≥1−f,
A the action after replacing the outgoing links. With β≥192/p
try the pointwise lower bound

    exp(β/4−β A) (f−3/4) ≥ (β/64) 1_good −2.

If it integrates, the conditional mean exceeds 3/4. Under either
of the two endpoint changes it should drop below −3/4 in SU(2).
For disjointness try the sum of all four coordinates mod N.
Incoming origins of the first endpoint have sum −1. At the second
endpoint the corresponding sums are 0 and 1.

## 04:49 UTC · Odd observable under test

Replace a single link trace by F=(τ₁−τ₀)/2, odd under the
same axis exchange used in the annulus test. At flat exterior
first switch the sign at the endpoint of link 0. The transformed
F is the mean (τ₁+τ₀)/2. Switching the source sign as well,
or moving the endpoint sign to the end of link 1, gives its
negative. Each term in the mean can be controlled by an
incoming plaquette, using trace inversion on the other one.
Outside the origin the two further changes have disjoint
supports. The observable is gauge dependent, which will
limit the scope of any obstruction.

## 04:54 UTC · Large β obstruction on SU(2)

WilsonStarPin, WilsonStarGauge, WilsonStarOsc, WilsonStarMove and
WilsonStarLimit pass individually with only standard axioms.
Resolved face projection elaboration, Haar product indicator and
trace rewrites, the name gauge, a continuity elaboration timeout
and the induced topology for SU(2).

Let p>0 be good_pos. For N≥3 and β≥192/p, su_two gives a
continuous odd input F of initial total oscillation bound two.
Every coordinate bound on its exact conditional average after
integrating the outgoing links at the origin has total >3.
Indeed the average at one exterior is >3/4. The two other
exteriors give values <−3/4, and after erasing the origin
the changes use disjoint sets of sites. For any continuous
replacement preserving this average on each exterior the
total must exceed 3/2. The update in WilsonUpdate preserves it
pointwise by a two-proposal swap, so the raised estimate (total
≤1/4 here) is false in this regime. This rules out extending
the existing all-input spread lemma, including its turn-odd
version, to arbitrary positive β. The test has open links. It
does not rule out contraction on gauge-invariant functions or
at positive physical separation.

[Direct enumeration](../checks/oblique_star.py) of all sixteen
proposals in a two-element gauge group checks the signs and
conditional partition functions by summing the full action.
At exp(β)=2 the positive mean was 16785405/16793701 for periods
2,3,4. The two support sets intersect at two sites for N=2 and
none for 3,4. At β=0 the mean vanishes. This is a distinct
finite check, no SU(2) integration. Log in
/tmp/ym4d-front/log/oblique_star.log.

## 04:55 UTC · Rechecking the comparison on invariant data

Grouped replay reported a collision between Fold.power_nn and
Band.power_nn through different combined import scope in
WilsonFrequentStep. Qualified the former and queued the module
and its two dependents. The individual files had passed.

The counterexample uses a gauge dependent input. For masks whose
link origins are separated by at least three units of depth, try
projecting a function of one mask onto the other. Every gauge
on the receiving vertices can be extended by the identity on
the source vertices. The projection should already be gauge
invariant. If this works, the optimal L² comparison between
these odd sectors can be tested on invariant inputs alone,
without projecting out the charged signal or changing constants.

## 04:59 UTC · Projection and a closed-loop test

WilsonGaugeLayers passes. Extend any gauge on endpoints incident
to the receiving layer by the identity away from its one-step
depth neighborhood. This keeps every link on the source layer
fixed. The Haar change of variables in the conditional integral
proves projected_invariant pointwise. Queued restrict_gauge.
Use u = P_E g, v = P_O u. Both are invariant. The proposed
restricted comparison at u,v bounds Q(v) by r Q(u), since
their pairing is Q(v). Two applications of Cauchy–Schwarz
should suffice to extend the same comparison to all odd inputs.

For the opposite direction on local oscillations try a closed
loop. Take two loops exchanged by turn, each with only one
outgoing link at 0. Force the return transport on one loop
to be −1 by a remote change. Vary the exterior just near 0 by
a gauge which flips signs on links out of 0 while leaving the
exterior of the loops fixed. A gauge on levels 1 and 2 changes
no link originating at levels 1 or −1 for N≥5. Need the loop
to cross level zero a second time outside nbr 0. Then the
conditional law at 0 should flip the sign of the mean while
only sites of zero initial oscillation and 0 change.

## 05:02 UTC · Independent check with noncommuting links

Use squares of side two based at −2e₂ along axes (2,0)
and (2,1). Set all links to 1 except the direction 2 links
at x₂=−2, x₀≠0, where the sign is −1. On the zone with sum
of coordinates zero mod N and x₂≠−2 vary all links between
two signs. This meets the loop origins only at 0. Near the
star the two configurations are pure gauges. At N≥4 the
other level-zero crossings are far enough.

[Quaternion calculation](../checks/oblique_closed.py) evaluates
all 4096 star proposals with all 18 incident plaquettes, no
assumption on local signs. For periods 4 and 5 at exp(β)=2 the
conditional means are ±3230055/3684103 with equal conditional
partition sums on the incident faces. Log in
/tmp/ym4d-front/log/oblique_closed.log. The SU(2) test in
Lean uses a separate concentration inequality.

## 05:06 UTC · Measuring a variable drop

restrict_gauge passes Lean with only standard axioms. The first
integration proof for the box timed out. Trying a general depth
lemma before specialization. The closed-loop proof has passed
gauge invariance, conditional locality and the exterior identity,
after replacing a timing-out propositional tactic and correcting
the direction of three modular equalities.

Try variable ratios rₖ≥0 for P_{j+k+1} ≤ rₖ P_{j+k}. A large
prediction somewhere in a list of length m should force

    floorW(P) < factor(j+8) w² Pⱼ ∏_{k<m} max(1/4,256 rₖ).

The truncation keeps the right side sensitive to older peaks
after multiplication by 4ᵐ. The two-valued choice r=1/1024
or 1 gives exactly 4^(5b−m) for b failures. The continuous
choice r=(k+1)/(256(k+2)) would yield just 1/(m+1), even
though none of its steps would pass the 1/1024 test.
A product this small would pay a slowly increasing initial
normalization too. No such field estimate has been established.

## 05:10 UTC · Finite calibration

The lower bound product_floor passes Lean. A possible way to
remove the initial power would be to use reflection through
the spatial plane at depth s and turn the L² norm into an
axial pair at separation 2s. The periodic geometry leaves
a problem. The reflecting surface also contains the opposite
plane s+N/2. Moving the pair of planes to 3s,3s+N/2 leaves
one plane on each side of the old surface. A nested conditional
expectation identity cannot be assumed. No reduction of the
box prediction to one axial pair follows.

Try instead a finite certificate. On a single cutoff with room
at j through j+m−1 ask for an upper error ε on

    256ᵏ (Z_{j+k} − w² pair(location(j+k))),    0 ≤ k < m.

Here Z_n is evaluated at 2^(n+8). Multiplying the error by
4ᵏ ≤ 4ᵐ puts it on the same scale as the product. If the
old part of the envelope is paid by 4ᵐ floorW and the new
part with this error by floorW, test an exclusion of energies
below 1/(4·2^(j+8+m)). Numerical error bars inferred from
data would not suffice. The required error is a one-sided
continuum estimate, as yet unproved.

## 05:14 UTC · One-shell obstruction under test

WilsonGaugeCriterion and both parts of the closed-loop geometry
pass individually. The finite-mass proof first rewrote 2^10
instead of 1024^(n+1) in the scalar initial bound. Selected the
power explicitly. The numerical check of the envelope in
/tmp/ym4d-front/ratios.py initially canceled a factor four
incorrectly in the checking script (log/ratios.log). With the
original coefficients 5·1024 for the new input and 20480 for
the bound, all 19607 rational lists of lengths one through five
passed. A last ratio of zero need not kill the previous peak
(log/ratios2.log).

Try moving the squares by r e₃, 2 ≤ r ≤ N/2. Their link
origins should all be on the box face of depth r. The torus
translation preserves Haar and action. Pulling back an alleged
oscillation bound to the old patch should then rule it out for
a turn-odd gauge-invariant function of just one box layer.
This would test a proposed application of the local estimate
to the precise domain of comparisonOn.

## 05:16 UTC · Conditional quantitative theorem

The standalone Lean runs passed for WilsonGaugeCriterion,
WilsonGaugeRate and WilsonFiniteMass. The two-level test uses
r as an upper bound for squared correlation of all continuous
turn-odd gauge-invariant inputs supported on the two layers.
The lossless comparison gives a drop in power by this same r.

- With the existing transverse matching, charge, curl and room
  hypotheses, gap_of_product needs arbitrarily long lists, each
  on frequently late cutoffs, on which factor(j+8) times w²Pⱼ
  times the product is ≤ floorW(P). The starting scale j is fixed.
  The slowly improving example and its telescope both pass.
- [finite_mass](../lean/oblique/WilsonFiniteMass.lean) instead
  assumes one list on one cutoff, the one-sided error from
  05:10, and a bound on the past using only P.B. It proves the
  stated bound on each positive energy of A. Use ratio from
  WilsonGaugeCriterion for its step hypothesis, or prove it
  just for the actual prediction. This theorem neither supplies
  a calibrated list nor constructs the assumed spectrum.

The closed-loop mean identities now pass too. The quaternion
check also passed at period 8 with the new face-position test.

## 05:18 UTC · Why two opposed planes require care

The 218-file replay found an ambiguous majorant in the finite
proof after combining the imports. Qualified StressCharge.majorant.
The single-file result had passed. Rechecking with all changes.
The translated face lemma initially failed to simplify zero
multiples and the mask decision.

I tested the projection shortcut from 05:10 on a periodic
nearest-neighbor sign chain. Take N=8 with bond weight 3 for
equal signs and 1 otherwise. Write C(d)=E[X₀ X_d], and set
u=E[X₀ | X₁,X₅], v=E[X₄ | X₃,X₇]. Enumeration gives

    E[u²]=E[v²]=C(2)=68/257,
    E[u X₄]=E[X₀ v]=C(4)=32/257,
    E[uv]=400/4369 < 32/257.

Thus even when the two normalization identities hold and either
projection alone preserves the pair, applying both can lose it.
This check concerns the proposed generic argument. It makes
no claim about the magnitude of the deficit in a refining
Wilson law. /tmp/ym4d-front/planes.py and log/planes.log contain
the calculation including controls. No Lean theorem asserted
for this diagnostic.

## 05:22 UTC · Invariant obstruction verified at the origin

[Closed.su_two](../lean/oblique/WilsonClosedLimit.lean)
passes for N≥4, β≥192/p with the same strictly positive
four-link probability as at 04:54. On the selected patch the
initial coordinate bounds vanish except for 2 at the origin.
Outside the patch the input can have nonzero oscillation. The
two conditional means are >3/4 and <−3/4. Changing the patch
preserves all the other loop links. Therefore every coordinate
bound on the exact conditional average has patch sum >3/2.
The same is true of any continuous replacement preserving the
conditional mean at each exterior. The proposed raised bound
sums to ≤1/4 there. This obstruction applies to a gauge-invariant
turn-odd input. It does not prove an increase in total oscillation
over the entire torus. The stress majorant qualification and the
translated geometric support also passed individually.

## 05:23 UTC · Gauge-invariant obstruction on a single layer

[WilsonClosedFace](../lean/oblique/WilsonClosedFace.lean)
locates every link origin of the translated squares at depth r.
[WilsonClosedShift](../lean/oblique/WilsonClosedShift.lean)
transports the conditional integral and bounds the assigned
cost at the translated patch. In the last module, making the
shifted bound explicit and rewriting with a function equality
resolved the two remaining simplification failures.

[Closed.layer_obstruction](../lean/oblique/WilsonClosedLayer.lean)
now passes in both builds. For SU(2), β≥192/p and 2≤r≤N/2,
there exists a continuous gauge-invariant odd function on that
one box layer with the stated coordinate bounds. Neither its
exact conditional average nor the update from WilsonUpdate at
r e₃ satisfies the proposed raised bound. This blocks the
small-β proof's coordinate estimate even on the restricted
input class. The two-layer L² comparison remains open in the
large-β regime under refinement.

## 05:25 UTC · Verification and handoff

Proof sources through c27fe36ebdf5279dc4502ac8cf38eabf117a92df,
base f2b4d4de45b75a1e0817e2a9ec7654f03672f4fa, on
astra/mass-gap-mini in the local origin. All 60 new Lean files
built individually with Lean 4.33.1 and the fixture pinned at
03:45. In /tmp/ym4d-front, log/replay-front6.log records the
successful combined replay after fixing the proof of the last
translation. The four earlier groups are unchanged. The hashes
in the five manifests match all 221 current heat and oblique
sources. log/audit2.log reports 721 distinct axiom queries, no
warnings, and only propext, Classical.choice and Quot.sound.
All 195 queries for the 60 new files match the individual builds.
The combined sources and full build logs are in out/. The additional
leanchecker -v FrontBatch replay of the new declarations exited
zero (log/leanchecker2.log). It uses the same kernel. No independent
provider review, rebuild of external imports or monorepo test.

All twelve checks/oblique_*.py passed. Nine were run at 04:14,
then the three new diagnostics frequent, star and closed passed
as added. log/suite.log covers the first nine, log/oblique_*.log
covers the individual runs. The Python examples give separate
finite checks. They supply no inputs to the Lean proofs.

For direct module builds with the same fixture, put a fresh
output directory first in LEAN_PATH and use the machine's
Lean wrapper. Take the files in lean/heat and lean/oblique
in topological order of their local imports. For source f
and basename m without extension use
`lean -R "$(dirname "$f")" -o "$out/$m.olean" "$f"`.
The grouped replay separately assembles sources in dependency
order, retains external imports, drops internal import lines,
and closes file-local noncomputable sections. The staged
sources have no generated dependencies on the groups.

**Open work, ranked by what it would settle**

1. Prove an averaged bound on the actual Wilson predictions in
   physical units in the refining regime. The highest-value test
   I could not establish is the weighted product bound at 05:16
   even for SU(2). Pointwise control via the existing one-site
   update fails by the two-square example. Positive strip
   products have the cost at 03:46. The event method needs
   fourth-moment and boundary probability estimates. The
   small-β bound cannot supply this result in the presence of
   a live signal and controlled initial power.
2. Obtain one common normalization and rigorous control of the
   transverse matching error. The opposing-plane test at 05:18
   shows why substituting two independently reflected predictions
   can fail. A direct estimate of the signed correlation or of
   the missing conditional covariance would avoid that substitution.
3. Construct the nontrivial common continuum vacuum and prove
   the field, ultraviolet, stress, rotation and spectral
   identifications required by the contract. Even a certified
   number for the lattice ratio would leave these steps.

Changing dyadic thresholds or applying the same bounds to
further layer labels supplies none of these inputs. The next
decision is whether the contribution from the outer path around
the periodic time direction can be controlled by measured
long-distance pairs, uniformly in the mesh, before comparing
the inner predictions. This remains open. No claim that the
mass gap or its negation follows from the current results.
