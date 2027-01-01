lead: OpenAI/GPT-6/configured staple-ORFnwJ
lease_until: 2027-01-01T12:03Z

# Mixed Wilson correlations of the shear observable

## State of attack

1 January 2027, 11:09 UTC. Starting at
201cbe89b3c3a9925c2c3399e0ff3511761400ca on astra/mass-gap-mini.
No user deadline. Target [G](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
in the same four-dimensional continuum theory as E, F and S for
each compact connected group with simple Lie algebra. This attempt
concerns the finite periodic Wilson input. The full problem is open.

**Result.** The strongest conditional result here is
[Triple.spectral](../lean/oblique/StapleThreeGap.lean). It
reduces the decay input on the SU(2) mesh to two comparisons
of binary events on [three time planes](../lean/oblique/StapleOrigin.lean)
and a polynomial reference lower bound. The finite Wilson
estimates proved here are [insufficient](../lean/oblique/StapleNecessary.lean)
to supply those comparisons. The continuum hypotheses in that
theorem are also open. There is no solution of the Clay problem
in this part.

## Obligations

- gap: Prove the upper bound on the *relative* square in
  [Check](../lean/oblique/ArmOnePacket.lean) with its comparison error,
  or a physical decay bound on the unfiltered readings.
- gap: Prove the continuum construction, field identifications, short
  distance laws and the calibration used by
  [exclude](../lean/oblique/ArmPacketTest.lean) on one theory per group.

## Repo search and plan

The [previous attempt](gap--arm.md#next-decision) proposes
retaining the extra arm in the Wilson integration by parts.
The [Gram identity](../lean/oblique/ArmCompressed.lean) gives
the full mixed square. A new scalar test equivalent to the spectral
conclusion would leave the dynamical question untouched.
I will first look for cancellations between arms on different
slices. Next test spatial summation and conditioning on links.
A successful estimate would have to survive division by the
reference at time one, including the refinement limit. Preserve
both time walls and the signs. A bare bound would be partial.

Searched lean, parts, FINISH and the open-core, l17c and open-registry
notes for clover, extra arm, projected score, conditional, Gram, packet
and residual in combination. Closest hits here are gap--scale and
gap--arm. [Port map F1](../library/port-map.md#0-four-facts-that-shape-the-map)
places the gap outside CA-I Theorem 0. No novelty claim.
No assumed gap, fitted data, or extra axioms. The separate framework
of Lattice, Qubit, Admissibility and Record and its scale, isotropy
and realized-state primitives supply no inputs to this calculation.

Local mirror only, no main, planning ref or live PR inventory.
Direct methodology retrieval failed. Used cached workflow,
physics-loop and references, premise registry and lab tools
matching the base tree by blob ID. Branch lock acquired and
machine preflight passed, model floor untested and ulimit
unavailable. Lean 4.33.1 runs serially with a 7000 MB cap.
Scratch and logs in /tmp/ym4d-staple.ORFnwJ. Vocabulary lint
is unavailable in this sparse checkout.

## 11:13 UTC · A way to remove the size of the conditioning set

An integration by parts alone leaves the term in
[upper_eq](../lean/oblique/WilsonShearRestriction.lean). The two
opposed walls move in the same direction and the conditioning
sets are not nested. Keep one wall fixed as a common conditioning
set. First prove a bound on the remaining dependence with that
wall held fixed. Test the mechanism for |β| ≤ 1/64000, where
[spread](../lean/oblique/WilsonInfluence.lean) is available.
The [earlier layer estimate](../lean/oblique/WilsonRelativeDecay.lean)
uses odd tests and pays for the sites of a layer before applying
the moment argument. Here the goal is a bound for arbitrary
continuous tests with zero projection on the shared region,
independent of all three region sizes. No monotonicity in β is
assumed.

For a function f control its pairing with h by the weighted
sum of site oscillations of h. The question is whether such a
bound for h on a region extends to every h when f reads that
region. Minimize the cost at fixed pairing. The local updates
should make the oscillations outside the region arbitrarily
small. The shared region can have weight zero. Try alternating
projections with this bound and remove the initial factor by
[geometric_rate](../lean/oblique/WilsonMomentRate.lean).
A literature search on the lattice Ward identities and the
[Clay statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
provided context only.

## 11:19 UTC · Conditional estimate checked

Write P_A for the Wilson conditional expectation on links based
in A and Q for the Wilson squared L² norm. Let H be a subregion
of both A and B. In any allowed depth let A outside H have
depth ≤ a, and B outside H have depth ≥ b. For continuous f on A,

    Q(P_B f) - Q(P_H f) ≤ 4^(-(b-a)₊) (Q(f) - Q(P_H f)).

[conditional](../lean/oblique/StapleConditional.lean) assumes
the continuous normalized trace bounded by one and |β| ≤ 1/64000
in the existing finite Wilson model. There is no constant depending
on the size of A, B, H or the lattice. The proof gives a weighted
estimate for tests on the full field via
[extend](../lean/oblique/StapleExtend.lean). At fixed pairing,
choose tests with cost arbitrarily close to the infimum. The sum
of oscillations off the region must tend to zero, by updating
each such site. Zero weights are permitted on the shared region.
[transfer](../lean/oblique/StaplePass.lean) propagates the
estimate, [angle](../lean/oblique/StapleAngle.lean) removes its
initial factor by powers of P_A P_B P_A, and
[strip](../lean/oblique/StapleDistance.lean) constructs the weights.
Subtract P_H f at the start. A direct comparison of two differently
placed opposed pairs has distance zero if one includes both slabs.
The next test is to condition first on a single wall.

Lean logs under the scratch log directory, in dependency order,
StapleFreeze.if47nige, StapleExtend.7lzolvfy, StaplePass.qfkhq2vx,
StapleAngle.vwjvs_m3, StapleDistance.405v3e58 and
StapleConditional.bxbo7he9. Each passed with zero warnings and
reported only standard axioms. Earlier drafts failed on coercions and subtraction order (Freeze.7y2livya), infimum
slack, strict positivity outside the region and a name collision
(Extend.2qku7x1x and .6woccv5k), and lints or elaboration
(Angle.0t5whsta and Distance.bqx68240). All logs have the Staple
prefix. No continuum result follows yet.

## 11:22 UTC · Moving the cut

Established [walls](../lean/oblique/StapleWalls.lean) at all β
for the repository's SU(2) measure. For N=2B and 4 ≤ d ≤ B−4
the negative ordinary correlation V(2d) of any odd three-slice
test f equals Q(P_{d,d+B} f). The proof uses
[two_walls](../lean/oblique/WilsonPlanePast.lean) by duality
and [diagonal](../lean/oblique/WilsonShearGram.lean).
The planes retain all outgoing links. With 4 ≤ r ≤ t, 2t ≤ B,
and |β| ≤ 1/64000, [moving](../lean/oblique/StapleFar.lean)
now gives

    V(2t) ≤ 4^{−(t−r)} V(2r) + 4^{−(B−t−1)} Q(f).

First the [single plane](../lean/oblique/StapleNear.lean) at t
is inside the earlier slab and at least t−r from its ends.
Next condition on that plane. Adding t+B costs at most the
second term, since it lies at circular distance B−t from zero.
The stronger far_bound subtracts Q(P_t f) from Q(f) in this
term. No sum of absolute coefficients and no count of sites
enter. Keeping the second term is essential to this argument.
There is no general bound here on Q(f)/V(2r).

After an explicit reduction of the side predicate in the
failed StapleWalls.fbfdkk9b, Lean passed StapleWalls.d9r1fm5s,
StapleNear.b8tww4v_ and StapleFar.gzwnpvau with only standard
axioms reported. Next combine the readings at physical lags
one and two, then use Gram positivity to test what matching
would force even at fixed microscopic separation.

## 11:26 UTC · A restriction independent of field normalization

Use [Raw.fixed](../lean/oblique/ArmRefinement.lean) at j=1 for a
positive matched continuum reading at lag one. Assume its mesh,
alignment and Tables hypotheses. Write s=step, b=L.B, so N=2(b+1).
Let u(r)=V(2r) for the clover with **neither** β nor Z included.
Then u(s)>0 and u(2s)>2δ u(s) eventually for a fixed δ>0.
The moving bound and Q(clover)≤4 give, eventually when
|β| ≤ 1/64000,

    δ u(s) 4^(b−2s) < 4.

This [bound](../lean/oblique/StapleMatch.lean) uses just two
matched lags. Since b/s tends to infinity, for any fixed C,
C 2^b u(s) < 1 eventually under the same restriction. Thus even
growth of the full multiplier up to C 2^b cannot give a positive
normalized limit on a small-coefficient subsequence. Compare
[the earlier scale](../lean/oblique/ArmSeparation.lean), which
has 2^(K s) with K fixed and uses a K-dependent lag.

[Retention](../lean/oblique/StapleMicroscopic.lean) uses Gram
Cauchy-Schwarz between levels i and i+2. Hence if 2^K u(5) ≥ 4
then 2^(K(s−4)) u(s) ≥ 4 once the geometry fits. This contradicts
the preceding estimate. [Microscopic](../lean/oblique/StapleCollapse.lean)
therefore forces 2^K u(5) < 4 eventually on the small-coefficient
indices for **every** fixed K. A uniform positive witness at lag
ten would exclude this branch without any bound on normalization.
I have no such witness. β may itself approach zero.

Lean accepted StapleMatch.g2dlfjpl, StapleMicroscopic.s3gdj2ei
and StapleCollapse.b2k_xdty. Earlier logs StapleMatch.lc63iw47
and StapleMicroscopic.6bny6ewl record shadowing of bare and
rewriting the wrong power. No new axioms in the passing reports.
Next seek a criterion at a fixed physical strip width applicable
also when the single-site expansion fails. The key obstruction
is uniformity as β and the width in lattice units grow.

## 11:32 UTC · A sufficient test at one physical width

The next chain allows any β. It is a conditional result. For a
width s in lattice steps, take the slab [j−s,j+s] and up to
two other planes K exterior to its interior, possibly none.
Let g be any continuous real test on the ends and K. With
P_D again conditioning on the indicated full time planes, ask

    Q(P_{j,K} g) − Q(P_K g) ≤ q (Q(g) − Q(P_K g)).

[Window](../lean/oblique/StapleWindow.lean) only involves
marginals on at most five planes. Its small-β instance holds
with q=4^(−s). For arbitrary β the Wilson factorization gives
[inside](../lean/oblique/StapleScreen.lean) with K retained.
Thus Window suffices for all exterior g. This also provides
a separate direct integration proof of the screening used above
when the pin set is empty.

[Two successive observations](../lean/oblique/StaplePair.lean)
contract by at most D=1−(1−q)², including the case when the
observed planes coincide. With t pinned, expand the two ends
of the interval centered at B+t by s each time. After m steps
with t+ms+3 ≤ B the [remaining cost](../lean/oblique/StapleAnnulus.lean)
is at most D^m Q(f). Apply Window with no pins to the first
plane through the preceding two-wall projection. Iterating the
[one-step comparison](../lean/oblique/StapleAdvance.lean) gives

    V(2(t+ks)) ≤ q^k V(2t) + k D^m Q(f)

for [the indicated room](../lean/oblique/StapleSeries.lean).
The two errors have different roles. One depends on physical
lag and the other on how many strips fit on the opposite side.

At s=step, [Fits](../lean/oblique/StapleLags.lean) requires a
fixed q in (0,1) along arbitrarily fine cutoffs with enough
space for m steps and arbitrarily small D^m relative to u(s).
[of_normalized](../lean/oblique/StapleSpectral.lean) gives
one way using a positive match and a bound on the normalized
return term. Taking t=s and k=2^j−1 gives OneLag with C=2.
Then [spectral_of_window](../lean/oblique/StapleSpectral.lean)
uses [spectral_of_eleven](../lean/oblique/ArmPhysicalScale.lean)
to prove SpectralGap E under exactly the displayed continuum
and table inputs. No spectral support of the probe was used.
The single physical width, two pins and control of the return
term are choices in this sufficient test. I have not proved
Fits on a physical refinement or constructed the theory.

Passed logs with prefix Staple under scratch log, in order,
Screen.w2bldn4m, Window.o62wfai8, Pair.0reksfp1,
Annulus.i1ycxgj3, Advance.8e5h1g1v, Series.kiry8dqg,
Lags.f2723w_d and Spectral.zmgc1z7f. Earlier failures record
expensive congruence and unresolved membership (Screen.u2h2dyaq),
lints (Screen.kw28vo20), implicit projection arguments
(Annulus.khuhgi94), an unqualified successor rewrite
(Series.vavtyugc) and use of positivity for a one-bound
(Lags.johe254a). Next distinguish strict contraction on each
fixed torus from a uniform bound.

## 11:36 UTC · Strict contraction at every finite coefficient

For each N and each real β the finite test is strict for every
width. [Redraw](../lean/oblique/StapleRefresh.lean) just the
outgoing links on the middle plane j by Haar measure. The action
changes by at most 160 N³. The conditional Wilson density on
this plane therefore dominates Haar by

    c = exp(−160 |β| N³).

Write h=P_{j,K}g. [Jensen and optimality](../lean/oblique/StapleNoise.lean)
give Q(g−h) ≥ c Q(g−avg_j h) ≥ c Q(g−P_K g), since after the
redraw the average of h reads only K.
[finite_window](../lean/oblique/StapleFinite.lean) concludes
with q=1−c, using strict positivity, no smallness assumption.

[The limitation](../lean/oblique/StapleObstruction.lean) is
also checked. Take the certificate 4^(−s) on |β| ≤ 1/64000 and
1−c elsewhere, s=step. On a matched mesh with positive
reference, for all sufficiently fine cutoffs, **every** q ≤ 1
at least as big as the selected certificate and **every** m
with 2ms ≤ L.B+1 satisfy

    u(s) < 10 (1−(1−q)²)^m.

This directly fails the M=10 test in Fits. At larger coefficients
the right-hand power is at least 1/2. For small coefficients
it is at least 2^(−L.B−1) and the microscopic calculation
already bounds u(s). Thus any witness to Fits must improve on
these bounds infinitely often. This statement concerns the
certificates and leaves the actual optimal loss open.

Passing logs under scratch log, with Staple prefix,
Refresh.7tb9wi4z, Noise.bllxn2fv, Finite.ea6rgifa,
Price.h7yvjpzh and Obstruction.2rdolhud. Earlier attempts
failed on a literal token (Refresh.kiay4_6n), pointwise
multiplication (Noise.w9jvhaik), the expanded mask
(Finite.x323wkj3), an instance (Price.7lg5axs0) and a lint
(Price.s73or92g). Next check the periodic calculation through
a separate finite model and run the cumulative suite.

## 11:39 UTC · Independent transfer calculation and a plateau

A separate test in scratch cycle.py uses integer powers of
positive symmetric transition matrices and rational conditional
averages of selected spins by direct sums. At q=1/2 it checked
the full quadratic form by exact Schur elimination in 24617
pin assignments across 3759 windows on cycles of length 32 or 48.
There were 68 reflection comparisons, 36 near steps and 236
outward expansions, counting repeated geometries at different
widths or with different tests. See log/cycle.log and
log/diagnostic-preflight.log. The numeric lock was acquired
and released. nice could not lower priority despite preflight.
The single process reported peak RSS 16400384 and passed.
Diagnostic script SHA-256
6f05b1fa6b9079a331edc5e7fd9567f4e04a9b7b18b1d599396e57763d571077.

A pure return term occurs in this calculation. To isolate it
in Lean, take the [three-state cycle](../lean/oblique/StapleCycle.lean)
with T=I+J where every entry of J is one. The observable
is the oriented cyclic change from the site one step before
to the site one step after the insertion, zero for agreement.
Its transfer matrix W is skew with row and column sums zero.
Hence TW=WT=W. One observed plane has zero signed numerator.
For a and b ordinary bonds separating the insertions,
N=a+b+4, the negative two-insertion trace divided by the
partition function is

    −tr(W T^a W T^b) / tr(T^N) = 150 / (4^N+2).

This is positive at every separation. The [loss proof](../lean/oblique/StapleCycleLoss.lean)
gives at least half the variance left after prediction at width
one, for arbitrary exterior weights and each fixed pin fiber.
Thus even a uniform conditional loss does not justify dropping
the return term for general odd tests on periodic chains.
This model is a check on an inference, with no identification
with the gauge action. The Lean statements concern the transfer
matrices and weighted quadratic forms. Passing logs
StapleCycle.d4ymm5vk and StapleCycleLoss.ah349mui, after a
finite-index coercion mismatch in StapleCycleLoss.8r9t6q4o.

## 11:41 UTC · First cumulative check and a further question

Revision 0cc36d65392a06a0d297aef56f76249dafc15e61 on origin.
Scratch check_staple.py matched the exact 1170 source files,
including 1143 against prior batch sources, artifacts and saved
reports. All 27 new modules compiled individually and as a
batch, with 61 matching axiom reports, replay and joint imports
passed. The 3408 reports together use only propext, Classical.choice
and Quot.sound. See log/suite-0cc36d653.txt, SHA-256
6156baaf7dec3b3a8ab3450dc687cb0a4e7a7f8e11cc1afda9fe847b88ad0bb1.
No clean rebuild of earlier batches or repository-wide test.

Further question on the missing uniformity. Can the real-valued
comparison be obtained by checking only binary events on the
five planes? Try thresholds of the signed square of a centered
test. Compare errors in mean absolute value, then invert the
signed square and use least squares conditional on the pins.

## 11:48 UTC · From binary events to the continuum criterion

There is now an alternative test using just probabilities of
disagreement. Take the same two ends, middle and pin planes.
Let X be a threshold event on the ends and pins, Y one on
the middle and pins. The events are closed thresholds of
continuous real scores. [Decisions](../lean/oblique/StapleEvents.lean)
asks for an event Z on the pins alone with

    Pr[X differs from Z] ≤ K Pr[X differs from Y].

A common threshold is sufficient since the scores can be shifted.
All probabilities are for the finite Wilson measure. This includes
rare events. K must be uniform in the events and in the selected
cutoffs. With no pins, Z is a constant decision.

The proof approximates the pin decision from above with
continuous forecasts, including at atoms. Counting integer
thresholds yields [reconstruction and disagreement](../lean/oblique/StapleBits.lean)
to within one. Sum the forecasts, then translate and rescale
to get [the L¹ bound](../lean/oblique/StapleReconstruct.lean)
with arbitrarily small slack. Apply this to x|x| and y|y|.
With S(x)=x|x|, the inverse estimate is
(x−z)² ≤ 2 |S(x)−S(z)|. For x centered given the pins and Q(y)≤Q(x),
least squares and [the integrated inequalities](../lean/oblique/StapleErrors.lean)
give Q(x) ≤ 16 K² Q(x−y). Thus for K≥1,
[window](../lean/oblique/StapleBinary.lean) holds with
q=1−1/(16 K²).

On [Circle.mesh](../lean/oblique/CircleMesh.lean) the side is
2(units²+1). The [visibility assumption](../lean/oblique/StaplePhysical.lean)
is 1 ≤ s^d u(s) eventually for some fixed natural d, s=step.
A polynomial upper bound on the complete normalization and
a positive reference match suffice. With m=s, the return error
times s^d tends to zero for fixed q<1. No upper bound on d
is needed.

The [spectral theorem and contrapositive](../lean/oblique/StapleCriterion.lean)
still require the continuum, heat and Tables inputs in that
file and visibility. Under these hypotheses it suffices to
prove Decisions for one fixed K≥1 on arbitrarily fine cutoffs.
Conversely, absence of a spectral gap would force a strict
violation for every K≥1 on all sufficiently fine cutoffs.
This gives a search for witnesses with no time filters or
derivatives. I have not proved the uniform event comparison
or the other missing inputs.

Passing Lean logs in order, prefix Staple,
Bits.k6pnd_d2, Compare.u6sj0aof, Reconstruct.0ygw3jkd,
Signed.jzoixgb9, Errors.7n8kwh0_, Binary.0eig__xb,
Events.gu31kdy0, Physical.k03srrlo, Criterion.4glg4er5.
Earlier drafts failed on index types (Bits.admffd1i),
integrability and pointwise addition (Compare.kcms02pn,
Compare.lzg5gruc), absolute-value notation (Events.6rjv4370)
and locally scoped mesh notation (Criterion.lle3t0_6).
Criterion.tp8ab8tz exited zero but the axiom gate rejected
two declarations with sorryAx. Spelling out the mesh resolved
the failure. Only the final, clean version is committed.

## 11:51 UTC · Combined build found a name collision

At f749125c1 the 9 new modules passed individually. In the
cumulative check an earlier import introduced another Window
taking a natural number. The batch failed, see
log/suite-f749125c1.txt and log/rejected-BinaryBatch.log.
Qualified Strip.Window at the use in StapleBinary. The chain
now passes individually again with no warnings. Current logs
StapleBinary.qoy0t0rl, StapleEvents.ao1xumlw,
StaplePhysical.9qseb3jh, StapleCriterion.sl1wumsk.
A further exact table diagnostic was deferred by numeric
preflight due to machine load.

## 11:52 UTC · Verification and a simpler geometry

At 60d9b2842ec3aee8ebbf046c2df64fb0320df7a2,
check_binary.py matched the exact 1179 Lean sources in
oblique and heat. Passed separate and batch compilation of
the new code, replay, 36 joint imports and 82 signatures.
All 3429 axiom reports including the saved ones use only
propext, Classical.choice and Quot.sound. See
log/suite-60d9b2842.txt, SHA-256
0648595a9c2d741e9046198b3f12d044d80d16da7a47b7a433e9423bccaef683.

After preflight passed and the numeric lock was acquired,
a separate diagnostic enumerated all decisions on 3 by 3
tables. For each finite K from the exact optimal binary
errors, cleared denominators and checked positivity of

    q diag(a) + (1−q) a aᵀ / W − P diag(1/b) Pᵀ,

where P is the table, a and b its row and column sums,
W the total, q=1−1/(16 K²). The matrix kills constants,
so a two by two minor and its diagonal suffice. Passed
19683 positive tables with entries from {1,2,4}, and 15008
from {0,1,3}. For the latter, 3619 had empty rows or columns,
1056 admitted a perfectly predicted nonconstant event and
had no finite K. Those were omitted from the matrix test.
For uniform vertex to incident edge channels on even cycles
of lengths 4 through 16 the exact K was half the length.
For the centered distance from one vertex the fraction of
variance lost was 12/(length²+8) in each case. These are
finite arithmetic checks only. See log/binary-preflight-2.log,
log/tables.log and tables.py, SHA-256
c46929747c6c27705dff8526de900b0ed2f832f294a0c3f623485d70e89d33e7.
Peak RSS 15695872, nice unavailable again, lock released.

There is a shorter way round the periodic lattice. Keep the
plane t as the **left end** of the slab. Then in the return
estimate only the right end must move. Try conditioning through
t and B+t+d+s to estimate t and B+t+d. This needs just one
pin and the two observations are never simultaneous. Both
the forward and return tests should use only three planes.

## 11:58 UTC · Three planes suffice and the return may be sparse

Let N=2B and take s at the same fixed physical scale as before.
Write X and Y for threshold questions, each on the indicated
planes. Call a comparison successful with constant k if some
answer Z on the baseline planes has error at most k times
the error of Y for predicting X. The quantifier over questions
is universal, including arbitrarily rare events. See
[Decisions](../lean/oblique/StapleEvents.lean). The new
[Check](../lean/oblique/StapleOrigin.lean) needs only

| X | Y | Baseline | Constant |
|---|---|---|---|
| 0 and B | s | none | k |
| 0 and B+(i+1)s | 0 and B+is | 0 | Kᵢ |

For the second row select any subset I of 0,…,s−1. With
1 ≤ s^d u(s) and d a fixed natural, the requirement is

    ∑ (i in I) 1/(16 Kᵢ²) ≥ (d+1) log s.

Every Kᵢ ≥ 1 may depend on the cutoff. Only k ≥ 1 stays
fixed. Both tests involve three time planes at a time.
[Translation](../lean/oblique/StapleShift.lean) proves that
these locations suffice. The earlier five-plane test needed
a common bound on all windows including two arbitrary pins.

For the proof let P(a,b) denote the projection on a,b, and
P(a) that on a. In the outward direction apply the first
row after [screening](../lean/oblique/StapleTriple.lean)
through P(t,B+t). This costs q=1−1/(16 k²).
For the [return](../lean/oblique/StapleRight.lean) set
yᵢ=B+t+is. Keep **t as an endpoint** and use the slab
[t,yᵢ₊₁]. The second row bounds

    Q(P(t,yᵢ)f) − Q(P(t)f)
      ≤ rᵢ (Q(P(t,yᵢ₊₁)f) − Q(P(t)f)),

where rᵢ=1−1/(16 Kᵢ²) on I, and the projection bound gives
rᵢ=1 otherwise. The [product](../lean/oblique/StapleProduct.lean)
replaces the earlier power of the two-observation cost.
The [sum of losses](../lean/oblique/StapleBudget.lean)
makes this product at most s^(−d−1). Consequently,
[on the finite torus](../lean/oblique/StapleThreePlanes.lean)
for s≥4, 2s²≤B and 2(m+1)s+6≤B,

    s u((m+1)s) ≤ (s q^m + 4m) u(s).

[Dyadic decay](../lean/oblique/StapleThreeLags.lean) and
[Triple.spectral](../lean/oblique/StapleThreeGap.lean)
use the tests and reference lower bound together on arbitrarily
fine cutoffs. This is a sufficient criterion under the displayed
Tables, continuum, short distance and heat inputs. I have
neither proved the two probability estimates along a physical
refinement nor constructed that refinement.

Passing logs under scratch log, with prefix Staple,
Triple.nad_aiy9, Right.6ofupase, Product.dlrn9vg6,
Budget.nucxbbs8, ThreePlanes.pltn0wg1, ThreeLags.upr1qe2u,
Shift.cjcdap6b, Origin.nkvogxpe and ThreeGap.2lp1n9u_.
Earlier failures include a congruence timeout and an ambiguous
name (Triple.0xaj3jfi, Triple.r518_tg0), associativity and pair
order (Right.eeybo7uo), ambiguous factor (Budget.nyovg6n1),
a missing lower bound on height (ThreeLags.m5jyj_s0) and
unused instance lints (Shift.cqfgl1q9).

The combined run on tree e3aaec7d3 rejected four warnings
on the open of Binary due to ObliqueWilson.Binary in the
larger import set. See log/rejected-TripleBatch.log. Qualified
the opens. Current clean individual logs with prefix Staple,
Budget.3vl5q4ti, ThreePlanes.4gaogxnu, ThreeLags._o67yddc,
Shift.5w0lzkro, Origin.42wyma05 and ThreeGap.r08xi_ow.

## 12:01 UTC · Combined check and independent calculation

Commit 812da9f0017d29b117e1aa265766375858207ec7 has the
verified tree 884ed2e1037720d4a4aec55b658c9e2aa6d39bc9.
The combined check matched 1188 oblique and heat sources
and 3449 axiom reports. Replay of the new batch and joint
import of all 45 additions with 102 signatures passed.
See log/suite-tree-884ed2e1037720d4a4aec55b658c9e2aa6d39bc9.txt,
SHA-256 25f46742270409be65fbc0bcd7c7033478e6b60c0c008ba438bb641cfe630085.

The independent calculation in triple.py uses two integer
symmetric matrices on three states, one with unequal row sums,
one with diagonal 40 and other entries 1. On the length 64
cycle at widths 1 to 4, enumerate the endpoint events and
minimize the error in each column by majority, including
each fixed fiber for the second row. Compute squared
predictions by sums and correlations by direct products.
Passed 120 forward and 400 return comparisons, 1200 products
over choices of offsets and 808 iterated bounds. These counts
include repeated geometries with different tests. This checks
the finite recurrences, with no assumption of matching or
of the logarithmic lower bound. Numeric preflight and lock
as before, peak RSS 16515072, nice unavailable, lock released.
See log/triple-preflight.log and log/triple.log. Script SHA-256
ead5f910d35b41771cce11e9f21a8f831a831b521e575e86152243f6068a581c.

Now test the explicit certificates against this weaker
criterion. On a visible matched sequence the small coefficient
case should eventually be excluded. At other coefficients
the total single-plane refresh loss should be at most 1/2,
even over all s offsets. Count how many improvements this
would require.

## 12:02 UTC · Required improvements over plane refresh

[visible_large](../lean/oblique/StapleNecessary.lean) combines
the small-coefficient estimate with s^d ≤ 2^(d s) ≤ 2^(L.B)
eventually. Under the Tables, alignment and positive reference
hypotheses, 1 ≤ s^d u(s) forces |β| > 1/64000 at every
sufficiently fine cutoff satisfying that lower bound.

There, [refresh_sum](../lean/oblique/StapleDeficit.lean)
gives s c ≤ 1/2 for the fraction c from plane refresh.
Let J consist of offsets where the event comparison gives
a loss strictly greater than c. Every selected loss is at
most 1/16, so their sum is at most |J|/16 + 1/2.
[necessary](../lean/oblique/StapleNecessary.lean) proves that
any successful Sequence requires, on arbitrarily fine cutoffs,

    1−1/(16 k²) < 1−c,
    |J| + 8 ≥ 16 (d+1) log s.

Each offset in J must also give its actual event comparison.
Thus the known two explicit estimates alone miss both targets
even after weakening the five-plane condition. This limits
the use of those estimates. The optimal conditional losses
and necessity of the sufficient criterion for a gap are unknown.
Logs StapleDeficit.8u_0hmlh and StapleNecessary.2xh75ngv.
An earlier draft in StapleNecessary.hb6tauk4 used a missing
filter lemma.

## 12:03 UTC · Cumulative verification

Last scientific commit 6919876fc0b692d06f7997a60205b83c2938f57d
on origin/astra/mass-gap-mini. The verified index tree
49a880854aaf3f5819b3294f36f83b0e2bbc3713 equals the commit tree.
The check covered 1138 oblique and 52 heat sources. Across
the four new batches, compiled all 47 new modules individually
and together in dependency order, compared their axiom reports,
replayed each batch with LeanChecker and imported all 47 together
with 107 signature checks. The 3454 reports including existing
ones use only propext, Classical.choice and Quot.sound. No warnings
or sorryAx in passing logs. The earlier 1143 sources matched prior
batch sources with existing build and replay records. I did not
rebuild those batches from scratch, run unrelated repository
suites, or obtain external review. No claim of campaign closure.

Local reproducibility records under /tmp/ym4d-staple.ORFnwJ
include check_deficit.py, log/import-all-deficit.log and
log/suite-tree-49a880854aaf3f5819b3294f36f83b0e2bbc3713.txt,
the last with SHA-256
bdef60d43606a44d74473205306a44795312fe8be1db3b681c5ea3d7881950de.
The scratch scripts and machine logs are local. From the
repository Lean environment the new entry points to import are
StapleNecessary and StapleCycleLoss. The source files contain
the axiom checks.

## Next decision

Can the first row be proved directly by bounding disagreement
for every cut in the joint distribution of the two opposed
time planes and the single intervening plane? With no shared
plane, the optimal constant answer misses the less probable
side of the cut. The required lower bound on the error of
**every** intervening-plane answer is that smaller probability
divided by one fixed k. A bound restricted to balanced cuts
would leave rare events uncontrolled. The analogous conditional
estimate given time zero is needed only on enough return offsets
to meet the sum at 11:58 UTC. The periodic example at 11:39 UTC
is a reason to retain this second estimate. A proof of either
comparison would still need a positive visible match and the
continuum inputs on the same theory. No generalization from
the SU(2) test to all the required groups is established.
