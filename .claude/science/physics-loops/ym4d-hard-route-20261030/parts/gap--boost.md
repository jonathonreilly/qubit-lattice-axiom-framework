lead: OpenAI/GPT-6/configured boost-20261231
lease_until: 2027-01-01T00:54Z

# From spatial charges to the energy projection

## State of attack

Started 31 December 2026 at 23:40 UTC. The branch astra/mass-gap-mini
and its local origin agreed at b04bb7cf5a94cccf02db7844069e923df9feabf6.
No user deadline. Research on [clause G](../library/cmtev-contract-r8.md#01-done-the-clay-contract).
The Yang–Mills problem remains open.

The current endpoint is
[spectral_of_two_readings](../lean/oblique/ChargeEndpoint.lean).
It returns a spectral gap on the entire energy-momentum measure
**conditionally**. For the same physical block and exponent D ≥ 6,
the new [Wilson test](../lean/oblique/ChargePower.lean) allows
power 10 and a fixed positive prefactor. At D ≥ 7, power 9
suffices. See the 00:52 entry for the general exponent and the
order of limits. No successful physical sequence is established.

The main locality result is [local_corner](../lean/oblique/ChargeLocal.lean).
For the fixture's Poincaré representation and energy-momentum measure
let P_v project through energy v. For M > 0 and 0 ≤ b ≤ M/1024,
assume the bounded operator Q has a dense set of vacuum images satisfying
[LocalPair](../lean/oblique/ChargeOrders.lean). Then

    P_M Q Ω = 0   implies   P_(M/1024) Q P_b = 0.

The [application](../lean/oblique/ChargeRestricted.lean) matches
only the vacuum columns of translation charges to the curls.
The local implementation still acts on the full space.

At e9ad2672eb71bc73f8350527900c7dffcca9f906, 75 new modules passed
Lean 4.33.1 and combined proof replay. The [verification record](#verification-and-reproduction)
gives scope and local log paths.

## Obligations

- Lean proves the threshold in [Axis](../lean/heat/StressCharge.lean)
  assuming local implementation, with the rescaling in restrictedAxis.
- Lean constructs the heat and proves the UV and Rotation bounds
  from polynomial growth, equal vacuum norms, the weak rotation
  identity and [LocalEstimate](../lean/oblique/ChargeCompare.lean).
- Open. Construct the HermitianScalarTheory representation, its
  energy-momentum measure, unique vacuum and a vector outside the
  vacuum line. Realize the [corners](../lean/oblique/ChargePoint.lean),
  polynomial growth, [isotropy](../lean/oblique/ChargeThermal.lean),
  LocalEstimate, [rotation](../lean/oblique/ChargeTorque.lean)
  and [translation charges](../lean/oblique/ChargeRestricted.lean)
  in that theory.
- Open. Match the [continuum shell](../lean/heat/FaceRay.lean) to
  the same theory through the stated curl identity. Supply its
  momentum and probe, match a common Wilson block on the
  [short grids](../lean/oblique/WilsonShearLocalTest.lean), establish
  [alignment](../lean/oblique/WilsonShearNear.lean) and prove TwoReadings.
  The old [Thin](../lean/oblique/WilsonShearSingle.lean) condition
  is another sufficient test.
- Open. Prove E, F, S and G together for each required group. Even for
  SU(2) the hypotheses of the spectral theorem here are uninstantiated.

## 23:43 UTC · Decision and prior work

The [shear log](gap--shear.md#remaining-decisions) leaves the passage
to all states open. The axial threshold implication is an input in
[the heat argument](../library/heat-stress-charge.md#3-a-finite-criterion).
This is beyond the one-field construction and the original CA Theorem 0
as described in [the port map](../library/port-map.md#0-four-facts-that-shape-the-map).
The Lean fixture does have a Poincaré representation and a projection
valued measure in Reconstruction.MinkowskiSpace.WightmanTheoriesOfOneHermitianScalarField.
I will work directly with those definitions.

[AT.1](../ym4d-fresh-attack-b-astra63/build.md#L4125) uses a first
moment and the vacuum curl threshold. The [rotation proof](../library/plan-2533-H-astra63.md#L327)
uses a wave equation to propagate a commutator support exclusion.
I want to test a different sufficient hypothesis. Take the vanishing
corner on the **full** space. Try to control a growing translation
charge against low energy vectors by smearing in time and use only
one spatial direction. This changes the domain required of the
[preparation bound](../ym4d-fresh-attack-b-astra63/build.md#L3947).
A bound on a curl cyclic subspace alone would leave a gap here.

First prove the kinematic step. For a spatially invariant vector, take
a small boost and a spatial displacement chosen so its boosted time
component equals a fixed t. Compare the matrix element before and
after this displacement and let the boost go to zero. Test against
the actual energy projections. No assumption of a gap, isolated
particle, joint spectral density or nonzero momentum eigenvector.

Search covered local Lean sources, the fixture, FINISH, open-core,
l17c, open-registry and the notes above. The [Jaffe–Witten statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
p. 6 fixes the spectral target. A search on local charges and time
smearing also found [hep-th/0301111](https://arxiv.org/abs/hep-th/0301111).
Context only. No theorem imported from the search. No open PR inventory,
main or ai/execution in the mirror. The methodology blobs were missing
here. Used the local methodology snapshot at 72bfea1c6181f50f7460b160146fe87e6921645e
for research procedure and the existing part format. No lab scripts
available in this checkout. No change to shared registries or standing.

## 23:48 UTC · The energy projection

[ChargeBoost](../lean/oblique/ChargeBoost.lean),
[ChargeProject](../lean/oblique/ChargeProject.lean) and
[ChargeInterval](../lean/oblique/ChargeInterval.lean) passed Lean 4.33.1,
with the sa-ym4-lean-3932084a fixture and Mathlib. The 12 axiom
reports used only propext, Classical.choice and Quot.sound. Logs
in /tmp/ym4d-charge.WBFPRX/log with final suffixes nma2_0qq,
umulbkyz and i5coyjra. Initial drafts failed on a missing explicit
translation, filter syntax and conversions of indicator functions
and the identity operator. Fixed before commit.

For any of the fixture's HermitianScalarTheory representations, let
S and T denote translations along the first space axis and in time.
If S(x)ψ = ψ for all x, then the boost B(b)ψ is fixed by
T(t) S(cosh(b)x) with x = t/sinh(b) and b positive. Hence

    ‖T(t)ψ − ψ‖ ≤ 2 ‖B(b)ψ − ψ‖.

The right side tends to zero. This uses neither an invariant band under
boosts nor continuity at a varying vector. With any energy-momentum
measure satisfying the fixture's IsEnergyMomentumMeasure, take t = 1/u.
The time phase differs from one throughout 0 < p₀ < u. Thus the only
spatially invariant vector in that projection is zero. If there is time
motion, the cone and the countable union of finite positive bands give
a nonzero finite band. No use of stress dynamics so far.

Next test the derivative of a time-smeared charge on low energy inputs.
A direct derivative of the translation orbit may be unbounded. Instead
truncate the norm of its spectral multiplier before taking a limit.
The plan is to use this to estimate the off-diagonal charge from
a higher time derivative and the separation between two energy sets.

## 23:53 UTC · Time smearing and the spatial generator

[Speed](../lean/oblique/ChargeSpeed.lean) and [Fast](../lean/oblique/ChargeFast.lean)
use the actual scalar measures of the fixture's projections. The coordinate
p₀ is the energy. For t nonzero the square of the speed
‖T(t)x−x‖/|t| integrates the squared rate |exp(itp₀)−1|/|t|.
The rate is bounded by |p₀|. For x above a, clip the squared rate at
a². Its integral tends to a²‖x‖² by dominated convergence. This
gives a lower bound even when x has unbounded energy support.

[Transfer](../lean/oblique/ChargeTransfer.lean) proves the estimate

    (a−b) ‖Q‖ ≤ ‖D‖

if Q acts from energies ≤b to energies >a, 0≤b<a, and
D is the strong derivative at zero of T(t)Q−QT(t).
Apply the preceding lower bound to Qx and the upper bound to x,
then take the operator norm. [Filter](../lean/oblique/ChargeFilter.lean)
proves for k successive such derivatives, without the input or output
restriction on Q, with P_u projecting through u,

    (a−b)^k ‖(1−P_a) Q P_b‖ ≤ 2 ‖D_k‖.

[Tail](../lean/oblique/ChargeTail.lean) and [Action](../lean/oblique/ChargeAction.lean)
apply it to Q = Q_n, a sequence of charges, each defined on bounded
energy inputs via a bounded extension. At fixed a,b suppose
P_a Q_n P_b = 0 and ‖D_{k,n}‖ tends to zero at some fixed finite order k.
Then Q_n x tends to zero for every input through b including the vacuum.

The new premise Action.ward is weak implementation of a spatial
translation on a family of bounded observables with dense vacuum images.
For x in the open positive band below b and every shifted observable A_s,
the derivative of ⟨x,A_s Ω⟩ is the limit of

    i (⟨Q_n x,A_s Ω⟩ − ⟨x,A_s Q_n Ω⟩).

Both terms vanish. Constancy on all translates and density force spatial
invariance and hence the projection of (0,b) is zero. This proves
exclude_band under those conditions. Bounded observables with that
identity are extra input. The unbounded fields of the fixture alone
do not supply them in this argument. Translation charges would use
a first spatial moment of a curl and increasingly long compact time
smears within a causal radius. The terminal derivative and Ward
identity still need proofs for the physical charges.

All six modules compiled separately without warnings. The 21 selected
axiom reports used the same three axioms. Final log suffixes in order
4eudfui5, cb1hm14o, v_1wxzos, xxj4cusi, 2n9b0ryh and x4gsikpa.
Fixed a namespace, real-to-complex coercions and a set-membership
conversion in failed builds. No independent provider check.

## 23:58 UTC · Derivative estimates from finite time windows

In the previous step the last derivative still needed a bound. It can
now be derived from growth of the original charge. Use one width r = n+1
and an operator B on the Hilbert space, for example a fixed time smear
with a bounded energy input projection. Write τ_t B = T(t) B T(−t).
[Orbit](../lean/oblique/ChargeOrbit.lean) constructs the integral on
each vector, normalized in ChargeAverage to give M on [0,r]. Strong continuity
suffices. [Boundary](../lean/oblique/ChargeBoundary.lean) proves that
the derivative at t=0 of T(t) M(B) − M(B) T(t) is

    δB = (τ_r B − B) / r.

The two endpoint intervals contribute a norm at most 2 |t| ‖B‖
before division by r. This justifies the derivative on the moving
input T(t)x. [Average](../lean/oblique/ChargeAverage.lean) proves
that k averages have kth derivative δ^k B, bounded by
(2/r)^k ‖B‖. [Preserve](../lean/oblique/ChargePreserve.lean) keeps
any constant real-linear reading of two columns on [0,kr],
including both orders in the commutator.

[Window](../lean/oblique/ChargeWardWindow.lean) gives spectral exclusion
from a charge B_n with norm o(r^k), a translation identity throughout
[0,kr] for each fixed test and all sufficiently large n, and the
vanishing low corner. A bound C r^4 permits k=5. This power is
motivated by a first spatial moment in three dimensions. Establishing
it for actual bounded-input representatives is still open.
The window statement has an exact finite identity on an expanding
interval. The earlier weak limit is another sufficient hypothesis.

The five Lean runs passed, 20 reports with the same axiom set. Log
suffixes 1dac4ame, n5xmonah, kjdf3xrv, ru8ywkjo, z5n1_cgp.
Failed drafts exposed real versus complex scalar actions, an integral
rewrite mismatch and a limit lemma name. Cleaned up a linter warning.

## 1 January 2027 · 00:04 UTC · Physical energy supports

[Point](../lean/oblique/ChargePoint.lean) takes three compatible
families of bounded two-sided compressions F_i(v) to energies through
v. Suppose each finite-window charge at input b has, at every output
cutoff a > b, an integral representation in translated fields F_i(a).
The same integrable profiles must work for every such a. If
N(a) = max_i ‖F_i(a)‖ = 0 then the compressed charge is zero.
The preceding exclusion gives zero projection on (0,b) for all
0 < b < a. Exhaust with b = a − 1/(n+1) to get (0,a) itself.
A possible atom at a is untouched. This uses full-space compressions.

[Support](../lean/oblique/ChargeSupport.lean) takes the union over all
vectors of the supports of their energy laws, the pushforwards under p₀.
It misses (0,a) iff the projection is zero there.
[Vacuum](../lean/oblique/ChargeVacuum.lean) proves that a time-fixed
vector has spectral measure supported at the cone vertex and hence
is fixed by all translations. With vacuum uniqueness, any vector outside
the vacuum line gives time motion and therefore some positive energy.

[Heat](../lean/oblique/ChargeHeat.lean) assumes a common finite limit Q(t)
for each component's vacuum heat with output cutoff going to infinity.
This includes isotropy in the normalization. Positivity, monotonicity
and ‖F_i(u)Ω‖² ≤ exp(1) Q(1/u) now follow by integration and compression.
[Axis](../lean/oblique/ChargeAxis.lean) constructs the numerical axis,
proves the equivalence to the PVM gap, and gets exclusion all the way
to 1/(2 R_j) at a successful charge test. [Wilson](../lean/oblique/ChargeWilson.lean)
combines it with the previous Wilson Thin or Single implication. This
does not prove Thin, matching of the observables, or realization of
the continuum data. In particular Rotation still has to be supplied.

Lean runs in order azyszmns, f6bfujdy, 6_om6rpr, 88o1vu_h, wq1n6r4l,
h_c4ca98 passed with 22 axiom reports, no additions to the axiom set.
Drafts needed an explicit negated equality and a measurable function
in lambda form. Next derive the numerical estimates, tracking which
hypotheses are needed on the full physical space.

## 00:11 UTC · Rotation on actual compressed operators

[Layer](../lean/oblique/ChargeLayer.lean) and [Pair](../lean/oblique/ChargePair.lean)
control the two orders in a weak commutator. Use coherent cutoffs of a
charge A and curl B. Compare the pair at cutoffs v ≥ u > b, with external
vectors projected through b, after k averages of A of width r. The
difference pairs the part of the averaged charge above u against B(v).
The norm cost per unit input pair is at most

    2 (2/(r(u−b)))^k ‖A(v)‖ ‖B(v)‖.

[Scales](../lean/oblique/ChargeScales.lean) and [Sum](../lean/oblique/ChargeSum.lean)
take a = (1+2^(−i))/(2 R_j), b the next cutoff, r = 8·4^i R_j,
u = 2^n a, v = 2u and k = 2D+24. With a bound
N(v) ≤ V (1+R_j v)^D the separation and the product of the two powers
of the weight cost at most 3^(2D) 4^(−12i) 2^(−n). The sum is
uniform in the final cutoff. [Torque](../lean/oblique/ChargeTorque.lean)
assumes an actual weak rotation law at the point with smeared charge
of L¹ cost C r^5 before the time averages. Passing the two orders
to that limit and testing all vector pairs gives

    N(b) ≤ 2 C r^5 (N(a)^2 + 4·3^(2D) V² 4^(−12i)).

[Budget](../lean/oblique/ChargeBudget.lean) rescales this to Rotation.
[Prepare](../lean/oblique/ChargePrepare.lean) and
[Envelope](../lean/oblique/ChargeEnvelope.lean) use a full-space
version of AP.5 on whole envelopes and the short-time bound to construct
the least coefficient V. [Dynamics](../lean/oblique/ChargeDynamics.lean)
proves spectral_of_dynamics. The physical inputs still include a weak
rotation identity, preparation on the full space, finite-window
translation charges, a common heat limit, the UV estimate, nontriviality
and vacuum uniqueness, the Grids, alignment, curl identification and
Thin. None of this verifies those inputs for Yang–Mills.

All nine new runs passed with 30 reports. Log suffixes in order
8sjfhoda, lc6k5uyi, bc5n2om5, juxenznm, llqqihk4, 2cwygvqp,
y5ioznhe, mj393af_ and 81vv7ndb. Failed drafts needed an integral
rewrite direction, notation unfolding, explicit factors in the
geometric induction, explicit comparison by equalities, a real-division
identity and inclusion of parameters in the final implication.

## Next test · Locality on a hyperbola

The full-space AP.5 remains a stronger premise than the proof in the
notes. To try to remove it, suppose a local observable X creates only
energies ≥ M from the vacuum. Let A be a second local observable,
ψ have energy ≤ e. Write f for ⟨ψ,X(t,x)AΩ⟩, g for ⟨ψ,A X(t,x)Ω⟩.
On the hyperbola t = s(z−1/z)/2, x = s(z+1/z)/2 in one space
direction, the real seams in 1/8 ≤ |z| ≤ 8 are spacelike with margin
≥ s/8. For large s, locality should glue the two orders on this annulus.
The lower half has possible growth from the bra. The upper half
has decay from the vacuum gap. At z = −i the lower order reads an
imaginary-time matrix element at zero spatial displacement. Try a
holomorphic exponential weight with modes 1 and 2 to force decay at
this point for e small compared with M. Then a Laplace support argument
would be needed. This is a proposal, pending tests.

## 00:19 UTC · The annulus and signed moments

The analytic test worked. [Weight](../lean/oblique/ChargeWeight.lean)
uses the explicit Laurent polynomial

    w(z) = 3/2 − i(z−1/z)/2 − (z²+z⁻²)/40.

Write y = Im z / |z|. On both |z| = 8 and |z| = 1/8,

    Re w = 3/2 + 65 y/16 − (4097/2560)(1−2 y²).

Then Re w ≤ 8 y for y ≥ 0 and Re w ≤ y/2 for y ≤ 0.
At −i it equals 11/20. [Annulus](../lean/oblique/ChargeAnnulus.lean)
applies maximum modulus to the joined function times exp(8 n w).
Upper and lower bounds K exp(−64 n y) and K exp(−4 n y)
on the corresponding semicircles give K exp(−4.4 n) at −i.
[Glue](../lean/oblique/ChargeGlue.lean) proves gluing on agreement
at the real seams when each order is differentiable up to the seam
on the slightly larger open annulus with radii 1/9 and 9.

The [Laplace test](../lean/oblique/ChargeLaplace.lean) is for complex
matrix elements. If for each y in a dense set, eventually in n,

    |⟨x, exp(−ntH) y⟩| ≤ K_y 16^(−n),

then P_b x = 0 for t > 0 and tb ≤ 1/2. The point is that both
the constant and the starting time can depend on y. No claim
about the sign or variation of the off-diagonal measure is needed.
Start with p₀ = exp(−tH) and iterate p ↦ 3p²−2p³. It preserves [0,1]
and [1/2,1]. A bound c 16^(−n) on moments of a multiplier times
exp(−ntH) costs a factor 1/16 after multiplying by p₀, by shifting n.
At each iteration a cost r becomes at most 3r²+2r³ ≤ r/2. See
[Cubic](../lean/oblique/ChargeCubic.lean),
[Moments](../lean/oblique/ChargeMoments.lean) and
[Damp](../lean/oblique/ChargeDamp.lean). Thus the filtered matrix
elements tend to zero on the dense set. Each filter is a contraction,
and its distance from the identity on P_b is at most 1/2 by
[Retain](../lean/oblique/ChargeRetain.lean). Approximating P_b x
from the dense set now proves the claim.

[Separation](../lean/oblique/ChargeSeparation.lean) combines these
results. [Hyperbola](../lean/oblique/ChargeHyperbola.lean) computes
the multiplier norm. At the annulus boundaries its exponent is
−s y times a number between p₀/8 and 8p₀ on the cone. Thus
s = 512 n/M suggests input and output ≤ M/1024. Next bind the
joined functions to translations of actual charge columns.

All ten Lean runs passed with 35 reports, in order royx57i6,
qf1dltk4, t7jsvmm7, 4vh4nbhd, r_5b76m5, m1sgnyw6, 8xko4n96,
b63pie62, elfsm8se, 9ar26w7r. Drafts needed explicit subset and
function equalities, namespace qualification, unfolding the
spatial norm and correcting a negative factor. No new axioms.

## 00:24 UTC · From the curl subspace to all energies

[Tube](../lean/oblique/ChargeTube.lean),
[Real](../lean/oblique/ChargeReal.lean) and
[Orders](../lean/oblique/ChargeOrders.lean) construct both orders
using the energy-momentum measure. Fix a bounded extension Q of a
symmetric charge on inputs through b, a bounded local operator A,
and x with P_b x = x. With U(z) the hyperbolic translation and
s = 512 n/M, take

    f(z) = ⟨x, P_b exp(−sH) U(z) Q* U(−z) AΩ⟩,
    g(z) = ⟨x, exp(−sH) P_b A U(z) QΩ⟩.

The first product through U(z) is a single bounded multiplier.
At −i it reduces to P_b. Hence f(−i) = ⟨Qx,exp(−sH)AΩ⟩.
On the real seams the spacelike margin is at least s/9. There the
two orders agree eventually by LocalPair, an explicit projected
commutation identity. The upper bound on g uses P_M QΩ = 0,
and the lower half bound on f uses b ≤ M/1024. These are consequences
of the spectral integrals. The estimates need no uniform operator
bound over the sequence of Q's.

In [Local](../lean/oblique/ChargeLocal.lean), LocalColumn requires
density of such AΩ and differentiability of the explicit formulas
on each half including the real seams. Under these conditions Lean
proves P_(M/1024) Q P_b = 0. [Restricted](../lean/oblique/ChargeRestricted.lean)
therefore only requires the vacuum columns of the translation charges
to be smears of the curls. One may use field corners on the curl
space extended by zero, if the subspace reduces translations and the
physical identifications and hypotheses hold. Its numerical axis
multiplies energies by 512 to use the existing v/2 interface and then
undoes this change of units. The physical gap is on the original E.

[Criterion](../lean/oblique/ChargeCriterion.lean) proves
spectral_of_vacuum_charges. This removes the full-space preparation
requirement at the price of locality and regularity. A successful
scale j gives an empty open band through 1/(2048 R_j). The underlying
preparation estimate even on the restricted space, the remaining
hypotheses on local fields and the lattice and continuum data are open.
Next test whether the separate differentiability hypothesis can be
derived from an ordinary energy domain condition.

All six builds passed, 22 reports in ve5n42ry, v5qcndkz, 735qi5ef,
w2eo_x55, tuxw8_f3, 15n1slkd. Corrected an unfolding, absolute value
syntax, an inverse rewrite and the adjoint orientation in failed drafts.

## 00:27 UTC · Repair to the module paths

The combined source inventory failed before batch compilation. Two
different files had the module name ChargeWindow. Kept the old
[heat module](../lean/heat/ChargeWindow.lean) unchanged and renamed my
time-window module ChargeWardWindow. Fixed the import in ChargePoint
and moved the stale new object out of the build path. All 29 affected
modules rebuilt in dependency order without warnings. See
/tmp/ym4d-charge.WBFPRX/log/rename.log for the replacement receipts.
Added an explicit unique-name assertion to the verification script.

## 00:33 UTC · Regularity removed from the transfer theorem

A stronger result supersedes the earlier LocalColumn premise.
[Limits](../lean/oblique/ChargeLimits.lean),
[Derivative](../lean/oblique/ChargeDerivative.lean) and
[Moving](../lean/oblique/ChargeMoving.lean) take strong derivatives
for spectral multipliers with bounded difference quotients. For the
hyperbolic phase the exponent's difference quotient has norm at most
82 s |p₀|, from the two reciprocals in the wide annulus.
[Phase](../lean/oblique/ChargePhase.lean),
[Dressed](../lean/oblique/ChargeDressed.lean) and
[Domain](../lean/oblique/ChargeDomain.lean) give differentiability
on each half for vectors with a resolvent factor 1/(1+|p₀|).
The low bra multiplier already has a finite energy cutoff.

That domain condition can itself be removed. In
[Approx](../lean/oblique/ChargeApprox.lean) and
[Regular](../lean/oblique/ChargeRegular.lean), replace each vacuum
image separately by its spectral projection through energy r.
The projections converge strongly and both matrix elements
converge uniformly on their respective halves. They are thus
continuous up to the seam and analytic in the interior. Locality
is applied **after** these limits. There is no requirement that
spectrally truncated operators be local.

[Rectangle](../lean/oblique/ChargeRectangle.lean) and
[Morera](../lean/oblique/ChargeMorera.lean) split any crossing
rectangle at the real axis. The common edges cancel, so the
continuous joined function is holomorphic on the wide annulus.
Revised [Local](../lean/oblique/ChargeLocal.lean) now requires only
the density of AΩ with the explicit real LocalPair identity and a
nonnegative input cutoff. For this step alone, Q and A are bounded
operators, and the only additional spectral input is P_M QΩ = 0.
The application to the mass gap still needs the implementing charges
and the earlier physical data.

Ten new modules passed with 26 reports. Final suffixes in order
Limits ws1kclr4, Derivative wzn1q7mb, Moving fcqlohj4, Phase gbd_g8vs,
Dressed dfm0i5n0, Domain mprmj9gx, Approx nf77fbez, Regular facbgzg3,
Rectangle 8yleejbj and Morera 6p6rs_h5. Rebuilt Local 4r3hanrn,
Restricted g0vpkbw9 and Criterion m70fsou_. Initial drafts needed an
instance equality, an intermediate algebraic equality and more explicit
membership and indicator arguments.

## 00:36 UTC · Joint verification and controls

At 3291bce6b83d0d5afb4f0eb717e78d975fe14e75 all 55 new sources
matched the individual build records. Lean imported them together
and checked 188 names. A combined build in dependency order against
ShearBatch agreed on all 188 axiom reports. LeanChecker replayed
the new combined module from imports. Its source SHA-256 is
8536eba5097d5b774eb26175cb7908838dd8c720300c826e0101ccd1662eee49
and the object SHA-256 is
8324e8a5e1a0d3bf839fac10a7e27cb9461d287f749298e1d916fca405760dbd.
The scoped suite covers 52 heat and 811 oblique sources. The unchanged
808 matched their earlier batch sources, manifests and saved build
and replay records. Used those records without recompiling them.
The 2,566 reports used only propext, Classical.choice and Quot.sound.
No whole-monorepo build or independent provider review. The combined
replay checks the proofs with the same kernel.

Local files in /tmp/ym4d-charge.WBFPRX include verify.py,
log/suite-1798763599013.log, out/ChargeBatch.log,
log/replay-ChargeBatch.log and log/import-all.log.

For a separate arithmetic control, parametrize z as
r(1−t² ± 2it)/(1+t²), with t ≥ 0, r = 8 or 1/8. Put
T = (z−1/z)/2, X = (z+1/z)/2, q = ±1 the endpoints of
the cone ratio. For c = 512 above and c = 1/2 below, expand

    (1+t²)² (c Im(T−qX) − 8 Re w(z)).

In each case the polynomial is reciprocal of degree four.
Its degree-four Bernstein coefficients on [0,1] are all at least
257/320. Reciprocity covers the rest. This tests the boundary
constants by a different calculation. At r = 8, t = 1, q = −1 on
the lower arc, replacing c by 1 makes the expression negative.
Thus doubling the low cutoff at fixed time fails this estimate
with the favorable damping discarded. Optimality is unknown.

Also checked the elementary limitation of vacuum information alone.
In three coordinates of energies 0, b and 2M, for 0 < b < M/1024,
swap the first and last coordinates and fix the middle one. The
vacuum condition holds while the middle vector survives. This
linear algebra example has no relativistic locality hypothesis.
The controls are separate from the Lean proof. See controls.py and
log/controls2.log in the same local directory. The first attempt
in log/controls.log tested reciprocity in the wrong basis. Corrected
it by conversion to the power basis.

Next examine whether the preparation hypothesis in Dynamics can be
derived directly from the local estimate AP.1 and the polynomial
growth of the point corners, with all constants uniform in scale.

## 00:42 UTC · Preparation from a single class of local tests

The following proves the estimate used from AP.2 under a version
of [AP.1](../ym4d-fresh-attack-b-astra63/build.md#L3884).
Assume polynomial growth N(v) ≤ V(1+v)^D for v positive. At energy
u > 0 take k = D+2 successive uniform averages of one component on
the time interval [0,1/(16ku)]. Work with a unit ball input x
through u. For every v ≥ u the projected output at v is the average
of F_i(v) on x. [Pulse](../lean/oblique/ChargePulse.lean) chooses

    A = 2 (32k)^k 4^D,     L = 2·2^D + 8A.

For any j, if ‖F_i(v)‖ ≤ V_j (1+R_j v)^D, write B = V_j (1+R_j u)^D.
The [cutoff increments](../lean/oblique/ChargeSlice.lean) from
2·2^n u to 4·2^n u have norm at most AB/4^n, by the time
commutator estimate. The starting bound is 2^D B. Thus the
[output](../lean/oblique/ChargeOutput.lean) w exists in H and satisfies

    ‖w‖ ≤ LB,     ‖T(t)w−w‖ ≤ LBu |t|.

For [the vacuum](../lean/oblique/ChargeResponse.lean) use the layer
of rank-one operators y ↦ ⟨Ω,y⟩ F_i(v)Ω. This retains the vacuum
bound all the way through the same sum. Denote that output by z.

[RetainBand](../lean/oblique/ChargeRetainBand.lean) controls the error
of the average at cutoff u by N(u)/8. When the optimal coefficient
S at scale j is positive, [Select](../lean/oblique/ChargeSelect.lean)
picks u, i and x giving S(1+R_j u)^D ≤ 8‖w‖. In particular the
relative time variation is bounded by 8Lu |t|. No norm attainment
is assumed. For these pulses the remaining LocalEstimate asks that
for such bounded relative variation, ‖w‖ ≤ C‖z‖ uniformly in u.
[Compare](../lean/oblique/ChargeCompare.lean) gives Prepared with
constant (8CL)², including zero vacuum bounds.

LocalEstimate is open. Applying the written AP.1 directly to a
point in space with only finite time differentiability would require
a smooth local approximation argument on the same word space.
The result above includes construction of the two output vectors
from finite corners. It assumes no actual point operator in H.

The seven Lean runs passed with 23 axiom reports using the same
three standard axioms. Log suffixes in order mlhlle_9, xnesd_io,
nfhtfvrc, mfdargiv, c4o1bi6s, w58ffiut and s8487wa1. Initial
drafts needed an explicit division equality, nonnegativity in two
estimates, cleanup of unused binders and parentheses on a power.

## 00:46 UTC · Existence of the vacuum heat from point growth

[HeatStep](../lean/oblique/ChargeHeatStep.lean) proves that passing
from a cutoff a to b ≥ a adds between zero and
exp(−ta) ‖F_i(b)Ω‖² to the finite heat integral.
[HeatPrice](../lean/oblique/ChargeHeatPrice.lean) and
[HeatSeries](../lean/oblique/ChargeHeatSeries.lean) take k = 2D+1,
cutoffs a_n = 2·2^n k/t and B = V²(1+4k)^(2D), for the initial
polynomial bound V(1+v)^D. With 0 < t ≤ 1, the heat multiplied
by t^(2D) is at most B initially and each increment is at most
B/2^n. Thus the bound at every finite cutoff is 3B.
For t > 1 compare with the heat at time one.

[Isotropy](../lean/oblique/ChargeIsotropy.lean) identifies the three
heat functions if the three vacuum norms are equal at each positive
energy cutoff. Strong convergence as the cutoff decreases to zero
retains a possible atom there. [Thermal](../lean/oblique/ChargeThermal.lean)
constructs the common finite heat by a monotone limit, with the UV
bound. [Polynomial](../lean/oblique/ChargePolynomial.lean) proves
spectral_of_point_corners without an input heat function or separate
UV estimate. This still needs polynomial corners, isotropy,
LocalEstimate, the weak rotation and local translation implementations,
the physical identification with the Euclidean curl, a unique vacuum
and nontrivial excitation, Grids, alignment and Thin.

All six modules passed with 19 reports using the same three axioms.
Log suffixes x632ijmb, _x37kct4, 79hlth5i, fnyagsm_, x32dpamp
and dzd8zuup. Corrected a spectral product direction, two set
membership conversions, a filter expression and linter warnings.

## 00:52 UTC · A weaker decay test for the same two Wilson pairs

At a6579c2898d54ab17679dde5322363082d174897 the combined build,
LeanChecker replay and joint imports passed for 68 new modules and
230 names. The 876 covered files included 808 prior sources verified
against their saved records. The 2,608 reports had the same axiom set.
Local log /tmp/ym4d-charge.WBFPRX/log/suite-pulse-1798764412228.log.

The previous [Thin](../lean/oblique/WilsonShearSingle.lean) test uses
power 11 with constant one. The new [TwoReadings](../lean/oblique/ChargePower.lean)
condition allows a fixed C > 0. Choose integers q ≥ 1 and D ≥ q+5.
Write G_n for lag on the same block X and mesh L at refinement n,
R_j = 2^j and H_j = R_j^8 R_(⌊j/q⌋)^2. Require for arbitrarily large
j ≥ 1, each with arbitrarily large n,

    H_j G_n(1+2^j) ≤ C G_n(1).

The weight is R_j^10 for q = 1, at most R_j^9 for q = 2, and within
a factor four of R_j^(8+2/q) in general. [Rate](../lean/oblique/ChargeRate.lean)
also proves that the weight R_j^8 ρ^j works for any fixed ρ > 1,
choosing q with 4 ≤ ρ^q. All the analytic inputs must hold at a
sufficient degree for this choice. The constants may depend on the
chosen degree. This gives no uniform conclusion as ρ decreases to one.

**Proof.** Write V_j = V(8R_j). [Decay](../lean/oblique/ChargeDecay.lean)
keeps the actual power in the old part of the majorant recurrence W.
The earlier sixth-power shell estimate bounds all fresh contributions
from j+4 onward. For every m ≥ 0 and K = 2^10 · 128 · 8^6 · 16²,

    W(j+4+m) ≤ max(W(j+4)/4^(qm), K R_j^8 V_j 4^m).

Suppose H_j V_j ≤ B along an unbounded subsequence. First apply
this bound from one fixed successful index i. Divide by R_j² at
any later j. The first term goes to zero and the second is bounded
by KB/R_i². By choosing i first, W(j+4)/R_j² tends to zero on
the full sequence. This is the extra gain used at equality of powers.

[Delay](../lean/oblique/ChargeDelay.lean) and
[Bootstrap](../lean/oblique/ChargeBootstrap.lean) now take a second
successful j and m = ⌊j/q⌋−l. First fix l with KB/4^l ≤ floorW.
The second term is paid. For the first use
R_j² ≤ 4^(q(l+1)) 4^(qm) and take j large. Both terms are then
at most floorW, forcing a gap. This argument does not require
bounded gaps between the successful indices.

The finite Wilson comparison uses the prior signed grid estimates.
The polynomial correction has bounded cost since H_j ≤ R_j^10.
The transfer error is exponentially small. This gives H_j V_j
bounded on the required subsequence. [Endpoint](../lean/oblique/ChargeEndpoint.lean)
concludes SpectralGap E. Its contrapositive lower_of_gapless gives
strict reverse inequalities for every C > 0, eventually in j and
then eventually in n, under the other hypotheses.

**Check at the boundary.** The [control](../lean/oblique/ChargeControl.lean)
uses [WilsonControl](../lean/oblique/WilsonControl.lean). The numerical
shell and charge hypotheses at every D ≥ 5 permit a gapless axis with
V(t) = 1/(3t^8). Then R_j^8 V(1+R_j) ≤ V(1) always, but
R_j^8 ρ^j V(1+R_j) > V(1) eventually for every ρ > 1. Thus the bare
power eight with bounded prefactor cannot suffice from the numerical
hypotheses alone. There is no claim about realization on a Wilson mesh.

Seven Lean builds passed with 24 reports. Suffixes in order Decay
58ahg_kg, Delay 4_m18bsb, Bootstrap d35wuvic, Power 9ed897fn,
Rate 01i5h4uo, Endpoint p2aprna2 and Control qnrs6o1f. Fixed
a redundant simplification, an omitted section parameter and the
occurrence selected for unfolding a power in the first attempts.

**Separate check of the exponent.** At a gapless axis let F = floorW,
U = W(j+4). Choose the least m with 4^(qm) ≥ U/F. Since U > F this
gives m ≥ 1 and 4^m < 4(U/F)^(1/q). The recurrence estimate then
forces K R_j^8 V_j 4^m > F. As 4^⌊j/q⌋ ≥ (R_j²)^(1/q)/4,

    H_j V_j > F/(16K) · (F R_j²/U)^(1/q).

If the left side were bounded along an unbounded subsequence, the
first use of the subsequence above would send U/R_j² to zero.
This checks the choice of delay by a different optimization. It
shares the recurrence estimate with Lean and gives no independent
check of Wilson matching or the full proof.

## Verification and reproduction

1 January 2027, 00:54 UTC. The source revision is
e9ad2672eb71bc73f8350527900c7dffcca9f906 on astra/mass-gap-mini.
Only the part log changes after this point. Of the 883 Lean sources
in the two directories, 52 are in heat and 831 in oblique.
Checked all against the git tree. The 808 unchanged sources matched
the saved batch sources, manifests and earlier verification records.
All 75 new modules compiled individually without warnings, imported
together with 254 name checks, and agreed on their 254 axiom reports
with a joint build. LeanChecker replayed EndpointBatch from imports.
The 2,632 reports including the prior 2,378 list only propext,
Classical.choice and Quot.sound. No sorry, admit or native_decide
in the new proofs. These checks cover the heat and oblique proof
chain. No monorepo build or external review was performed.

Local directory /tmp/ym4d-charge.WBFPRX holds the individual receipts,
endpoint.py, log/suite-endpoint-1798764786175.log, out/EndpointBatch.log,
log/replay-EndpointBatch.log and log/import-all-endpoint.log.
The SHA-256 digests of the combined source and object respectively are

    12c216547c226b743d83363fe28eec86c629e416866f3eac7187ed3828632463
    76d2a9faa9615f5860e9dee4ee3d65d89da7d270c88b3f8c0822e38fa9b96645

To reproduce the individual checks with the sa-ym4-lean-3932084a
fixture and Mathlib, prepend a fresh output directory to LEAN_PATH.
Follow local imports in dependency order over lean/heat and lean/oblique.
For each file f with module basename m, use

    lean -R "$(dirname "$f")" -o "$out/$m.olean" "$f"

The local launcher supplies -j1 and -M 7000. Import ChargeControl
for the latest criterion and the separate exponent control.
The theorem checked in the joint signature log is

    ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint.spectral_of_two_readings

Its conclusion [SpectralGap E](../lean/oblique/ChargeInterval.lean)
includes an empty positive open band and a nonempty larger positive
band. No numerical value for the physical mass has been found.

## Remaining decision

The decisive finite question is a dynamical estimate for a single
matched block. By [the Gram formula](../lean/oblique/WilsonShearProbeGram.lean),
one can target the norm of its conditional prediction, for the same
block, at the two separations. With D = 7 the required norm gain
is a factor bounded by a constant times R_j^(−9/2) on the stated
subsequences. The sign and the Gram identity give no such estimate.
The scale-invariant control explains why a fourth-power gain in norm
alone would leave a gap in this approach. There is also no construction
here of the continuum local fields satisfying the stated inputs.
Neither additional changes of exponent nor replay of these conditional
proofs would establish either missing dynamical fact.
