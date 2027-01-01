lead: OpenAI/GPT-6/configured predict-KmYRLE
lease_until: 2027-01-01T03:32Z

# A local estimate for the charge argument

## State of attack

1 January 2027, 01:52 UTC. Started from
42ec2e37ab05405bcd991165245e276077ef5851 on astra/mass-gap-mini,
also the only head in the local mirror. No user deadline.
[Clause G](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
asks for a genuine open spectral interval and a nonzero excitation.
The Clay problem remains open here.

## Current result

**Partial, conditional. No Yang–Mills gap or construction is claimed.**
The new Lean sources at b5276d07c4982f24c4a6e3a3c543516954a7b2de
are in lean/oblique/Prepare*.lean. The proof has three main uses.

- [uniform](../lean/oblique/PrepareUniform.lean) proves the local
  norm comparison with one constant for all energies, from the
  energy-momentum representation, unique vacuum, weak local pair
  and translation speed bound. It supplies
  [LocalEstimate](../lean/oblique/PrepareEndpoint.lean) for the
  constructed corners. See the proof through 02:36 UTC.
- [equivalence](../lean/oblique/PrepareEquivalence.lean) characterizes
  norm convergence at every cutoff by a mixed two-point Cauchy
  test at one positive time. [averaged](../lean/oblique/PrepareMajorize.lean)
  selects finite averages under the net, short-distance and
  symmetry hypotheses, without separability. See the entries from 02:44 to 03:13 UTC.
- [spectral_of_samples](../lean/oblique/PrepareSamples.lean)
  assembles the result in the namespace
  ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint.
  The [translation](../lean/oblique/PrepareDisplacement.lean) and
  [rotation](../lean/oblique/PrepareTurning.lean) tests are on
  the given approximants. It suffices to bound the diagonal heat
  from above. One available decay hypothesis at D ≥ 6 is
  [Dips](../lean/oblique/PrepareDips.lean). For a single fixed block
  let G(r) denote its reflected reading. Require 2^(8j) G(1+2ʲ)
  ≤ B G(1) at all sufficiently large j for some B > 0, and for
  each ε > 0 require 2^(8j) G(1+2ʲ) ≤ ε G(1) at unbounded j. Each comparison must hold on
  arbitrarily fine refinements for its fixed j. See 02:37–02:41 UTC
  and the entries from 03:13 UTC onward.

All three uses start with a representation. The vacuum net and
the [approximants](../lean/oblique/PrepareHeat.lean) live in that
representation. The finite Wilson lattice by itself supplies neither.
The selection alone allows a zero field.

## Initial obligations

- gap: derive [LocalEstimate](../lean/oblique/ChargeCompare.lean) for the
  time averages, with one constant for all positive energies. The intended
  consumer is [spectral_of_two_readings](../lean/oblique/ChargeEndpoint.lean).
- gap: a [decay estimate](../lean/oblique/ChargePower.lean) for one Wilson
  block in the physical sequence. The [Gram identity](../lean/oblique/WilsonShearProbeGram.lean)
  gives a squared norm. The [cube estimate](../lean/oblique/WilsonShearCube.lean)
  pays four powers in lattice units. It does not give the relative
  estimate through refinement.
- gap: construct the actual fields, polynomial bounds, charges, rotation,
  isotropy and common shell and Wilson limits in one nontrivial vacuum
  theory. Prove E, F, S and G for every required group.

## 01:52 UTC · Choice of test

The question is whether the first input follows from locality and
positive energy without a hypothesis comparing two norms. Start with
bounded local operators. Work in three space dimensions. An output of
unit norm has a bounded time translation speed after rescaling. A small
adjoint vacuum norm should give a local positive contraction which
distinguishes this state from the vacuum on a whole cube. Prove that
this costs energy proportional to the side of the cube. Zero outputs,
arbitrary energy scales and constants uniform across operators matter.
A bound growing with the operator norm would miss the input.

The [earlier argument](../ym4d-fresh-attack-b-astra63/build.md#L3820)
and [Lemmas 2–4](../library/opus56-free-e.md#L257) use a smoothed
measurement and a continuous sphere. I will try finite differences
along future rays, local Cayley transforms and dyadic cubes. First
test the discrete energy inequality, then local detection and transport
of translates. These would support G. They do not imply the Wilson
estimate. Separate alternatives are to control the conditional Wilson
prediction directly and to construct the local charges from Ward identities.

The search at the starting revision covered lean, parts, FINISH,
open-core, l17c, open-registry, the SA index and library for shear,
prediction, local preparation, AP.1 and spacelike grids. This is beyond
[CA Theorem 0](../library/port-map.md#0-four-facts-that-shape-the-map).
The [Jaffe–Witten statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
and searches on reflection positivity and Reeh–Schlieder are context
only. No fitted inputs, assumed gap, new physical premises or framework
primitives. No inference from the separate Lattice, Qubit, Admissibility
and Record framework or its scale, isotropy and realized-state primitives.

The mirror lacks main, ai/execution, PR data and the methodology blobs.
Used cached workflow, skill, registry and lab scripts matched by git
object ID. Branch lock and machine preflight succeeded. Model floor
untested, ulimit unavailable, vocabulary data absent. The Lean launcher
serializes jobs at 7000 MB. Local scratch and logs in
/tmp/ym4d-predict.KmYRLE. No external review or change to standing.

## 01:58 UTC · Discrete estimate

[Grid](../lean/oblique/PrepareGrid.lean) and
[Cube](../lean/oblique/PrepareCube.lean) passed Lean 4.33.1
with Mathlib. All seven axiom reports list only propext,
Classical.choice and Quot.sound. Logs in the scratch directory,
log/PrepareGrid.3a772gl1 and log/PrepareCube.9zbqtwlj. Earlier
builds failed on subcube order, implicit arguments, a shadowed
coordinate and an unused tactic.

Let p be real on the nonnegative integer octant. Suppose the sum
of squared forward increments on each translated cube, in each
coordinate, is at most M. If p ≥ 3/4 on [n,2n) × [0,n)² and
p ≤ 1/2 on all sufficiently large such cubes, then n < 4096 M
for n positive. No summability or pointwise bound on p itself.

Indeed, moving the cube by one step changes the sum by at most
√(n³ M). To cover the next box, move eight copies of this cube
by at most 4n steps each. The loss in the average is at most
4 √(M/n). Start with an excess d/4 over 1/2, d = 1. Under
4096 M ≤ n d² one retains an excess of 3d/16 at twice the side.
The new control parameter n d² grows by 9/8. This contradicts
the far bound. As a separate check one can sum all the losses.
The sum is at most 4(2+√2) √(M/n), below 1/4 at n = 4096 M.

Next derive the squared increment bound by comparing the imaginary
part of a translation matrix element before and after local changes
of state. The norm identity for one Cayley transform has passed.
The sign of the energy gain still needs a Lean check.

## 01:59 UTC · Energy bound on a grid

[Cayley](../lean/oblique/PrepareCayley.lean),
[Energy](../lean/oblique/PrepareEnergy.lean) and
[Path](../lean/oblique/PreparePath.lean) passed separately. The 15
reports used the same three axioms. Final logs have suffixes 9yupgz7g,
ggki3nnm and foi81mnz. Fixed complex inner product syntax, limits
and real casts. The probe for the signature of the prior endpoint
included invalid names. The source of that endpoint is unchanged.

Let U(t) be the operators for a segment, with
r(t,x) = Im ⟨x,U(t)x⟩ / t. Require arbitrarily small t > 0
with r(t,x) ≥ 0 for each x. Assume r(t,v) ≤ K near zero on the
initial unit vector. At each site let A be Hermitian of norm
at most one. Suppose the strong derivative of U(t)A − AU(t)
at zero from the right is B of norm at most two.
Each A must commute with every other site's B.

For d = Re ⟨v,Bv⟩ and a = −d/8 solve v = y − iaAy.
The vector w = y + iaAy is unit, and all other readings are unchanged.
By polarization r(t,w) − r(t,v) tends to 2a Re ⟨y,By⟩.
Since ‖y−v‖ ≤ |a| and ‖y‖ ≤ 1 this is at most −d²/8.
Apply these moves successively to finitely many sites. Only the
difference of the initial and final rates needs a limit. The sum
of squared readings is at most 8K. No common sequence of positive
times for different states is required.

For L segments on each spatial edge this gives M = 8L²K by
Cauchy–Schwarz, provided the readings are the signed increments.
Thus [Network.limit](../lean/oblique/PreparePath.lean) forces
readings above 1/2 arbitrarily far away if a side n ≥ 32768 L²K
has readings at least 3/4. The hypotheses about the segments
still need construction. Next integrate a bounded local operator
along a segment and prove the rate sign by the spectral cone.

## 02:07 UTC · Translation checks under way

The spectral sign has an elementary test. Along a future ray let
f(p) be the Minkowski pairing with momentum. At f > 0 the integral
of sin(tf) from zero to a is (1−cos(af))/f. At f = 0 it is zero.
Integrate against the finite spectral measure. Strict negativity
for every sufficiently small positive t would contradict this.
The time Lipschitz bound separately controls the initial rate by
1 + K² for rays with 0 ≤ u f(p) ≤ 2p₀ and speed ≤ K u.

Written the line integral, sign, velocity and spacing arguments.
They still need Lean validation. The first two builds of the
orbit file failed on the inner product under a translation.
The process list is inaccessible, but the launcher and log files
are readable. Keeping the shared Lean lock.

## 02:09 UTC · Sign and boundary proofs

[Orbit](../lean/oblique/PrepareOrbit.lean),
[Derivative](../lean/oblique/PrepareDerivative.lean) and
[Sign](../lean/oblique/PrepareSign.lean) passed, twelve reports
with only the three standard axioms above. Logs end in si_0g2mk,
im5o3ts2 and 0i1iuj74. The first sign and derivative runs used
unavailable lemma names. For the derivative, write A for the
integral over 0 ≤ s ≤ 1 of U(s) B U(−s). Translate the endpoints
by −t, take the difference quotient on a fixed vector and then
translate that quotient by t. This gives the required commutator
derivative U(1) B U(−1) − B, even on vectors outside the domain
of the generator. The integrated sign test only uses the forward
cone and the spectral representation of translations.

Next connect the initial speed and locality hypotheses to the grid.
A first speed draft parsed the square outside the minimum. The
clipped moment needs min(a², |p₀|²), with the second argument
parenthesized.

## 02:13 UTC · Lattice periods

[Fixed](../lean/oblique/PrepareFixed.lean) passed after removing an
unused tactic. Final log suffix ydy758zl, three clean reports.
For a vector fixed by translation through r > 0 along axis one,
boost the displacement nr by t/(nr). The time component tends to t
and the spatial excess tends to zero. The distance to invariance
under the tilted translation is at most twice the displacement of
the fixed vector under the boost, hence tends to zero. This gives
time invariance for every t. The previous spectral argument then
implies vacuum membership for a unique vacuum.

[Velocity](../lean/oblique/PrepareVelocity.lean) and
[Space](../lean/oblique/PrepareSpace.lean) also passed, logs ending
236fplk6 and dvu65cvb. Three clean reports each. Fixed parsing of
powers, finite index reductions, the order of factors in the sine
bound and an unnecessary tactic combinator. For 0 < t ≤ 1 the
pointwise majorant of u² sin(tf)/t is u² + min((u/t)², |p₀|²).
The spectral integral of the minimum is at most (Ku)² by a bounded
limit of time difference quotients.

Testing the mean version. Approximate a nonvacuum column by one
lattice difference in norm, then telescope across each row. The
far side needs density of vacuum vectors of bounded operators
commuting with distant translates. The scalar field cyclicity axiom
alone has not established that density here.

## 02:19 UTC · A bounded detector must miss somewhere

[Array](../lean/oblique/PrepareArray.lean),
[Walk](../lean/oblique/PrepareWalk.lean),
[Range](../lean/oblique/PrepareRange.lean),
[Mean](../lean/oblique/PrepareMean.lean),
[Cluster](../lean/oblique/PrepareCluster.lean) and
[Detector](../lean/oblique/PrepareDetector.lean) passed separately
with sixteen clean reports. Final logs end in 0z1g7zz7, jrt4l891,
se09otro, 20lk3wmk, smbd767a and 7njlk11z. Drafts failed on
reductions at finite indices, the complex inner product, adjoints
and unused or deprecated simplifiers.

The result is [escapes](../lean/oblique/PrepareCluster.lean).
Use a Hermitian contraction D with commuting translates if any
spatial coordinate separates their centers by more than the time
separation plus 4/u. Require density of vacuum images of operators
which commute on the vacuum with distant translates of D. Given
the energy-momentum measure, unique vacuum and unit v of time
speed at most Ku, suppose the vacuum reading is at most 1/4.
Then for each integer n ≥ 2097152(1+K²), some site of the patch
[n,2n) × [0,n)² at spacing 8/u has reading on v below 3/4.

For the mean bound, approximate v by AΩ within 1/32. Approximate
DΩ − ⟨Ω,DΩ⟩Ω by a lattice difference within 1/(16(1+‖A‖)).
The orthogonal complement of the range of the difference consists
of fixed vectors, hence vacuum vectors by the boost argument.
The reading is bounded above by 3/8 plus a bounded first difference
sufficiently far away. Summing along the first axis cancels all
but two faces. The energy argument gives the opposing estimate on
arbitrarily large boxes if the first box was uniformly high.

For any finite family of bounded operators Fᵢ, put S = ∑ Fᵢ Fᵢ*
and R = (1+S)⁻¹. The residual measurement D = 1−R and R itself
are contractions. For any x, ‖R Fᵢ x‖ ≤ ‖x‖, and the vacuum
reading of D is at most ∑ ‖Fᵢ*Ω‖². No bound on max ‖Fᵢ‖ enters.

Next use nearby translations of one bounded operator to give the
family Fᵢ. Need a finite number of translations and tolerances
independent of u and v. Testing a weighted uniform approximation of
positive-frequency exponentials by small-time ones. The first
boundary uniqueness draft used unavailable tactic and lemma names.
No Yang–Mills estimate has been established by the result so far.

## 02:23 UTC · Uniform approximation

[Unique](../lean/oblique/PrepareUnique.lean),
[Wave](../lean/oblique/PrepareWave.lean),
[Span](../lean/oblique/PrepareSpan.lean) and
[Error](../lean/oblique/PrepareError.lean) passed with nine clean
reports, logs ending b_g0plr0, 7ribb006, 4krfngql and 46ltzyq1.
Fixed function evaluation in a sum, decidability on the half-plane,
coercions and a rewrite targeting the wrong constant under an integral.

For any real t and ε > 0 choose finitely many |s| < 9 and coefficients
aₛ with |exp(itp) − ∑ aₛ exp(isp)| ≤ ε(1+p) for all p ≥ 0.
Divide the exponential by 1+p in the space of bounded continuous
functions. Truncating the frequency at N gives entire functions of
complex time converging uniformly on the closed upper half-plane.
A continuous linear functional annihilating the short times must
then annihilate all times, by gluing to zero in the lower half of
an annulus and using uniqueness. Separate a putative point outside
the closed span using the quotient and Hahn–Banach.

On a unit vector of speed ≤ Ku the multiplier error has norm at most
ε√(2+8K²) if the frequency is between zero and 2p₀/u on the cone.
Only a clipped moment is needed. The clipping level may depend on
the norm of the scalar multiplier, which disappears from the result.
The number and coefficients of the small translates can be very
large, but they are independent of u, the theory and its state.

## 02:28 UTC · A weaker locality test to try

[Approx](../lean/oblique/PrepareApprox.lean),
[Tests](../lean/oblique/PrepareTests.lean) and
[Room](../lean/oblique/PrepareRoom.lean) passed, logs ending
znb5q06i, dsbnu8au and v7qejtwa. Eight clean reports. Adjusted
the empty sum case and removed an unused section variable.
A further propagation proof needed explicit reduction of a
function application. That check is pending.

A projection may avoid the need to approximate an unbounded field
by bounded ones. For each small translation i let xᵢ,wᵢ,zᵢ be
the respective translates of the input, output and vacuum output.
Try just the weak identity ⟨Ω,Cwᵢ⟩ = ⟨zᵢ,Cxᵢ⟩ for bounded C
commuting with the local family. In H plus one copy of H per test,
project onto the orthogonal complement of the rows (Cwᵢ,−r Cxᵢ)
with the second entry in slot i. Call the first diagonal block
of this projection R. Each row for C = 1 gives ‖R wᵢ‖ ≤ r when
‖x‖ ≤ 1. The vector (Ω,(zᵢ/r)ᵢ) belongs to the complement, so
‖(1−R)Ω‖ ≤ ∑ ‖zᵢ‖/r. If C and C* preserve the subspace, the
projection commutes with C acting diagonally. Thus 1−R should
be in the required double commutant.

This proof would permit genuinely weak locality data. I put the
unused implementation draft for the bounded-only route in scratch
as SupplyDraft.lean, unverified. The independently useful bounded
resolvent theorem stays in the tree.

## 02:31 UTC · Finite translation tests

[Reach](../lean/oblique/PrepareReach.lean) and
[Travel](../lean/oblique/PrepareTravel.lean) passed, four clean
reports, logs ending v3yqojby and zz_s80lg. For each finite selection
of targets −spot(u,i), a speed constant K and a tolerance ε,
there are finitely many shift functions b and δ > 0 that work
for all scales. Each |bⱼ(u)| is at most 1/(4u). If a contraction
R takes each U(b(u))v to a vector of norm at most δ, it takes
each target translate to a vector of norm at most ε. Propagate by
six null directions. In each, the short shifts consume at most
1/(24u) of coordinate margin. Additive errors are controlled by
choosing the previous tolerance after the finite coefficients
are known. This avoids any rate for analytic continuation.

## 02:32 UTC · Uniform comparison

[Slots](../lean/oblique/PrepareSlots.lean),
[Relations](../lean/oblique/PrepareRelations.lean),
[Projection](../lean/oblique/PrepareProjection.lean),
[Weak](../lean/oblique/PrepareWeak.lean),
[Uniform](../lean/oblique/PrepareUniform.lean) and
[Endpoint](../lean/oblique/PrepareEndpoint.lean) passed individually
with eighteen clean reports. Final log suffixes are 1vkfzzd6,
knmf2oz4, kv2bexlv, _zubfh8u, nl6keye_ and om5m5fi7.
The first versions exceeded the elaboration limits on products and
projection instances. Supplying the coordinate types and constructing
the projection instance directly sufficed within the existing limits.

The projection argument works. The formal statement uses the
conjugate of the displayed weak identity. The row complement is
a closed subspace. For C in the commutant, the diagonal actions
of C and C* preserve it because products and adjoints stay in
the commutant. Its projection commutes with that action. The
compressed operator R and 1−R are contractions, and 1−R inherits
spacelike commutation and the required density at infinity.

Normalize a nonzero w to v, and take the N small translations and
δ from the finite test for a cube of side n ≥ 2097152(1+K²) at
tolerance 1/4. Set r = δ ‖w‖. The row constraints then force
‖R U(−spot) v‖ ≤ 1/4 throughout the patch. The readings of
1−R are therefore at least 3/4 there. By escapes its vacuum
reading exceeds 1/4, but this is at most N ‖z‖/r. This yields
the uniform constant 4(N+1)/δ, including w = 0 separately.
There is no computed practical value of this constant.

[uniform](../lean/oblique/PrepareUniform.lean) needs a unique
vacuum, the spectral representation, ‖x‖ ≤ 1, a weak pair at
scale u and time speed of w at most Ku ‖w‖. It imposes no
energy cutoff on x. [estimate](../lean/oblique/PrepareEndpoint.lean)
applies this at K = chosenK D. The resulting
spectral_of_local_columns consumes the previous two-reading criterion
with the local comparison proved from LocalColumns. This changes
one conditional input. Establishing LocalColumns for the continuum
fields, the other hypotheses and the Yang–Mills construction itself
remain open.

## 02:36 UTC · Replay and second calculation

At e52e6e2884b7969624f0519e4d32f51537fde5ce, the assembled
PreparationBatch compiled and replayFromImports succeeded. All
32 new modules imported together and all 98 names resolved. The
883 prior sources matched their earlier batch texts, manifests
and saved build and replay records. Only the same three axioms in
2,730 reports. Full log in log/suite-e52e6e288-023234.txt.

Separately tested complex matrices in columns.py, seed 384968.
On a tensor product with all matrix units of the second factor in
the commutant, computed the row complement numerically by singular
value decomposition. In the square case a generic input generates
the full space by that commutant. Then one can eliminate the slots,
giving R = (1+∑ Fᵢ Fᵢ*/r²)⁻¹, computed by solving a linear system.
Also compared energy expectations directly using a positive matrix
and its commutator. All 120 trials, 40 with the resolvent comparison,
passed at 10⁻¹⁰ tolerance, largest discrepancy or bound excess
6.7·10⁻¹⁵, log/columns.txt. This checks signs and finite cases only.

## 02:37 UTC · A necessary condition on two different scales

[The previous power test](gap--boost.md#L605) allows isolated
successes. Try to prove a different statement at power eight.
Write Yⱼ = K Rⱼ⁸ V(8Rⱼ), Uⱼ = W(j+4), a = 4^q, F = floorW.
If the axis has no gap, Uⱼ > F. Delay by the least m such that
Uⱼ ≤ F a^m. The fresh term must then pay the floor, so
F^(q+1) ≤ a Uⱼ Yⱼ^q. Also Uⱼ must ultimately come from an earlier
sample i, with Uⱼ a^(j−1−i) ≤ Yᵢ. The product Yᵢ Yⱼ^q thus has
a positive lower bound growing exponentially with the separation.
Try to transfer this to ordinary Wilson readings, with i chosen
before either refinement. Critical readings tending to zero even
very slowly at sparse scales should require large earlier readings.
This is a possible obstruction, with no estimate of the physical
readings yet.

## 02:40 UTC · Successful transfer

[Past](../lean/oblique/PreparePast.lean),
[Trade](../lean/oblique/PrepareTrade.lean),
[Table](../lean/oblique/PrepareTable.lean) and
[Relative](../lean/oblique/PrepareRelative.lean) passed, twelve
clean reports, final log suffixes 0qw6oldf, _59evsvq, o8rs6eda
and i8f_mc_6. Fixed the exponent rewrite and an omitted definition
in Past.

The earlier shell argument works by induction on the delay.
Under gaplessness, for every fixed s, at every sufficiently
large j there is s ≤ i < j with

    F^(q+1) a^(j−1−i) ≤ a Yᵢ Yⱼ^q.

Write Gₙ for lag at refinement n and Hₙⱼ = Rⱼ⁸ Gₙ(1+2ʲ).
Under Grids, Aligned and the other numerical assumptions,
Yⱼ Gₙ(1) < C Hₙⱼ eventually in j and then eventually in n,
with the same positive C for all such j. To see this, a
reverse inequality on arbitrarily late n transfers through
the finite table and multiplies the original sample by at
most one half. The remaining error times Rⱼ¹⁰ is bounded.
Gaplessness excludes a bounded subsequence at the tenth power,
by [endpoint_gap](../lean/oblique/ChargeBootstrap.lean) at
q = 1. The proof uses D ≥ 6 for that step alone. It never
divides by a Wilson reading.

## 02:41 UTC · Two finite tests

[Witness](../lean/oblique/PrepareWitness.lean),
[Dips](../lean/oblique/PrepareDips.lean) and
[Spectrum](../lean/oblique/PrepareSpectrum.lean) passed,
eight clean reports, final log suffixes djogdqkm, 8r8yf8af
and x6ug3ry6. The first Dips run selected an unrelated Mesh.

With all the other hypotheses of spectral_of_local_columns, the
absence of a gap forces Persistent. In particular there is c > 0
such that for every fixed s and every sufficiently large j, some
s ≤ i < j satisfies, for every sufficiently large n and m,

    Hₙᵢ Hₘⱼ^q > c a^(j−1−i) Gₙ(1) Gₘ(1)^q.

The same lower cutoff on n,m works for both, so one may also take
n = m. This follows by choosing the common lower coefficients
bⱼ = Yⱼ/C. The theorem spectral_of_small_products gives a gap if
this necessary condition fails. Its sample sizes and refinement
thresholds carry no uniformity in the separation.

The second theorem, spectral_of_dips, needs just D ≥ 6. Suppose
Hₙⱼ ≤ B Gₙ(1) with fixed positive B for all sufficiently large j,
each with arbitrarily fine n. Suppose also for every ε > 0 that
Hₙⱼ ≤ ε Gₙ(1) at arbitrarily large j, each with arbitrarily fine n.
Take q = 1. Every late bᵢ is below B by the first estimate.
At a late enough j the second would give bⱼ < c/B, in contradiction
to bᵢ bⱼ ≥ c for at least one late i. Hence the two bounds imply a
gap. No estimate on the rate of approach to zero, or on the
frequency of the selected j beyond unboundedness, is required.

This still needs actual decay through refinement. The numerical
control in [ChargeControl](../lean/oblique/ChargeControl.lean)
has no such small readings. It does not supply a Wilson model.

## 02:44 UTC · Testing the continuum input

Try a vacuum net of bounded local observables and a sequence of
Hermitian local approximations to each point component. Require
localization in every fixed neighborhood eventually, a uniform
polynomial bound after compression to energy v, and only weak
convergence of those compressions at fixed v. There is no uniform
bound on the full operator norm. The aim is to obtain both the
polynomial bound and LocalColumns for the limiting fields from
these data. This bypasses any strong commutativity claim for
unbounded operators on a common domain. It still requires a
construction of local approximations in the actual theory.

The jet of a compressed operator agrees with the compression of
the jet. At fixed v test its time integrals by dominated convergence.
Then the uniform output bound should allow exhaustion in the test
vector. Keep spacelike commutation on the uncut bounded operators,
take the weak limit only after smearing.

## 02:49 UTC · Convergence after the time average

[Compression](../lean/oblique/PrepareCompression.lean),
[Averages](../lean/oblique/PrepareAverages.lean) and
[Exhaust](../lean/oblique/PrepareExhaust.lean) passed, ten clean
reports, log suffixes tdizno7i, rpliw9sb and eapye701.
The first attempts at the compression proof used an ambiguous
average and an implicit real restriction of a complex operator.
The shared Lean lock took several minutes. The optional leanq
directory is absent. The normal lean launcher is working.

At each energy cutoff the operator norms are bounded uniformly
in the approximation index. Thus a scalar test against a time
average converges by dominated convergence. Repeat for all D+2
averages. The true output is uniquely determined by its cuts,
and [norm_output](../lean/oblique/ChargeResponse.lean) bounds
it uniformly on the sequence for fixed input energy. This permits
replacing the test vector by its cutoff with an error independent
of the approximation index.

Try also extracting the point corners, without prior convergence,
when the Hilbert space is separable. A countable dense family of
test pairs and countably many positive integer energy cutoffs should
suffice. Recover all real cutoffs by nesting. This could still yield
zero fields. A nonzero identified field requires further information.

## 02:51 UTC · Locality on a vacuum net

[Net](../lean/oblique/PrepareNet.lean),
[LocalJet](../lean/oblique/PrepareLocalJet.lean) and
[Approximation](../lean/oblique/PrepareApproximation.lean) passed
with eleven clean reports. Final log suffixes r1bht4ic, e7ga_9cv
and w2yac1fh. Fixed a time inequality and a missing inclusion of
the energy measure in a theorem.

The net uses bounded operators in balls centered at the origin,
with closure under adjoints, inclusion after translation, spacelike
commutation and density of the union applied to the vacuum. The
local family at scale u is the ball of radius 2/u. For the input
approximations, first restrict to the ball of radius 1/(2u).
Translations by at most 1/(4u) in each coordinate, plus the time
support of length 1/(16u), still fit. Taking averages preserves
the commutation with the fixed external operator C. Apply the
Hermitian identity at finite approximation index. With the
convergence result at 02:49 both sides pass to the weak limit
without moving C past an energy projection. This gives
Approximation.columns. The same test on the matrix elements at
each fixed v gives Approximation.polynomial.

This addresses the analytical passage to the limit. The existence
of the vacuum net and the norm bound on the approximations in
Yang–Mills are separate, still unproved inputs.

## 02:52 UTC · Existence of compatible compressions

[Selection](../lean/oblique/PrepareSelection.lean),
[Riesz](../lean/oblique/PrepareRiesz.lean),
[Coherent](../lean/oblique/PrepareCoherent.lean) and
[Family](../lean/oblique/PrepareFamily.lean) passed with thirteen
clean reports. Log suffixes olxp4sk8, izrokg90, 8odzoen4 and
o3wbe0rc. Fixed complex conjugation of the scalar limit and the
reduction of a bundled functional to its underlying function.

In a separable Hilbert space choose a single subsequence on
the product of closed discs for the tests at positive integer cuts.
The norm bounds permit extension by density in each argument.
Riesz representation supplies the limiting bounded operators.
Compress any higher integer cutoff limit to v to get the real
cutoff limit. Uniqueness gives consistency on all overlaps,
including atoms of the spectral measure. LocalFamily.extract gives
the limiting corners, polynomial growth and LocalColumns.
A symmetry implemented by fixed energy-preserving isometries
on the vacuum columns implies Isotropic. A strictly positive lower
bound on a fixed compressed matrix element in absolute value
ensures a nonzero limit. Neither of these facts justifies passing
a product of two weak operator limits to the limit of products.

Next try deriving the norm assumption for LocalFamily. It might
suffice to bound a two-point vacuum expectation uniformly and to
bound the operator norm only at the inverse localization radius.
For each individual bounded operator, apply the selection theorem
using its own norm. Above the localization energy this should be
cheap enough. Below it, the uniform local comparison should control
the selected output using just its vacuum column.

## 02:56 UTC · The operator estimate from vacuum heat

[Single](../lean/oblique/PrepareSingle.lean),
[Lift](../lean/oblique/PrepareLift.lean) and
[Heat](../lean/oblique/PrepareHeat.lean) passed with nine clean
reports. Log suffixes 017u61h4, o6uxlajs and n2xa0uy6. Removed
two unused argument names in the initial version.

In a vacuum net with the energy measure and vacuum uniqueness
let B be Hermitian, localized within radius 1/(2s). Suppose

    ‖B‖ ≤ V (1+s)^D,
    ‖P_v BΩ‖ ≤ V (1+v)^D     for v > 0,

where P_v is the projection onto energies up through v. Then

    ‖P_v B P_v‖ ≤ C_D V (1+v)^D     for v > 0.

Here C_D is independent of B, V, s and v. Start with the finite
operator norm, so selection of a scale for the least majorant is
legitimate. At the selected energy u ≥ s use the full norm.
At u ≤ s the operator fits the locality margin. Apply uniform
to the time average on the selected input. The vacuum majorant
bounds its output on the vacuum, hence also on the selected input.
This gives the asserted bound with no loss of powers.

For v ≥ 1, a heat estimate ⟨BΩ, exp(−H/v) BΩ⟩ ≤ A v^(2D)
suffices for the second premise up to the constant. Use the
heat bound at 1+v for any v > 0. Thus a sequence of such B with
s tending to infinity and common constants gives a LocalFamily
by ShortDistance.family. The estimates are for the putative
continuum net. They have not been obtained by taking Wilson
limits. In particular a lattice link field cannot be substituted
for B here without a construction relating the two.

## 03:00 UTC · Different localization radii

[Split](../lean/oblique/PrepareSplit.lean),
[Price](../lean/oblique/PreparePrice.lean),
[Difference](../lean/oblique/PrepareDifference.lean) and
[FixedHeat](../lean/oblique/PrepareFixedHeat.lean) passed with ten
clean reports. Log suffixes p51cp2mc, bqt41es1, hiq9wx62 and bh1052iu.

The full norm of a difference Bₙ−Bₘ may be too large at the
coarser of its two scales. Use the already established compression
estimate M(1+v)^D on each member. Fix s > 0 and V ≥ 0 with
2M ≤ Vs. Suppose both members are localized in the ball of
radius 1/(2s) and ‖P_s (Bₙ−Bₘ)Ω‖ ≤ V. Then, for all v > 0,

    ‖P_v (Bₙ−Bₘ) P_v‖ ≤ C_(D+1) V (1+v)^(D+1).

Indeed the selection at degree D+1 already satisfies the desired
bound at u ≥ s by the separate estimates. Use the vacuum column
below s. The difference of the two local operators commutes
with the required external operators, so no closure property
for differences is needed in the net.

For any fixed heat time t > 0 and vector x one has

    ‖P_s x‖² ≤ exp(ts) heat(x,t),
    heat(x,t) ≤ heat(P_s x,t) + exp(−ts/2) heat(x,t/2).

The second estimate keeps the shorter-time heat, since ‖x‖
can diverge along the sequence. The vector heat is continuous
by its representation as a squared norm.

## 03:01 UTC · Vacuum and operator convergence

[Cauchy](../lean/oblique/PrepareCauchy.lean) passed with three
clean reports, log suffix nlw11dvq. Replaced an unavailable
evaluation lemma with the continuous evaluation map.
For a LocalFamily in the stated representation with a unique
vacuum, the following are equivalent.

1. P_v BₙΩ is Cauchy in the Hilbert space for each v > 0.
2. P_v Bₙ P_v is Cauchy in operator norm for each v > 0.

Apply the difference estimate after choosing V small as a function
of the target error and v. Then choose s with Vs ≥ 2M. At that
fixed energy the vacuum Cauchy property gives the estimate for
all sufficiently large m,n. The other implication follows by
testing on Ω. LocalFamily.full gives actual operator norm limits
coherent in v with LocalColumns and the original degree D.
This proof needs no separability hypothesis. Products also converge
at any fixed common cutoff by continuity of multiplication. Removing
that cutoff from a product is a separate issue.

## 03:04 UTC · One fixed Euclidean time

[Limit](../lean/oblique/PrepareLimit.lean),
[Signal](../lean/oblique/PrepareSignal.lean),
[Conclusion](../lean/oblique/PrepareConclusion.lean) and
[Equivalence](../lean/oblique/PrepareEquivalence.lean) passed,
eleven clean reports. Log suffixes jey_w60n, 8rcimtqz, r16cf47n
and j1o36_gh. Corrected an explicit energy measure parameter,
the order of expanding two kernels, and a missing passage from
convergence to Cauchy.

Under ShortDistance, the spectral representation and unique
vacuum, for any **one** fixed t > 0 the following are equivalent.

1. For each component, heat((Bₙ−Bₘ)Ω,t) tends to zero jointly in n,m.
2. The entire sequence P_v Bₙ P_v tends in operator norm to
   coherent corners for each v > 0 and each component.

The forward direction uses the estimate with exp(ts) at fixed s.
For the converse, estimate the heat of the difference at t/2
by twice the sum of the two individual readings there. This is
bounded uniformly in n,m by ShortDistance and monotonicity.
Use the uniform exponential tail estimate before applying Cauchy
at fixed cutoff. The heat of a difference uses a mixed term.
Knowing only the two diagonal readings does not give that term.

The limits have the polynomial bound and LocalColumns. The
vacuum symmetry of Limit suffices for Isotropic. At **every**
positive r the uncut reading of component zero converges to
Pulse.value at r by the same uniform tail estimate. Thus one can
identify this scalar function before constructing the limit.
The theorem spectral_of_vacuum_tests records the resulting
conditional implication. The premise about charges and rotation
is on the actual limit, which has been shown to exist under
the preceding premises. It is not a derivation of charge identities.

## 03:05 UTC · Boundary example

[Boundaries](../lean/oblique/PrepareBoundaries.lean) passed with
two clean reports, log suffix 2r2qythu. Consider the scalar ratio
Hₙⱼ/Gₙ(1) = 1/(1+j) for all n with Gₙ(1) positive.
The estimates of Dips hold. For every fixed positive integer q,
R(⌊j/q⌋)²/(1+j) eventually exceeds every constant, so the estimates
of TwoReadings fail for this array. This checks that the numerical
improvement is strict in this direction. There is no assertion
that such an array comes from a gauge theory.

## 03:06 UTC · Replay and the next test

At 9dcaf3a922e555ef7be1ff246515cb3f95131fb3 all 62 new
individual modules matched, the batch compiled and replayed, and
all 187 signatures resolved in the joint import. The 883 existing
sources matched their previous batch and replay records. 2,819
reports in total with the same three axioms. Full log in
log/suite-9dcaf3a92-030434.txt.

Try avoiding the mixed term entirely by allowing finite repeated
midpoints in each tail, with the same combinations for all three
components. Near-minimizers of the heated vacuum norm in these
sets should automatically be Cauchy by the parallelogram identity.
This could give norm convergence with no compactness assumption.
A one-sided upper estimate on the approximants would pass to the
limit. The field could disappear, and the required Ward identities
on the limit or suitable linear tests must still be established.

## 03:09 UTC · Finite averages without separability

[Midpoint](../lean/oblique/PrepareMidpoint.lean) and
[Minimum](../lean/oblique/PrepareMinimum.lean) passed with five
clean reports. Log suffixes tstcdc96 and 6z80qrgc. Fixed the
membership witness for a closed half line. The Lean wrapper may
queue for over a minute. Process inspection is unavailable.

The net of finite repeated averages (A+B)/2 inherits adjoints,
translation inclusion, spacelike commutation and vacuum cyclicity.
For a sequence x and any midpoint-preserving map f into a Hilbert
space with bounded ‖f(xₙ)‖², put aₙ equal to the infimum of
‖f(y)‖² on finite repeated averages of the tail from n onward.
These numbers are bounded above. Let U be their supremum.
Choose yₙ from that tail with ‖f(yₙ)‖² < U+1/(n+1).
For m,n ≥ k, (yₙ+yₘ)/2 belongs to the kth tail pool, so

    ‖f(yₙ)−f(yₘ)‖² ≤ 4(U−aₖ) + 2/(n+1) + 2/(m+1).

First take k with U−aₖ small, then n,m large. This proves the
Cauchy property without weak compactness or a common dense set.
The averages may reuse a term, but are always finite.

## 03:11 UTC · Local averages and the missing mixed term

[Damping](../lean/oblique/PrepareDamping.lean),
[Blend](../lean/oblique/PrepareBlend.lean) and
[AverageLimit](../lean/oblique/PrepareAverageLimit.lean) passed
with eight clean reports, log suffixes l_fz59zn, 090x1aso and
54oq1w_h. Fixed the energy measure inclusion, ambiguous application
lemmas, the dependent index for induction, and a redundant parameter.

Apply the minimization with f(A) = exp(−H/2) A₀Ω on triples.
The net of averages admits the same localization tests. Each
selected triple uses only the nth tail, so localization holds
eventually at every fixed radius. The common polynomial estimate
on compressions is unchanged by averaging. The vacuum symmetry
also passes to the averages, hence the projected vacuum vectors
of the other two components are Cauchy at every cutoff as well.
LocalFamily.average now gives actual norm limits at all positive
cutoffs, Isotropic and LocalColumns. No separability, no assumed
convergence of matrix elements and no mixed term are required.
The averages must be allowed to depend on the sequence. In
particular this cannot give convergence of an oscillating family
before averaging.

## 03:13 UTC · A one-sided comparison

[Shell](../lean/oblique/PrepareShell.lean),
[Ceiling](../lean/oblique/PrepareCeiling.lean) and
[Majorize](../lean/oblique/PrepareMajorize.lean) passed with nine
clean reports, log suffixes bazj0kbj, u0fjnsf8 and h3haauvk.

Write v for V, d for D and h for H of the numerical shell. The
range of these three numbers is exactly

    v ≥ 0,   d ≥ 6v,   0 ≤ h ≤ 3(d−2v)/4.

For an independent check, d−6v = 4b+4c+20C/3 and the difference
between the upper endpoint and h is 4a+7b+3c+8A/3 in the six
nonnegative coefficients. The endpoint h = 0 is realized using
only a,c, the upper endpoint using only B,C. Interpolate, including
the degenerate case of zero upper endpoint. Thus given the existing
law, one may replace all six numbers at each t by witnesses with
the same v and d and any allowed h. Their physical realization is
neither assumed nor inferred. Momentum, the grid data and the
signal used there depend only on the law and spatial momenta.

Consequently the exact curl equality used for the gap implication
can be weakened to an upper bound. It suffices that for every t > 0
and ε > 0 the diagonal estimate

    t² heat(B₀ₙ Ω,t) ≤ 3(d(t)−2v(t))/4 + ε

holds for all sufficiently large n. By convexity it passes to any
of the selected averages. By nonnegativity of each omitted spectral
tail, the cutoff reading is smaller. At fixed cutoff pass to the
operator norm limit, take the supremum over cutoffs and let ε
go to zero. ShortDistance.averaged constructs a limiting field
with the bound, and spectral_of_upper uses it provided the charge
and rotation identities hold. This still assumes a relation of
the approximating operators to the law on the Wilson side.

Next test the translation identity on the original observables
before taking averages. A single nonzero spatial displacement is
enough by period_time. The loss of a field under averaging is a
real issue because the zero sequence meets all the upper bounds.

## 03:17 UTC · Translation and rotation on the original sequence

The following is the proposed test. Proofs in progress. The
shared Lean launcher has pending builds starting at 03:13 UTC.

At each v > 0 form the triples Aₙ = P_v Bₙ P_v. On a dense set
of x, ask that finite linear sums of terms

    c ⟨x, U(z) Aₙᵢ U(−z) U(space(s)) x⟩

converge first as n tends to infinity and then, as the sums vary,
to ‖(U(space(1))−1) P_v x‖². The same sums must work on the
whole dense set. This is one candidate for integrating a spatial
translation identity. If a limiting triple vanishes, all these
limits must vanish, making the unit shift fix all of P_v. The
boost result then precludes any strictly positive energy below v.

For rotations, try a bounded linear map of triples that respects
all further energy compressions and has norm at most C r⁵.
Test the ordered bracket with two separate approximation indices,
sending one to infinity and then the other before taking the
intermediate energy to infinity. This order allows midpoint
averages to pass through each limit. Each scalar expression in
one approximation is affine over the reals with the other fixed.
The proposed condition expressly includes the convergence of
all compressed matrix entries. There is no proposed inference of
the mixed products from diagonal two-point data.

## 03:19 UTC · Translation exclusion

[Linear](../lean/oblique/PrepareLinear.lean) and
[Displacement](../lean/oblique/PrepareDisplacement.lean) passed,
five clean reports, log suffixes nkaxyosu and 6ez0eza3.
For a midpoint-preserving continuous scalar test, a closed error
disc around its limit is stable under averaging. Apply this to
every fixed sum in the preceding test. If F.N v = 0, each such
limit is zero. Norm continuity extends the zero displacement from
a dense set to the full space. Project onto the open band and use
time invariance at 1/v to obtain E((0,v)) = 0. No bounded global
momentum generator, interchange of limits, or assumption on the
number or cost of the terms in a sum is used. Constructing sums
with the stated common limit is still an input.

Also ran an independent finite check on the shell bound by
enumerating all nonsingular two-column bases of the V,D
constraint with exact rational arithmetic and inspecting H at
each feasible vertex. For integer v = 0,…,15 and d = 0,…,160,
2,576 pairs, 1,856 feasible, no discrepancy in feasibility or
the two extrema. Scratch faces.py, log/faces.txt. This checks
only the numerical coefficients.

## 03:22 UTC · The ordered bracket

[JetMap](../lean/oblique/PrepareJetMap.lean),
[TorqueMap](../lean/oblique/PrepareTorqueMap.lean) and
[Turning](../lean/oblique/PrepareTurning.lean) passed with nine
clean reports, log suffixes n0jp31jp, qfsbh8pn and _asmotqo.
Corrected the scalar induction for the bounded linear map and the
completeness parameters. Directly unifying the two expressions
for the bracket at order 2D+24 hit the recursion limit. Proved
their identity for arbitrary order before specialization, with
the checker settings unchanged.

The map M of triples need only be complex linear and continuous,
commute with all simultaneous compressions and have the stated
norm bound. Its application to a coherent family produces a
coherent Layer. Each time average acts by a bounded linear map
on operators by integrating translates and using the norm bound.
At fixed energy the expression with two entries is separately
continuous and preserves midpoints in each entry. Fixing the first,
pass to the limit of the second via Averaged.linear. Apply that
lemma again, with the second now fixed. This proves Averaged.twice.
The point entry uses the same lemma once. Thus the stipulated
bracket limit is the bracket of the actual limiting field.
This conclusion depends on the ordered two-index hypothesis.
Neither a claim about the diagonal product nor one about a
physically realized rotation follows from the upper estimate.

## 03:23 UTC · Gap criterion on the approximants

[Recurrence](../lean/oblique/PrepareRecurrence.lean),
[Axis](../lean/oblique/PrepareAxis.lean) and
[Samples](../lean/oblique/PrepareSamples.lean) passed with seven
clean reports. Log suffixes 0pqfexc_, z655vzyh and ocqvo7n5.
Fixed a rescaling proof by isolating the common tail term before
normalizing the polynomial expressions.

Given the tests above, use the selected field in the rotation
bound. The product of the two layer norms at v is bounded by
‖M‖ F.N(v)². Apply ordered_bound to both orders at every
intermediate level, then take the prescribed limit. This gives
the same cap including both dyadic tails and hence the same
recurrence with rotationCost. The comparison constant is obtained
from uniform via estimate. The numerical axis now uses the original
unscaled energy set. Its threshold follows from Averaged.exclusion.
Beyond and vacuum uniqueness give a positive spectral value.

The theorem spectral_of_samples takes these inputs at D ≥ q+5,
q ≥ 1, plus the upper bound, grids, alignment and one of Dips,
SmallProducts or TwoReadings. It constructs the coherent field
internally and concludes SpectralGap E. The conclusion concerns
the given joint projection-valued measure. This does not construct
a representation from Wilson data, identify the pure theory, or
prove the input estimates. In particular the two matrix tests
are still substantive physical hypotheses.

## 03:24 UTC · What is still missing

- **Wilson decay.** For the desired block the exact
  [Gram identity](../lean/oblique/WilsonShearProbeGram.lean)
  writes G as a squared norm. Dips would follow from a 2^(−4j)
  bound on the ratio of prediction norms, with an arbitrarily
  small coefficient at arbitrarily late j and arbitrarily fine
  refinements there. The known [cube bound](../lean/oblique/WilsonShearCube.lean)
  changes the spatial support with the separation. Even granting
  it on the same block, multiplying an inverse fourth power of
  s(1+2ʲ) by 2^(8j) costs order 2^(4j)/s⁴ before comparison with
  the reference, with s the unit separation in lattice sites.
  No useful uniform relative estimate results. Conversely the
  [gapless control](../lean/oblique/ChargeControl.lean) has
  critical ratio (2ʲ/(1+2ʲ))⁸ ≥ 1/256. A new estimate must use
  more than the numerical shell and the bounded critical ratio.
- **Charge tests.** The finite sums in Translations and the
  bounded maps and ordered limits in Turn have not been obtained
  from gauge-field identities. The candidate to test first is the
  spatial first moment of a curl smeared along the unit segment.
  Boundary contributions in the large support limit and control
  of the projected matrix elements must be proved.
- **One theory.** A common continuum representation, vacuum net,
  localized Hermitian approximants, growth, symmetry, diagonal
  comparison and matching to one Wilson block are all needed.
  No such construction, identification of the full pure curvature
  field family, or all-order asymptotic freedom argument for each
  compact simple group was found. The spectral theorem applies
  only after the indicated data are supplied.

The highest-value outstanding estimate on this route is the first
one for a fixed, physically normalized block through refinement.
Further adjustment of the powers in the numerical implication
would leave the massless control and the physical comparison
unresolved. No route is ruled out and no standing is changed.

## 03:32 UTC · Final checks

The scoped suite passed at b5276d07c4982f24c4a6e3a3c543516954a7b2de.
Lean 4.33.1 at 819816b2e0a3bf405af45ae5c7af2491d8f5bee6,
fixture sa-ym4-lean-3932084a with Mathlib. All 78 new modules
built individually. A fresh combined build gave the same 230
axiom reports. Only propext, Classical.choice and Quot.sound
occur, including for uniform and spectral_of_samples. LeanChecker
replayed PreparationBatch. A separate joint import of the 78
individual modules resolved all 230 declarations. This uses the
same kernel. Across lean/heat and lean/oblique the other 883
sources matched the prior batch texts and saved builds, replay
records and 2,632 reports. Those were reused without recompilation.

Under /tmp/ym4d-predict.KmYRLE the manifest and run log are in
log/suite-b5276d07c-032334.txt, SHA-256
f342dbae6efd28d011fbd9a09eba3d91cad50d24e3783c0dc5f546b5870941a1.
See out/PreparationBatch.log, log/replay-PreparationBatch.log
and log/import-all-preparation.log. The digest of the 78 sorted
lines `lean/oblique/Prepare….lean <lowercase SHA-256>\n`, one space,
LF endings, is 6e2a503ea8b43800521559ebde08900b45172c0f5fd2277911adfa7c7b61fe92.

For direct verification with the fixture put a fresh output
directory first on LEAN_PATH. Build the files under lean/heat and
lean/oblique in import order with the Lean launcher, using
`lean -R "$(dirname "$f")" -o "$out/$m.olean" "$f"` with m the
filename stem. Scratch files and build products are local only.
No monorepo-wide build, vocabulary lint or independent provider
review. Pushed to the local mirror only. No PR or registry edit.
