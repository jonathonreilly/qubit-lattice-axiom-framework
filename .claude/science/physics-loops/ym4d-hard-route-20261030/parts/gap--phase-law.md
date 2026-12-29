lead: OpenAI/GPT-6/configured phase-8a5a
lease_until: 2026-12-29T21:41Z

## State of attack

The [Clay target](../library/cmtev-contract-r8.md) is open. Start
with the calibrated SU(2) scalar reconstruction. For a fixed m > 0
let G be the set of phases with semigroup gap at least m. The
[one-phase criterion](../lean/Phase/Selection.lean) detects whether
G is empty. The [nonzero connected four-point property](../lean/Excitation/Component.lean)
is available almost everywhere. A single point of G could have
probability zero. [The exact formula](../lean/Phase/README.md#probability-of-a-gap-and-a-four-point-measurement)
now recovers the probability of G from the original Wilson limit.
[Two moments](../lean/Phase/README.md#a-formula-with-two-moments)
suffice with unrestricted finite tests. A [finite torus
bound](../lean/Phase/README.md#a-lower-bound-without-choosing-a-trial-mass)
now tests for positive probability at some positive mass without
specifying a rate. The common lower bound remains open. The
unconditional bound 2/(B+2) holds on Q ≤ B. A [strict
improvement on one bounded interval](../lean/Phase/README.md#a-strict-improvement-on-one-bounded-interval)
would suffice. [One fixed positive value of Q](../lean/Phase/README.md#fixing-one-first-difference)
already suffices. The Wilson torus test is a polynomial in three
readings, homogeneous in the coefficients of the test. Its zero-margin
case is proved. The scalar comparison approaches the bound at every
such Q. A [strict improvement](../lean/Phase/README.md#a-positive-margin-for-products-of-unbounded-degree)
is proved on arbitrary complex combinations of separated products
at one sequence of sites. The rate is common to all phases and
all product degrees. It is a one-step estimate.

## Obligations

- unchecked: Phase.distribution and Phase.su2_distribution in Lean, awaiting independent review.

- unchecked: Phase.localize and Phase.two_moments in Lean, awaiting independent review.
- unchecked: Phase.su2_wilson and Phase.su2_floor in Lean, awaiting independent review.
- unchecked: Phase.interior_gap in Lean, awaiting independent review.
- unchecked: Phase.strict_weight, Phase.finite_band_iff and Phase.su2_band in Lean, awaiting independent review.
- unchecked: Phase.su2_quartic and Phase.no_strict_improvement in Lean, awaiting independent review.
- unchecked: Phase.su2_products and Phase.omitted_distance in Lean, awaiting independent review.
- gap: Extend the strict improvement to unrestricted finite tests, including arbitrary time filters.
- gap: Estimate the weight of G at some strictly positive rate in the calibrated limit.
- gap: Obtain the required fields, short-distance laws and spectrum in one vacuum theory per group.

## Requests

Check the use of compact subsets of the violation set, atoms on
the threshold, and the almost-everywhere quantifier in Together.
Check also the passage from a varying sequence of phases to one
finite displacement in the product construction. No external
review yet.

## Work log

2026-12-29 20:05–20:09 UTC. Origin offers just astra/mass-gap-laptop,
at 8a5a62de52b628ca95cc230265fc8daa484064c0. Sparse worktree
feature/ym4d-phase, local lock, open-ended work, preflight passed
without a memory cap or worker model check. No ai/execution or main
on that remote. Used the workflow from this tip. Searched cached
main 8b11ae2bb95e and the pack for gapped phase weights, positive
measure and the distribution of gaps. Earlier weight estimates
include the pressure test and the neutral torus alternative of
row 2297. I found no matching identity for a single scalar test.
No claim of novelty. [Jaffe and Witten](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
supply the target. No external gap theorem assumed.

Use Sussman and Alpoge's scalar construction as supplied to Lean
and check the new bridges. No use of the framework axioms (Lattice,
Qubit, Admissibility, Record), registered scale, kinetic or realized
state primitives, fitted scales, purity, atomic phase law or mass gap.

First attempt. For each finite positive-time test Z let
f = D(1) − exp(−2m) D(0), using the reflected second differences.
A positive value detects failure. Try to show

    P(G complement) = sup_Z P(f > 0).

One test should suffice on any compact part of the failure set.
Apply amplification there, then combine by translating the terms
far apart with common error bounds. Check the topology of the
phase law. For a test using only moments try the sharp constant
in (E[f p(f)²])₊² ≤ C E[f² p(f)⁴] for all polynomials p.
An independent check is to maximize the ratio over measurable
weights, isolating the positive sign and normalizing by f there.
A successful formula would still require a bound C < 1. Other
routes are to localize to a finite non-Gaussianity witness or
to control the low momentum contribution by spatial estimates.

Lean API probe and compilation of PhaseBase from the combined
source f159344d79dc0e69d6e799da845e192d4d5148c5a53424bf4ef71aeb567f96b2
are in the serial queue. No new checked theorem yet.

20:10–20:14 UTC. The API probe 1798574873-73378 confirmed compact
metrizability, Borel sets, the probability law and uniform
clustering. Some guessed lemma names failed. The Phase base
compiled in 1798574908-73700 with log SHA-256
aab983fd1b62871c081f60347999e2b6ff230bd64f21b11bb137bbba6a56808f.
The remote search path excludes the job directory, so the attempt
to import the base object failed. Use the combined source.

The new test uses h(x) = x + x²(1−x²)/2. Each positive iterate
is at most 1 on the line and nonpositive on the negative half.
Starting from |x| ≤ 1/2, the iterates increase to the indicator
of x > 0. Apply this to a f for arbitrary a > 0, shrinking a only
in the proof of sharpness. Each step uses a finite recursion over
moments. This avoids a polynomial approximation theorem, a variable
sign convention on atoms and the choice of a weight near zero.

The sign and bounded convergence proofs elaborated on the first
probe 1798575069-74557, with two warnings since addressed and
failed API lookups. The first combined test of the moment recursion
and the compact selection is pending. Trying to recover the whole
weight with just two moments will need a way to change the test
by a factor depending on the phase, without knowing the phase.

20:16 UTC. Job 1798575176-75271 caught two rewrites (integrable
pointwise difference and membership in an intersection), one
unused instance and failed API lookups. After repairs Lean 4.33.1
job 1798575307-76575 returned 0. The [Phase verifier](../lean/Phase/verify.py)
checked 194 axiom reports including all 19 new proofs against
the supplied compiled imports. Only propext, Classical.choice and
Quot.sound allowed. No rebuild of the imported construction.
Full source and log in ymphase8a5a/dist1 under the temporary
directory match the queue copies. SHA-256 in that order

    8828e48f4d17e030c67ed8137f1a53b64ec96eee83d6d719d10e94a4cb540cd2
    9d2702ae01f3dbc9b109a4881128a5611c7cfce6f1e85c007b23f2713bc74661

An alternate check of the sign limit uses the increment itself.
On [d,1−d], 0 < d < 1/2, the gain is at least d³/2. On
[−1/2,−d] it is at least 3d²/8. Thus the orbit exits each of
these intervals in finitely many steps, and cannot cross zero
from below. At zero it is constant. This agrees with the Lean
fixed point argument. No independent research gate.

Next try to replace the moments of arbitrary order by the score
2 E f − E f² for a different finite test. This is bounded above
by P(f > 0). To attain the supremum, approximate a continuous
factor multiplying a test vector simultaneously in every phase.
A distant translated tuple, sent far forward in time before use,
should supply its own phase mean as the factor. This would leave
a two-moment Wilson estimate, still to be proved.

20:21–20:23 UTC. The first two moments should suffice by the
following calculation. For a compact K disjoint from G take a test
with f ≥ d > 0 there. Multiply its vector by the continuous factor
sqrt(max(f,0))/max(f,d). The resulting defect runs from 0 to 1
and equals 1 throughout K. Hence 2 E f − E f² for the modified
test should be at least P(K) in the limit. This identifies the
infimum of E[(1−f)²] over tests with P(G).

The first general list permutation test failed to prove that two
successors avoid the first two indices. Trying direct Fin lemmas.
For the factor proof I am testing the order of the reflected tuples
and the extension from tuple expectations to all continuous functions.
Neither extension nor two-moment identity checked yet.

20:25 UTC. Job 1798575676-78618 accepted the five Multiplies
proofs with ordinary axioms. It failed on two unused probe names.
1798575687-78786 passed the two list proofs. The Hilbert estimate
is by expanding the squared norm of the difference. If the
reflected norm square of X is at most D, the absolute phase mean
of Y at most B and the three cluster errors below δ then the
squared error is at most (1 + 2B + D)δ. Choose the time shift
first because the spatial cluster constants may depend on it.
Contractions propagate norm error u to pulse error at most 2u
for every time. Testing the Lean versions.

20:29 UTC. Product job 1798575760-79275 caught an ambiguous
translation, an existing name for join and an extensionality
problem. 1798575975-81175 accepted the generation by continuous
functions, the two cluster limits and the real cutoff estimates.
It found problems with the order of rewriting an appended list,
an inner product cast, the order of two real factors and linearity
on the span. The first full verification of the two-moment formula
is running after repairs.

For the physical estimate, consider 2 E D(1) − E[D(0)²]. The
upper bound 1 follows by contraction and the square (1−D(0))².
Any gapped set of positive probability at rate m improves 1 by
at least (1−exp(−4m)) P(G). Conversely if there is never a
positive weight of such phases, we can try to normalize D(0) near
one and force D(1) near one on compact subsets of arbitrarily high
probability. This would remove the choice of m from the estimate.

20:32 UTC. 1798576103-81697 verified localization but failed on
propagating the scaled pulse, simplifying the integral identity,
the value of the constant indicator and a missing metrizability
instance. With those fixed the Phase verifier job 1798576215-82470
returned 0 with 233 reports, including 39 more proofs. Same
version, allowed axioms and compiled imports as above. Temporary
directory ymphase8a5a/two2. Source and log SHA-256

    4d863a6d2f0755cc383bb1120d3219103a6b89aa5a65c72d452e29b1d9125cbb
    ffe36eefe973bf6d303792aa94353be0fec14b8a4612ad5717a0f85bd377b626

Independent algebra check. In a finite phase law, optimize the
quadratic score after a nonnegative rescaling on each atom.
Its maximum is one where f > 0 and zero where f ≤ 0, including
an exact tie. The compact selection lemma supplies one test with
a positive sign on all bad atoms. This gives the same answer
without the real cutoff estimates. The Lean proof also handles
general laws. No new physical bound or audit.

Next replace E[D(0)²] or E[(1−f)²] by reflected squares of
finite tests. Shift each term of a real span into positive time.
In each phase its vacuum mean is unchanged. The norm square at
age k should bound the phase mean square from above and approach
it at large k. This would let us state an exact criterion on
fixed finite Wilson tests without iterated separations.

20:34 UTC. Testing a direct Wilson formula at rate m. For
F = 1 − (stencil(Z,1) − r stencil(Z,0)), put each tuple of F
wholly in positive time by its own translation and take the real
part of each coefficient to get W. In each phase the vacuum
mean is 1 − f. For each integer k ≥ 0, pair W with its reflection
at separation 2k. If the projection argument passes, the infimum
of the limits over k and Z will equal P(G). The bound is then on
the actual finite torus words, with k and Z fixed before cutoff
removal and no chosen ergodic component in the test.

20:35 UTC. 1798576374-83642 passed the placement and expectation
proofs. The real part rewrite and a scalar multiple of the
centered vector needed explicit steps. Projection test pending.

The mass-independent expression is E[1−2D(1)+D(0)²]. The lower
bound on G is 1−r² by completing the square. For an upper estimate
use the new factor 1/sqrt(max(D(0),1/2)). This brings the initial
norm square below one. The new D(1) plus 1−r dominates 2f−f²
pointwise. For D(0) at most 1/2 this is from 2f−f² ≤ 2D(1).
Otherwise split by the sign of f. With approximation this predicts
a common lower bound b on this mass-independent expression forces
P(G_m) ≥ b/2 − (1−exp(−2m)). In particular try m=b/8.

20:36–20:38 UTC. Phase verifier job 1798576481-84072 succeeded,
245 reports including the placed real span, the projection identity,
the uniform centered remainder and Phase.su2_wilson. Queue copies
match ymphase8a5a/wilson1. Combined source and log SHA-256

    cb88c30fdf94c85e93bcb7edfe576e5880e48ae1690517f31091dcaefe5cc3c7
    755be9827007d296c3932a479e7f22956a5c65d74158df097de926394e639c84

For a genuine lower bound on the proposed mass-independent
expression, write Q for the mixed first difference of the
unfiltered autocorrelation. If Q ≤ B try to prove the bound
2/(B+2), independent of the number of fields, support radius
and age. Expand the contraction inequality on s Z − (1−T²) Z,
use (D(0) − (1−2s))² ≥ 0 and choose s = 1/(B+2).
This would force Q to grow along any sequence approaching
zero cost. It would still leave the unbounded Q regime.

20:41 UTC. 1798576618-84735 accepted the elementary normalized
inequality and finite reading equivalence but failed to rewrite an
integral and simplified an exponential without unfolding a local
definition. After repairs, Phase verifier job 1798576743-85335
returned 0 with 262 reports. Lean 4.33.1, same allowed axioms
and supplied compiled imports. Queue copies match ymphase8a5a/floor2.
Source and log SHA-256

    9927e3c94036f1f0de6b81733d021542ae21b9bdd14eb6585fd956acdf4662bc
    aa0171da4df2385284b16ec305cff9de60a3a7bddc0eca8b79f9e340fcb3e5c3

Independent check on the lower bound. For a spectral distribution
of 1−T(2), the first three moments are Q, D(0), D(0)−D(1).
Cauchy–Schwarz gives the square of the second at most the first
times the third. The loss then dominates (1−D(0))² + 2 D(0)²/B
when 0 < Q ≤ B in one phase. Minimizing gives 2/(B+2), attained
by the comparison scalar in the README. For mixtures one can
use the joint spectral distribution and Jensen. The Lean argument
uses the linear lower support directly, including B = 0.

Next attack the unbounded Q case. One way to force a gap would
be to exhibit a single open interval of forbidden transfer
eigenvalues strictly inside (0,1). Check whether products of
widely separated finite tests force every such interval to carry
spectrum if the gap vanishes. No exclusion interval known.

20:42–20:45 UTC. Testing the interior exclusion criterion on
a single scalar phase. Use a direct argument with the measured
squares, without spectral mapping. If a = D(k+1)/D(k) < 1 and
b = D(k+2)/D(k), spatially separated copies should turn an
exclusion at q into c ≤ b^n − 2 q a^n + q². Take the first
power of a below q. If the one-step drop and curvature divided
by the drop are both small, the expression on the right is too
small. Job 1798576968-87204 found a rewrite on the wrong
power and a failed API lookup. 1798576987-87540 accepted
cross_power, power_spread and drop_ratio with ordinary axioms.
Testing the passage to actual spatial products.

20:46–20:47 UTC. 1798577041-87841 checked the tuple geometry
and failed four steps proving bilinearity for the chosen positive
representative. Applying its specification before simplification.
The second arithmetic probe passed scaling and telescoping.
Writing d(k)=D(k)−D(k+1), the power test implies
d(k)−d(k+1) ≥ c d(k)/2. So c D(k)/2 − d(k) increases and is
bounded above by c D(k)/2, which goes to zero. This would give
a gap m=c/4 in a component avoiding q with squared margin c.

20:48–20:49 UTC. 1798577158-88457 accepted the spatial product
limit for all four arguments in the finite span and the induction
on copies. One rewrite of a difference of two test vectors failed.
Using an explicit sum with coefficient −1 as in Approximate.
If the interior estimate passes, try to show that any strict
improvement on the supporting line in Bound for a single fixed
s in (0,1/2) is sufficient. The zero of the surplus requires
an approximate eigenstate near q = 1−s. To transfer this to a
mixture one also needs to select near minimizers on patches of
phase space. No such improvement is assumed.

20:50–20:52 UTC. Lean 4.33.1 job 1798577284-89009 passed all
282 reports including Phase.interior_gap with m=c/4 and
Phase.energy_distance. Same allowed axioms. Queue copies match
ymphase8a5a/inter1. Source and log SHA-256

    64bcab280b4c419c724eb0404ef853d367ed1d03adddd0827ca51b109df01640
    b2ebca4b5692d53bae6fe2aebad151031778bdf61bb02d1a10f934e99da3e500

Separate check of the power estimate. For a normalized spectral
variable R with E R = a and E R² = b, the variance of a product
of n independent copies is b^n−a^(2n), at most
(b−a²)/(1−a²) by telescoping and b≤1. The first crossing is
within 1−a of q. The joint small-drop and small-curvature case
would thus contradict the squared distance inequality. In the
construction the independence is replaced by iterated spatial
separation, proved at the level of matrix elements.

Testing the surplus
H_s = penalty − 4s + 4s² + 2s² Q for 0 < s < 1/2.
A one-phase lower bound δ in (0,1] should give an excluded
interval about q=1−s with squared margin δ s²/8. A global
integral bound should pass to a set of phases of positive
probability by switching between finite tests with the continuous
multipliers. No uniform surplus yet.

20:53–20:55 UTC. Job 1798577468-89702 accepted the eight
surplus and interior distance proofs but failed on an extra name
lookup. The first finite minimum test passed. It was important
to bound the approximating sequence even before capping by the
cost of the zero test. A pointwise approximation alone need not
pass through the integral. The sequence uses
Y + g_n (Z−Y) with g_n = min(1,n max(H(Y)−H(Z),0)) and a
uniform Hilbert error at most 1/(n+1). Its norms stay uniformly
bounded. Testing the integration, finite cover and weight proof.

20:57–21:00 UTC. Job 1798577728-91770 failed to expand the first
difference when integrating. Added the expansion and submitted
the band test. With R = Q+2 the identity
R E[H_s] = RL − 2 + 2(1−sR)² localizes the remaining strictness
question to 1/2 < sR < 2. This suggests testing an improvement
on a *bounded* range independent of the test. Use the limiting
first difference of the same extraction, with strict inequalities
at both endpoints so each fixed test inside is eventually inside.

21:01 UTC. Lean 4.33.1 job 1798577975-92720 passed all 305
reports through FiniteBand. The rate is s³η/128 at weight at
least sη/4. For a separate check, the scalar spectral measure
of M = 1−T(2) gives the phase cost as
(u−(1−2s))² + 2∫ y(y−s)² dμ_z(y). A mode close to y=s
can make both terms small by rescaling z. The finite cover
argument estimates how much probability excludes that mode.
The implication from the cutoff condition uses no standard
error estimates or interchanges of the cutoff and age limits.

21:03 UTC. Lean 4.33.1 job 1798578106-93508 passed all 306
reports including Phase.su2_band. Only propext, Classical.choice
and Quot.sound. Matched both files to the queue, SHA-256
f0b6ecb3b6f1961b08f952b9865ff22eaab41651a9b8eb864c9df812640c4f5b
for the combined source and
bb3ca16db26cb5c526ddf291e542ae041e14bb631bd9654fa03de150ded7cf69
for the log. Testing a reduction from an interval to one fixed
Q=B using homogeneity. The lower bound on R E[H_s] controls
the error in rescaling by the square root of B/Q.

21:04–21:05 UTC. Pushed through Phase.su2_band at 13e229c71e.
1798578156-93820 accepted the scaling and normalization
inequalities but a suggested half_nonneg name failed. Used
div_nonneg instead. Testing the fixed Q claim. At Q=B set
s=1/(B+2), so E[H_s]=L−2s exactly. For Q>B/2 take t²=B/Q.
The error when completing the square after scaling is bounded by
2((t²−1)(1−2s))² = 2 t⁴(1−sR)² ≤ (2B+8) E[H_s].
For Q≤B/2 the square term alone gives a positive lower bound.
A homogeneous quartic test should use three readings at a
single cutoff, with no division by Q. The Q=0 limit has to be
handled too.

21:06–21:08 UTC. 1798578253-94454 passed the first single
normalization criterion through fixed_iff, 314 checks. Added
explicit constants and the homogeneous bridge. For a comparison
try the very same slow(k)=1/((k+1)(k+2)) used to check the
inverse square estimates. Apply a shifts of two to the squared
sequence and b second differences. The beta moments of
x^(2a+k)(1−x)^(2b+1) give this sequence. Set b=n and
a=floor((B+1)(n+1)). Scale to Q=B. The first two ratios should
tend to 1/(B+2) and (B+1)/(B+2). This would saturate every
normalization inside one scalar example, using ordinary finite
filters, with no actual Wilson identification.

21:09–21:11 UTC. 1798578371-95038 passed through form_iff,
then the parser read a minus sign as continuation of a let
binding. Delimited it. 1798578419-95266 needed explicit
real scalars and two ring identities in the comparison.
1798578568-96191 passed the filter recurrences and the readings
but failed to expand pointwise division of functions. Testing
the repaired limit proof and the Wilson statement together.

21:12–21:14 UTC. 1798578594-96294 passed the calibrated theorem
and comparison but failed on the quantifier negation in the
obstruction. Removed an ambiguous lemma and unpacked the
existentials. Lean 4.33.1 job 1798578721-96911 passed all 336
reports, only propext, Classical.choice and Quot.sound, queue
bytes checked. SHA-256
d4fc6a7e9205566cd08f4b27ccea106fa9345762feed47986a06dfe9570d7179
for the combined source and
2b04a75d9b5630557761100e81bfc3b4b5891e7648246a469ffba1b42fc7719d
for the log. An independent calculation for the comparison uses
the measure (1−x) dx weighted by x^(2a)(1−x)^(2b), and one
further factor 1−x for the first drop. Integration by parts gives
the same ratios as the factorial recursion. The comparison is a
check at the scalar level only.

Next try an unconditional strict contraction on products of
arbitrarily many separated spatial translates in a single
calibrated phase. A bound on linear combinations of individual
translates already holds in the Excitation work. Include arbitrary
cancellations between product tests. Keep the rate independent
of the number of factors. Time stability of the resulting family
would still need proof.

21:15–21:17 UTC. Wrote a coefficient sphere compactness lemma
for a strict quadratic inequality on a closed subspace. After
fixing the sphere membership name it passed in 1798578977-98459.
A general joint continuity proof of the Gram limit hit Lean's
reduction limit twice. Changed to two finite sums of scalar
limits and an explicit real part (the guessed re lemma was
absent in 1798579017-98603). The block diagonal sum calculation
passed. It splits coefficients into two arrays depending on
whether they include the newest factor.

21:17–21:19 UTC. 1798579032-98711 passed the variable
coefficient limit. 1798579041-98781 accepted product by the
empty tuple and the orthogonality of the new factor to the
vacuum. Reordered the double sum to fix the Gram identity.
Testing strictness on all 2^n coefficients at each step. An
excitation gives a fixed r<1. At the next separation the two
energies approach E_i(a)+E_i(b) E_i(X). When b is nonzero
the second term alone has the strict bound. Otherwise use
the previous estimate for a with its empty coefficient zero.
Trying to place the sites uniformly over the decomposition.

21:21–21:24 UTC. Job 1798579164-99327 caught implicit
arguments in the single-phase step. Strengthened the step
before the next test. Use a varying sequence of phases, with
a convergent subsequence by compactness. The shared cluster
bounds give factorization at that limit. The same placement
now works for every phase. Job 1798579282-99848 passed the
compactness lemma. 1798579355-286 returned 0 from Lean through
common_products, but verify.py rejected the deprecation warning
for ContinuousLinearMap.sub_apply. Expanded that definition.
Testing the passage from the one-step bound to the quartic
test, including combinations containing the empty product.

21:25–21:28 UTC. 1798579476-1043 verified the common
placements and the passage to moved vectors. The attempted
subtraction of one coefficient did not distribute in PositiveSpan.
Replaced it with addition of the opposite multiple. The weight
calculation passed in 1798579624-1764. With d_i the number of
insertions in slot i, e_k the raw one-vector energy, try
W_k(z)=sum_i |z_i|² e_k^d_i at ages k=0 and 1. Carry both
2 E_k > W_k and 2 W_k > E_k for nonzero coefficients. These
inequalities are strict in the limiting split because e_k>0.
Thus one can choose a finite distance preserving the constants.
At minimum degree l the predicted ratio is at most 4 r^l.
The verifier initially flagged a missing base_compare report
before submitting. Added it and launched the combined check.

21:30–21:32 UTC. 1798579709-2101 checked the removal of
the empty coefficient but found a collision of weight with the
earlier gap probability theorem. Used coeffWeight for the
weighted sum. Added a separate condition on the finite word
supports at each step. The Gram bounds also suggest a direct
check on density. Omit the first site. The tail is still an
infinite product family of the same kind. The missing singleton
should be at strictly positive distance from its span, uniformly
over the number of later factors.

21:33 UTC. 1798579870-2863 passed all 378 reports including
su2_products with the disjointness condition and degree bound.
Source 59b289179d930b89833a8de22ba104d7b7dba64795b124fbfa394a52b9524de2
and log f588d9480f45cceb5ab469f8d779e49777204c98ff2b7549dd2af5653c78c94f
matched the queue. As a separate check on the moved ratio, use
the spectral measure of T(2). The extra weight (1-x)² decreases
on [0,1]. Twice the covariance of x and this weight is the
double integral of (x-y)((1-x)²-(1-y)²), which is nonpositive.
Thus weighting cannot increase the mean when the weighted
mass is positive. If it vanishes, both moved energies vanish.

21:35–21:36 UTC. 1798580003-3526 caught two rewrite
errors in the lifting and distance lemmas. Wrote out the two
extended families and specified which energy to expand.
pivot_degree has an empty dependency list. Enabled the exact
Lean message for that case while keeping the axiom allowlist.

21:38 UTC. 1798580153-4188 still failed because the
instance for Slot (n+1) did not match the product in the second
rewrite, and a partially applied function was used in place of an
equation. Composed equalities of the two branches explicitly and
isolated the block energy identity. The parser accepted the two
forms of valid report and rejected six invalid or excess examples,
including an extra axiom, a duplicate and a warning.

21:40 UTC. Lean 4.33.1 job 1798580303-5306 returned 0.
All 384 reports matched, including 209 additional proofs since
8a5a62de52. No warnings. Dependencies are contained in propext,
Classical.choice and Quot.sound. The submitted file and the
returned log match the local files byte for byte. Reassembled
the source from the staged modules and checked its identity.
Source 69d9ae4b24420f7f86f6d68b3144c4e6c10c77b246e5340a6c76ec40c4bb9cd3
and log 99c8cd3858f0df8b8bc7afb2aab3078e1315791f4c9544215d21a40a2a95fb4c.
The joint check includes the pinned Excitation proofs. It uses
the supplied imports and does not rebuild the release. Checked
the source and document links after fixing an escaping error in
the local link script.

The same strict bound on L holds when the first chosen site is
omitted, by tail_lift. Every combination of the remaining products
stays at squared distance at least E_0(X)/2 from the first
singleton in every phase. Thus even the strict bound and access
to all product degrees can coexist with failure of density.
This does not decide density with all sites present. No iteration
in time follows without control of time translates.

Decision on the unrestricted estimate. The proof chooses sites
after fixing each finite matrix. Bringing them back into a
bounded physical box would require control of all its cross
terms. Nor does it bound the full trace on such a box as required
by [the box test](../library/astra63-new-tools.md#4-proved--a-larger-entrance-by-resolving-the-signs-of-momenta).
Adding another fixed finite block or changing the rate would
leave the same missing estimate. The highest priority is to
bound the quartic polynomial at one normalization using the
Wilson action across the intermediate coupling range. The
critical tests include arbitrary signed sums of time translates
and time differences. The scalar comparison already approaches the
zero-margin infimum with these operations. A strict bound from
the action on the full class is missing. No positive mass
or change of status of the Clay problem is claimed.
