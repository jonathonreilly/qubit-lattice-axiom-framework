lead: OpenAI/GPT-6/configured screen-20261230
lease_until: 2026-12-30T19:46Z

# Conditional prediction across Wilson layers

The mass gap remains open. The main finite SU(2) results are
[relative trace decay](../lean/oblique/WilsonScreenRelative.lean),
[jump_loss for the actual prediction](../lean/oblique/WilsonScreenPower.lean)
and [a cost for expansions](../lean/oblique/WilsonScreenTariff.lean).
[gap_of_layers](../lean/oblique/WilsonScreenCriterion.lean) is
conditional. See [verification and remaining problem](#verification-and-remaining-problem).

## State of attack

Started 2026-12-30 19:02 UTC at 2651b962ace660dab674d3647cbe922d376a4c1b
on astra/mass-gap-mini. No user deadline. Research only.
The [target](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
requires E, F, S, G together for each group. See
[Jaffe and Witten, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6)
for context. The [port map](../library/port-map.md#0-four-facts-that-shape-the-map)
places the gap beyond CA-I Theorem 0. No imported physical estimate.
The Wilson action, torus and mark specify the finite mathematical problem.
No framework axioms, scale reference, kinetic isotropy primitive, realized
state or fitted value enter.

## 19:07 UTC · Test which sums of strings lose power

The [previous attempt](gap--response.md#what-is-missing) gives relative
suppression for a word. The issue is summation with cancellations.
I will test arbitrary real linear combinations, even when no site
is common to all words. Work on SU(2) at every real β and period N≥2.
Use n mutually separated bases on an inner layer. A term uses k of
them exactly once and ignores the others. The set can vary by term.

Try the operator I+t(I−A) at each selected site. A averages a rotation
and its inverse. Each term should be multiplied by the same
(1+tδ)^k, where δ=1/(1+640|β|). The squared cost of its adjoint on
an exterior test should be at most 1+2t² per site. Aim for decay once
k²δ²/n is large, measured against the norm of the **sum**.
Check the sharp cost with all mixed differences and test variable
degrees. Then attack the actual inner prediction. A small approximation
error relative to its norm could yield a drop without any global
bound for the conditional distribution. Try also direct responses
on successive layers and the far-plane error in opposed time cuts.

## Obligations

- gap: prove enough loss on the actual stress predictions in the
  refining regime for [product_floor](../lean/oblique/WilsonGaugeProduct.lean).
- gap: the common physical limit, field identification, charge data
  and transfer of the energy test to the full space for each group.

Searched the starting branch with rg for mixed rotations, Bessel bounds,
likelihood ratios, prediction, Chapman–Robbins and wall velocities.
Searched parts, Lean, FINISH, library including open-core, l17c and the
CA index. [Single words](../lean/oblique/WilsonResponseString.lean)
use joint eigenconditions. The [earlier trial](../library/astra63-what-a-proof-needs.md#63-how-much-is-lost-by-moving-the-wall-alone)
uses differential scores. The plaquette trial in gap-brainstorm2-max
concerns flux. No matching estimate found in those searches. No novelty
claim. Web search supplied no premise.

Only the local campaign branch is advertised. Main, planning, wider
review surfaces, the PR inventory and vocabulary lint are unavailable.
Matched the workflow, physics-loop references and primitive registry
cached under /tmp/ym4d-slab-sign to git blobs after direct reads
failed. Matched lab_ops and automation_lock under /tmp/ym4d-response.
Machine and dry push preflight passed. Model floor untested, ulimit
unavailable. Branch-local lock and one Lean job with 7000 MB cap.
Local builds and logs in /tmp/ym4d-screen. No ledger change.

## Local response and its products

[Score](../lean/oblique/WilsonScreenScore.lean) and
[Family](../lean/oblique/WilsonScreenFamily.lean) passed Lean 4.33.1,
logs Score.sgrdkl6a and Family.bgcgaf2r. Corrected a subset
hypothesis in Family. Only propext, Classical.choice, Quot.sound.

For a face p let T₊, T₋ be the inverse rotations from
[Move](../lean/oblique/WilsonResponseMove.lean) with the calibrated
angle. Put A f=(f∘T₊+f∘T₋)/2 and σ=1−(w∘T₊+w∘T₋)/(2w) for Wilson
weight w. When g ignores all outgoing links at that base,

    E[σ g f]=E[g(f−A f)],       E[(σ g)²] ≤ 2 E[g²].

The average of the two transported g has squared norm at most
3 E[g²]. Subtraction removes exactly E[g²]. Require that the
base of each selected face is outside the neighbors of each other
base. Then σ at one site ignores all the others. For each subset
A of these faces multiply the corresponding σ factors. Against
an arbitrary exterior multiplier g the products for distinct subsets
are orthogonal. Use a site in their symmetric difference. Their
squared norms are at most 2^|A| E[g²]. No bound on g in the sup
norm occurs. Next combine these responses in a signed test.

## A bound on the norm of a sum

KERNEL. [Test](../lean/oblique/WilsonScreenTest.lean),
[Degree](../lean/oblique/WilsonScreenDegree.lean),
[Rate](../lean/oblique/WilsonScreenRate.lean),
[Words](../lean/oblique/WilsonScreenWords.lean). Logs
Test.1l7d2a_y, Degree.879d3vhp, Rate.165mwpop, Words.ucgal1jn.
Corrected rewriting under local definitions and a missing argument
of image_mono.

Let D be n separated faces and g continuous and exterior to D.
Let F=∑ aᵢ fᵢ. Each fᵢ is continuous and has a subset Sᵢ of D.
On Sᵢ the averaged rotation A acts as 1−δ. Elsewhere in D the
term ignores the outgoing links at the base. If |Sᵢ|=k then

    E[g F]² ≤ exp(−(δ k)²/(8n)) E[g²] E[F²].

For n=0 take the exponential factor as one. For example, take
simple words in the direction-zero links with any continuous
SU(2) return factor ignoring D, as in words. Count k intersections
with the tested origins, in different positions and orders if
needed. The coefficients can have either sign.

For each subset J and each term insert the factors σ from above.
Their pairing is zero unless J⊆Sᵢ. Otherwise it is δ^|J| E[g fᵢ].
Thus inserting ∏(1+tσ) costs at most (1+2t²)^n in squared norm,
yet multiplies the pairing by (1+tδ)^k. Use t=δ k/(4n) and
exp(x)≤(1+x)² on [0,1]. All individual theorems used only the
three axioms listed above. This price can be poor when k≪√n.
Adding interleaved exterior factors in the single-visit version
requires the stated rotation or single-visit tests.

Different check by disintegration, informal. Freeze all links except
the outgoing ones at the selected bases. The remaining density is
a product since no plaquette meets two bases. At each factor use
the signed measure (1+t)μ−t(T₊μ+T₋μ)/2. Its mass is one. The
squared L² norm of its density relative to μ is at most 1+2t²,
by the second difference estimate on the affected action and
Jensen. Tensorize, apply Cauchy–Schwarz on each fiber, and
integrate against the true law of the frozen links. This checks
the multiplication across sites by a separate calculation. It
shares the one-site estimate. No independent provider review.

Next test nonconstant degree. Requiring one common multiplier
can discard useful information. Try pairing against a sum over
independent binary choices, one per site. A choice should kill a
term when it deletes any required site. Seek a bound even when
a term depends arbitrarily on sites outside its required set.

## 19:16 UTC · A deletion test

After 28cc48471, try a probability q=2/(2+δ²) of retaining each
tested site independently. For a retained site set x=δ/2. For a
deleted site set x=−1/δ. The coefficient vector of the product
∏(1+xσ) has squared cost ∏(1+2x²), the reciprocal of the
probability of that pattern. Two patterns differing at a site
are orthogonal in the **cost** inner product since 1+2xy=0
there. This need not be true in the Wilson inner product.

[Delete](../lean/oblique/WilsonScreenDelete.lean) kills a summand
as soon as any one required site is deleted. Group together the
subsets with and without that site. [Subtract](../lean/oblique/WilsonScreenSubtract.lean)
removes the patterns that hit every summand. If their probability
is P, the remaining test costs just 1−P. Logs Delete.7kjj21p6
and Subtract.3fb4al2b. Repaired the latter to state a linear
identity for arbitrary data. The next test will use it on the
actual projected stress without an expansion.

## 19:20 UTC · Variable support

KERNEL. [Lottery](../lean/oblique/WilsonScreenLottery.lean),
[Survival](../lean/oblique/WilsonScreenSurvival.lean).
Logs Lottery.uvj_52jw and Survival.etl7dwfs. Corrected the
complement filter in Lottery and removed a redundant tactic.
For the same D, g and F, let each fᵢ obey the rotation law on
Sᵢ⊆D. No condition on D∖Sᵢ, no fixed length. Then

    E[g F]² ≤ Pr(∃ i, Sᵢ⊆B) E[g²] E[F²],

where B is the set of retained sites in the independent experiment.
The probability can be nearly one for many alternatives. An empty
required set gives one. The theorem remainder also covers arbitrary
continuous F by keeping the measured pairings with the removed tests.

A separate informal check uses orthogonal projections on each
conditional one-site L² space. Freeze the exterior as above. Project
1 onto the orthogonal complement of all functions satisfying the
one-site rotation law, obtaining v. Since 1−σ/δ lies in that
complement, pairs to one with 1 and has squared norm at most
1+2/δ², ‖v‖²≥1−q. Expand the tensor of constants as a product
of v+(1−v). Terms are mutually orthogonal. Any factor v at a
required site kills the pairing with that summand. The surviving
squared norm is the same increasing event with retention probabilities
‖1−v‖²≤q. Bound by coupling to q, apply Cauchy–Schwarz and integrate.
This uses the same one-site inputs and no coefficient calculation.
No statement that the stress predictions admit such an expansion.

## 19:23 UTC · All layers of the actual prediction

KERNEL. [Bessel](../lean/oblique/WilsonScreenBessel.lean),
[Layer](../lean/oblique/WilsonScreenLayer.lean),
[Decay](../lean/oblique/WilsonScreenDecay.lean),
[Gap](../lean/oblique/WilsonScreenGap.lean). Logs Bessel.m_i7rmcq,
Layer.wjhr0a_g, Decay.8h5_xu_g, Gap.li_k6xgj. One failed draft
of Bessel needed unfolding a local name for the measure.

On one lattice write fₜ for the conditional mean of the mark at
the origin given all depths ≥t, Pₜ=E[fₜ²]. Pick a separated set
Dₜ of faces based at depth t. For A⊆Dₜ let h_A be the conditional
mean of fₜ∏_{p∈A}σ_p given every layer **except** t. Put

    Gₜ = ∑_{∅≠A⊆Dₜ} 2^(−|A|) E[h_A²].
    P_{t+1} + Gₜ ≤ Pₜ.
    P_z ≤ exp(−∑_{r≤t<z} Gₜ/Pₜ) P_r    for r≤z.

The middle bound works for any z>t in place of t+1. Each
multiplier may depend on both the inside and the outside, so
optimizing it gives a separate h_A. Use the orthogonal sum of
the tests with these multipliers and the displayed weights.
The empty set accounts for at least P_{t+1} by nesting. Zero
power forces all later powers zero and contributes zero in the
exponent. No rotation law on fₜ is assumed.

Separate check using the frozen exterior of layer t. After
conditioning further on its untested sites, the σ variables are
independent and centered. Applying ordinary finite Bessel there
and then Jensen when discarding the extra conditioning gives the
first inequality. For the second, multiply 1−Gₜ/Pₜ on a positive
run and take logs. This check shares the same local moment bound.

gap_of_responses uses the box depth. Starting at shell j take
lower bounds s_k for the sums in successive dyadic annuli. The
price per annulus is max(1/4,256 exp(−s_k)). The product times
w²P at the starting shell and factor(j+8) must be ≤ floorW on
arbitrarily long lists at frequently late cutoffs. This uses
[product_floor](../lean/oblique/WilsonGaugeProduct.lean),
with its charge, curl, matching and space hypotheses. It concludes
Gap A for the assumed axis. For example a fixed surplus above
log 256 per annulus and a uniform starting bound would suffice.
No estimate establishing that surplus. The numerical constants
in the squared norm bound and the use of symmetric differences
may lose much of the available power.

Next investigate what can be lost by averaging the rotations
before measuring. Seek a version retaining first differences
and variation over whole layers. Check for any obstruction to
summing these quantities in the refining regime.

## 19:25 UTC · Try the first power of δ

A different test for single visits. Use all six rotations of the
first outgoing link in the three quaternion directions with both
signs, with their paired moves on the other outgoing link. Let A
be their average, r_T=w∘T/w, a=1/(1+∑ r_T). Conditional on a
function ignoring that site we have E[a]≥1/7. At a moved field
r_T a∘T≤3 by the bound on the second difference of the action.
For an eigenfunction A f=λ f use

    u = 1 + (λ a − A* a)/4

as a nonnegative multiplier with mean at most 1−(1−λ)/28.
This should keep the pairing, trading L² control for positivity.
Apply it both to a trace and to 1−4 times its square. The latter
should give the missing lower bound for the L² norm without a
factor growing with β.

## 19:28 UTC · Positive test passes, change of plan for the square

KERNEL. [Six](../lean/oblique/WilsonScreenSix.lean),
[Overlap](../lean/oblique/WilsonScreenOverlap.lean),
[Tilt](../lean/oblique/WilsonScreenTilt.lean),
[Range](../lean/oblique/WilsonScreenRange.lean),
[Envelope](../lean/oblique/WilsonScreenEnvelope.lean). Logs
Six.j32fi3_p, Overlap.xt2fpr43, Tilt.ncchpvjc, Range.j9y7ez7i,
Envelope.1dycc2xv. Corrected one simplification under a local
definition in moved_rel. The clean batch rebuild passed through
ScreenBatch, 317 modules.

For f with |f|≤1 satisfying the same eigencondition at k separated
sites, and any exterior g, the squared pairing is now at most

    (1−(1−λ)/28)^(2k) E[g²].

The induction even works with any nonnegative exterior upper bound
on g f. To sharpen it for a trace, handle the first two moments
together. Try L=(I+3A)/4, so the one-visit first moment multiplier
is m=(1+3x)/4 and the centered square multiplier is x², x=1−δ.
Both are nonnegative. Split the measure into a positive residual
and the adjoint image under L of 2a/5 times the measure. The
latter takes at least 2/35 of the mass against each nonnegative
exterior multiplier. After r applications of L the worst squared
correlation of a trace with a constant should be

    R_r = 4 m^(2r)/(1+3x^(2r)).

If R_r decreases, induction should dominate the price by its
average with r binomial, k trials of probability 2/35. This would
avoid dividing by a potentially tiny lower bound for E[f²].

## 19:32 UTC · Relative estimate with an improved exponent

KERNEL. [Curve](../lean/oblique/WilsonScreenCurve.lean),
[Split](../lean/oblique/WilsonScreenSplit.lean),
[Trace](../lean/oblique/WilsonScreenTrace.lean),
[Quadratic](../lean/oblique/WilsonScreenQuadratic.lean),
[Mixture](../lean/oblique/WilsonScreenMixture.lean),
[Relative](../lean/oblique/WilsonScreenRelative.lean).
Logs Curve.8y506aqo, Split.wu9fpdpv, Trace.klc9itt2,
Quadratic.khb7vcfk, Mixture.yy83z2qe, Relative.mk2oucn9.
Corrected the selected power in the induction, evaluation of
continuous map squares, parsing of a negative sign and
normalization of the integrals in the last step.

If f is a continuous trace with k separated single visits and
g is exterior to these sites, then for the actual Wilson law

    E[f g]² ≤ curve β k 0 · E[f²] E[g²],
    curve β k 0 ≤ 4 exp(−3 k/(70(1+640|β|))).

The recursive bound starts at 1 and strictly decreases at each
visit. The exponential estimate becomes useful when k is large.
The singleVisit hypothesis uses one outgoing link, with the rest
of the cyclic word ignoring **all** outgoing links at that site.
Use this for a long trace. For signed combinations lacking the
same moment identities use the earlier estimates. No area law.

The proof retains the entire quadratic in the coefficient of f.
With r successful averages the first moment becomes m^r f and
the second becomes (1−x^(2r))/4+x^(2r) f². For any real test
value b the lower bound after completing the square is −R_r b².
The two positive pieces of the measure split off one site without
changing the next visit or the exterior multiplier. Their masses
against b² add to its original integral, with ≥2/35 going to
r+1. The worst case uses exactly 2/35 because R decreases.

Independent moment check, informal. Model the accumulated rotation
as a walk on the unit quaternions starting at 1. Symmetry under
signed coordinate permutations of the imaginary axes preserves
isotropy of the vector part and its zero cross moment with the
scalar part. If the scalar second moment is c, a step gives
c/4+3x²c/4+(1−x²)(1−c)/4. Its fixed point is 1/4 and the
multiplier is x². For a trace in an arbitrary original direction
with scalar part z, the second moment is c z²+(1−c)(1−z²)/3.
The ratio to maximize increases with z² and attains R_r at
z²=1. This independently checks the constants in the scalar
recursion. The split uses the same finite Wilson estimate.

Next try the first differences themselves on the actual prediction.
Test the sum of local reversible generators against the prediction.
For separated sites the off-diagonal cost should be exactly the
mixed second difference energy, with no site count in front of
the diagonal. This could give a local lower bound for the loss
when the symmetric differences cancel.

## 19:37 UTC · First and mixed second differences

KERNEL. [Jump](../lean/oblique/WilsonScreenJump.lean),
[Cross](../lean/oblique/WilsonScreenCross.lean),
[Diagonal](../lean/oblique/WilsonScreenDiagonal.lean),
[Gradient](../lean/oblique/WilsonScreenGradient.lean),
[Power](../lean/oblique/WilsonScreenPower.lean). Logs
Jump.amg40lhb, Cross.x3sn9n41, Diagonal.8wnb1lrt,
Gradient.xxpmyrqr, Power.f4zapw01. Earlier failures concerned
a commuted sum, explicit coercion of links between carrier types,
unfolding flux and the order of the parallelogram identity.

Choose one of the six moves T_p at each separated site and
write Δ_p f=f−f∘T_p, a_p=w∘T_p/(w+w∘T_p). Write F_p for the
sum of a_p Δ_p f and its counterpart using the inverse move. Put

    D = ∑_p E[a_p (Δ_p f)²],
    C = ∑_p E[F_p²] ≤ 2 D,
    H = ∑_{p≠q} E[a_p a_q (Δ_q Δ_p f)²].

Then D² ≤ (C+H) E[(f−g)²] for any exterior g. For f=fₜ,
Pₜ−P_{t+1} ≥ D²/(C+H) with value zero at a zero denominator.
One or two changes of variables give D=E[f∑ F_p] and
C+H=E[(∑ F_p)²]. The cross term uses commutation and locality
of the acceptance probability. This works without any rotation
hypothesis on the mark, its conditional mean or its expansion.
Each occurrence of f on the right of the loss bound can be
computed on layer t alone for t>2 by predict_layer.

Hand check using the two end weights u,v of each edge. Its
conductance with respect to unnormalized Haar integration is
uv/(u+v). Summing both endpoint contributions to the squared
flux gives (uv/(u+v))²(1/u+1/v)=uv/(u+v). For two separated
moves the four field weights factor into a two by two product,
so the same bilinear form on the square gives the squared mixed
difference with product conductances. This checks the factors of
two and the order of the double sum independently of the Lean
adjoint calculation.

Test a consequence of the peak theorem on a **whole list** in
the refining regime. A gapless limit with bounded initial power
should require a positive logarithmic measure of individual weak
layers, even if the choice of sites, moves and method is made
after seeing the cutoff.

## 19:41 UTC · One fifth by logarithmic length

KERNEL. [Weak](../lean/oblique/WilsonScreenWeak.lean),
[Density](../lean/oblique/WilsonScreenDensity.lean),
[Fifth](../lean/oblique/WilsonScreenFifth.lean),
[Criterion](../lean/oblique/WilsonScreenCriterion.lean). Logs
Weak.do1vqmvv, Density.in49jmfb, Fifth.sny3ypjk, Criterion.n03ei2i_.
Unfolded definitions under sums in Density and Fifth. Integration
caught two collisions hidden by separate imports. Qualified
Response.price in Overlap and renamed the local force identity
force_diagonal. Logs Overlap.oa1sixk4, Diagonal.jgyvd02z,
Gradient.mzist252, Power.8wu6mty1 supersede earlier logs.
Grouped check through JumpBatch passes, 338 modules.

A layer at integer radius t is weak if (t+1)^10 P_{t+1} > t^10 Pₜ.
Then **every** choice of either finite test above has saving less
than (1−(t/(t+1))^10) Pₜ. Call simultaneous failure of these
tests a stall. Count layers from shell j inclusive to shell j+m
exclusive with weight log((t+1)/t), total m log 2. Use the same
hypotheses as [peaks](../lean/oblique/WilsonTransversePeak.lean).
If the axis lacks a gap then for fixed j, every sufficiently
large m, and all sufficiently late cutoffs for that m, any B>0
bounding w² times power at j satisfies

    length of stalls ≥ length of weak layers
        > m log(2)/5 + log(floorW(P)/(factor(j+8) B))/10.

In particular, for bounded normalization the asymptotic lower
fraction is 1/5 in that order of limits. gap_of_layers proves the
converse implication from sufficiently few stalls with the finite
correction, allowing B to vary. This refines the annular count in
[front](gap--front.md#0442-utc--alternating-two-layers) to individual
sites in the radial index. No proof of the needed count.

Proof check. On weak steps t^10 Pₜ can grow by at most the ratio
of the tenth powers, by power monotonicity. Other steps cost
nothing. Every peak is therefore bounded by the exponential of
ten times the total weak length times the starting value. As
another calculation, split any prefix into maximal strong runs
and their complement. Each run [a,b) charges P by at most
(a/b)^10 and the gaps by one. The product over those runs
divided by (start/end)^10 is exactly the same exponential on
the gaps. This uses the existing peak lower bound in both cases.

Now test whether summing the long-trace estimate could by itself
suffice at physical distances. If the matched endpoint is nonzero,
one can use its sign and magnitude to test the minimum size of a
remainder or of the sum of absolute contributions on the lattice.
Try to obtain an obstruction even without any starting norm bound.

## 19:44 UTC · An obstruction to absolute summation

KERNEL. [Expansion](../lean/oblique/WilsonScreenExpansion.lean),
[Tariff](../lean/oblique/WilsonScreenTariff.lean),
[Signal](../lean/oblique/WilsonScreenSignal.lean). Logs
Expansion.32xkepit, Tariff.y5nxo03l, Signal.tld8ikqh. Corrected
local bindings in minimum. Clean grouped compilation passed for
all 344 sources under lean/heat and lean/oblique, 16 groups.
All 15 checks/oblique_*.py regressions passed under the numeric
lock and memory guard. Machine preflight passed. The OS refused
the nice adjustment. Released the numeric lock. These checks
do not certify the new estimates.

Fix a physical index k. Let z be the corresponding outer shell
and t any depth ≤z. Write fₜ = e + ∑ a_i u_i. Each continuous
u_i is a single-visit trace on n_i separated origins at depths
strictly below z. The sets, coefficients, number of summands,
and t can all vary with the cutoff. In the norm of the actual
Wilson law,

    √P_z ≤ ‖e‖ + 2 ∑ |a_i| exp(−3δ n_i/140) ‖u_i‖.

Pair against f_z, whose pairing with fₜ equals its own squared
norm. Apply the relative estimate per summand and Cauchy–Schwarz
to the residual. The formal result uses the square of the display.
Another check uses the triangle inequality after projecting every
summand and the residual to depth z. That calculation uses the
same relative estimate and the norm interpretation of projection.

Under room and matched, for every b strictly below the continuum
transverse pair at R(k+8), the square of the right hand side times
w² must exceed b at all sufficiently late cutoffs. A gapless
axis with the rotation and curl hypotheses makes this pair positive
for **every fixed k**. Indeed scale_hit gives a positive reading
at some later scale. Monotonicity of Q propagates positivity back
and charge_le transfers it to the pair.

Consequently, when that pair is positive, the normalized residual
and the discounted sum cannot both go to zero. If all n_i≥n,
b>0 and |w| ‖e‖ ≤ √b/2, then

    |w| ∑ |a_i| ‖u_i‖ > (√b/4) exp(3δ n/140).

This last rearrangement is by hand. Absolute summation of the
improved word bounds can still be very expensive. With a nonzero
matched endpoint it cannot give vanishing normalized power there.
This obstruction applies even with a gap if the pair is positive.
It leaves open a finite drop from one physical scale to the next,
or an argument using cancellations.

## Verification and remaining problem

Lean sources through 2d5258511c613dd59766eb6a3c67bfef23e5c252,
pushed to the local astra/mass-gap-mini branch. The 37 new
modules under lean/oblique passed individually and imported
together. A separate grouped build of lean/heat and lean/oblique
used fresh output for local code and the installed external
dependencies. Its 344 source hashes match the manifests.
All 1148 distinct axiom reports use only propext,
Classical.choice and Quot.sound. The 119 new reports agree with
the individual reports and the new sources match committed bytes.
No warnings in the passing Lean logs. LeanChecker replayFromImports
passed for ScreenBatch, LayerBatch, SixBatch, JumpBatch, ExtraBatch.
This is the same kernel. The independent derivations above are
informal. No separate provider review or monorepo-wide build.

Lean 4.33.1 at 819816b2e0a3bf405af45ae5c7af2491d8f5bee6.
Fixture sa-ym4-lean-3932084a, mathlib manifest revision
0df444a360eaa60ab8c11dca51a86af692955474. WilsonDefinitions.lean
SHA-256 459555bb5c673a4d395d784b2e563dedcb99747299adee73d13fbe56b723c3f2.
To reproduce in that environment, put a fresh output directory
first in LEAN_PATH. In import order across those two source
directories compile each file f with basename m excluding .lean
using `lean -R "$(dirname "$f")" -o "$out/$m.olean" "$f"`.
The grouped build closes each file's noncomputable section and
collects the external imports for each group.

Local files under /tmp/ym4d-screen include build.py, suite.py,
audit.py, replay.py and all.py. Logs under log include suite1.log
through suite5.log, audit.log, replay-*.log, import-all.log,
numeric-pre.log, numeric.log and the individual logs above. The
out directory has the full grouped build logs and manifests.
suite2 and suite3 record the name collisions. An initial inventory
glob included the prior WilsonScreening module. The import check
used the new module receipts to select exactly the 37.

### What is missing

- gap: On the actual refining family I have no lower bound of the
  required size on the squared response Gₜ or the quotient D²/(C+H).
  In particular the one-visit calculation does not place fₜ in
  that class. The first and second difference identities include
  no comparison of those differences to the power of this specific
  signal. The layer count is an implication with an unproved input.
- gap: There is no construction here of a continuum stress pair
  with the normalization, matching, axis, curl and rotation data,
  nor a proof that the test controls the full physical spectrum.
  The requested four-dimensional theory with all required fields,
  short-distance properties and a positive mass gap for every
  group remains open.

The immediate decision is whether a positive physical thickness
is necessary to estimate those differences. A concrete sufficient
local target for t>0 is (t+1)D² ≥ 10(2D+H)Pₜ with C+H>0, by
1−(t/(t+1))^10 ≤ 10/(t+1). It suffices away from a set of the
weight allowed in gap_of_layers. The coefficient obstruction above
cautions against trying to force an arbitrarily small answer at
a fixed physical distance. No physical gap or numerical mass
is claimed.
