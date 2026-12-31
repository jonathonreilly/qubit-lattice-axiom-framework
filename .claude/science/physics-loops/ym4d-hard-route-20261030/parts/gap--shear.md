lead: OpenAI/GPT-6/configured ward-20261231
lease_until: 2026-12-31T20:02Z

# Shear correlations in the Wilson measure

## State of attack

Started 2026-12-31 at 17:59 UTC on astra/mass-gap-mini at
0ed0940b9a0ec1a73842b7816b09abca8e3c6cd2. No user deadline.
This is a research log. The [target](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
requires E, F, S and G in one vacuum theory for each group.

**Open.** The Lean results at
701136ace1c12215823b8a82ad58e5e3853ac2a6 cover a finite
SU(2) Wilson law and conditional implications for an energy
set. No physical mass gap or numerical mass has been obtained.
The final verification record and remaining decisions are at
the end of this file.

### Where to start

1. [Torus](../lean/oblique/WilsonShearTorus.lean) gives a bound
   for the variance of an arbitrary linear combination of clover
   shear fields on an even torus, uniform in β≥0 after multiplying
   by β². For a normalized spatial cube the separated pair has
   [fourth power decay](../lean/oblique/WilsonShearCube.lean) in
   lattice units. This leaves a divergent bound at the candidate
   dimension-four continuum normalization.
2. [Single](../lean/oblique/WilsonShearSingle.lean) contains the
   most direct remaining test. Fix a block on each refinement
   and let Gₙ(r) denote its reflected pair at lattice lag 2rsₙ
   where 2sₙ lattice units tend to one physical unit. Prove

       t¹¹ Gₙ(1+t) ≤ Gₙ(1)

   for arbitrarily large dyadic t, each at arbitrarily fine n.
   This is Thin. A separate sufficient condition Single uses
   only a relative decrease at one late lag on each chosen box.
   See the 20:00 entry for the quantifiers.
3. The implication to Gap A needs [Grids](../lean/oblique/WilsonShearLocalTest.lean),
   [clock alignment](../lean/oblique/WilsonShearNear.lean),
   [spectral shell data](../lean/heat/FaceRay.lean), the
   [momentum cone](../lean/oblique/WilsonShearCone.lean), a
   compact [probe](../lean/oblique/WilsonShearProbe.lean),
   the curl identity and [Rotation](../lean/heat/StressCharge.lean)
   with D≥6. The grid separations approach points in [1,1+1/t].
   Only this short table requires matching as n grows at fixed t.
   The proof uses a [finite Wilson inequality](../lean/oblique/WilsonShearInternal.lean)
   and a [twelfth difference](../lean/oblique/WilsonShearBudget.lean).
   The [single-scale exclusion](../lean/oblique/WilsonShearLocalSparse.lean)
   states an explicit bound in terms of the continuum input constants.

## Obligations

- gap: Thin or Single in the physical Wilson sequence → gap_of_thin
  or gap_of_single. Neither inequality is proved in that regime.
- gap: identify a renormalized block and prove Grids for it → the same
  theorem. [from_clover](../lean/oblique/WilsonShearProbeLattice.lean)
  supplies the lattice block alone.
- gap: construct the physical Axis and stress data including Rotation
  and its threshold on the full spectrum → G. The Axis structure
  assumes a positive excitation and the threshold implication.
- gap: construct and identify the common vacuum theory and prove E, F,
  S and G for every target group. No transfer to other groups here.

## 18:03 UTC · First test

The [plane result](gap--plane.md#remaining-decisions-in-order) still
needs an absolute decay estimate. Even exact projection leaves the
pair in [two_sides](../lean/oblique/WilsonPlaneShortfall.lean).
Try the odd momentum density of [row 2733, (29)](../library/astra63-angular-persistence.md#31-marks-and-weak-law).
Its reflected pair measures V if a separate field match holds.
[FaceRay.later](../lean/heat/FaceRay.lean) bounds the later curl
reading by this V with a fixed factor. Matching remains open.

First seek a sum bound for the reflected pairs at even lags at
fixed bare coupling, independent of the period. Try to retain
arbitrary spatial coefficients along the other odd direction.
The test must include short periods, both parities of the half
period, the contact terms and zero signals. If only a contact
bound results, seek a comparison using a separated reference
or the change of measure on links instead. Check separately
what a power bound costs in physical units.

Searched parts, lean, FINISH, open-core, l17c, port-map and
the CA index for shear, reflection oddness, transverse stress,
susceptibility, clover and mass gap. CA-III 10.7 at 108223
lists “Scalar reflected decay from clustering or a mass gap”.
The present question goes in the other direction. The
[earlier bound](gap--slices.md#0200-utc--upper-bound-for-the-whole-covariance-matrix)
uses unknown susceptibilities. The odd field changes that sum.
Use coordinate reflections on the straight even torus.
A diagonal cut has a shift at the opposite wall. No diagonal
positivity assumed. No fitted normalization, new physical
axiom, framework primitive or empirical input. The
[Clay statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
and a targeted search on reflection positivity and Wilson
correlations supplied context only.

The local origin advertises only this branch. Main and planning
references, PR data and vocabulary lint unavailable. Used the
cached methodology, registry and lab tools after matching their
git blobs. Machine preflight and dry push passed, model floor
untested and ulimit unavailable. Branch lock and one Lean job
at a time with 7000 MB. Scratch in /tmp/ym4d-ward.RVuf7z.

## 18:06 UTC · Sign, absolute sum and arbitrary rows

[Odd](../lean/oblique/WilsonShearOdd.lean) and
[Rows](../lean/oblique/WilsonShearRows.lean) passed individually.
The first build exposed an incorrect rewrite under a minus sign.
Explicit ZMod casts fixed errors in both files.

Let N=2B>0 and β be real. Work on the actual SU(2) Wilson law.
Q(f)=E[f²]. A real continuous f uses links based in three
successive slices and is odd across the middle site plane.
For C(d)=E[f τ_{2d}f], C(d)≤0 for 4≤d≤B−4. Moreover

    Σ_{0≤d<B} |C(d)| + χ(f) ≤ 16 Q(f),
    χ(f) = Σ_{0≤d<B} C(d) = Q(Σ_{0≤d<B} τ_{2d}f) / B ≥ 0.

For different such f_t on each row t one has

    Q(Σ_t τ_t f_t) + 2 Σ_t χ(f_t) ≤ 32 Σ_t Q(f_t).

Reflect f against −g for long separations. Both diagonal
terms enter with minus signs. Summing over even displacements
keeps those signs on χ. Pay at most eight short displacements
by the ordinary second moments and combine the two parities.
Next construct the odd clover and check simultaneous use in
two directions. No separated comparison yet.

## 18:10 UTC · A clover on the active plane

[Square](../lean/oblique/WilsonShearSquare.lean),
[Clover](../lean/oblique/WilsonShearClover.lean),
[Axes](../lean/oblique/WilsonShearAxes.lean),
[Plane](../lean/oblique/WilsonShearPlane.lean) and
[Contact](../lean/oblique/WilsonShearContact.lean) passed.
The first elaborations needed a consistent carrier for multiplication,
the rotated site identity, namespace qualifiers and a power reduction.

For b=1,3 let A_ab be the signed quarter sum of the three imaginary
coordinates of the four oriented squares starting at the origin
in directions ±a and ±b. The sign is the product of the two
orientation signs. Take F=Σ_b A_2b · A_0b. The dot product is
[Tangent.contraction](../lean/oblique/WilsonPlaneContract.lean).
This is the convention of (29) with axes permuted, omitting β.
The results include gauge invariance, signs in both axes,
|F|≤2 and the following bounds for any real β and N=2B>0.

* For c on the 0,2 coordinate plane,
  E[(Σ c_x F_x)²] ≤ 1024 E[F²] Σ c_x² ≤ 4096 Σ c_x².
* For c on the 0 axis and f=Σ c_x F_x,
  Σ_{0≤d<B} |E[f τ_{2d}f]| ≤ 512 E[F²] Σ c_x²,
  where the displacement is along axis 2.

These are finite estimates without a field identification.
The proof uses both odd reflections and no unknown susceptibility.
The seven individual Lean builds reported only propext,
Classical.choice and Quot.sound. No independent provider check.
Next bound each late pair by averaging over reflection planes.

## 18:15 UTC · Separated pairs, both parities

[Support](../lean/oblique/WilsonShearSupport.lean),
[Gram](../lean/oblique/WilsonShearGram.lean) and
[Decay](../lean/oblique/WilsonShearDecay.lean) passed.
V(t)=−E[f τ_t f] for the same time-odd f. On the common two
walls the predictions at depths a,b≥4 have inner product V(a+b).
Twice its absolute value is at most V(2a)+V(2b). Sum over all
splits of t, using Σ V(2a)+χ ≤ 8 Q for any subset of [4,B−4].

    (t−7) |V(t)| + χ ≤ 8 Q,       8 ≤ t ≤ B.
    (t−7) |V_clover(t)| ≤ 32.

No sign assumed at odd separations. This is a power in lattice
units. Even for a bounded coefficient β the estimate alone
grows like mesh⁻⁷ at fixed distance for a dimension-four field
at each end. The physical gap test remains open.

Next try to remove the β² cost of the two clover coefficients
using a rotation of a single link. Its force sums both incident
time faces, whereas the clover takes a difference. Test if site
reflection and an exponential moment can bridge that discrepancy.

## 18:20 UTC · Reflection up to the wall

[Paste](../lean/oblique/WilsonShearPaste.lean),
[Haar](../lean/oblique/WilsonShearHaar.lean),
[Split](../lean/oblique/WilsonShearSplit.lean) and
[Fourth](../lean/oblique/WilsonShearFourth.lean) passed individually.
The earlier projection proof uses a buffer. Here take the full
arm up to both walls. Freeze spatial links at 0 and B, resample
temporal links with bases 0 through B−1 and spatial links at
1 through B−1. The exchange is an involutive Haar automorphism.
The product Haar reflected pair equals the second moment of the
average over the resampled links. Give spatial wall faces half
weight and absorb the arm density into the test. This proves
reflection positivity on the Wilson law even for B=1.

For a real continuous arm function X and its reflection Y,

    E[(X−Y)⁴] ≤ 2 E[(X+Y)⁴].

Apply positivity to X |X| and use the pointwise inequality in
Wall.algebra. This avoids approximating a derivative or comparing
two fourth moments by their second moments. Initial builds needed
product projections, the nonzero period and function coercions.
Next choose X as the signed change of one half of the action.

## 18:24 UTC · Bare coupling removed from the constants

[Force](../lean/oblique/WilsonShearForce.lean),
[Incident](../lean/oblique/WilsonShearIncident.lean),
[Impulse](../lean/oblique/WilsonShearImpulse.lean),
[Components](../lean/oblique/WilsonShearComponents.lean),
[Energy](../lean/oblique/WilsonShearEnergy.lean) and
[Uniform](../lean/oblique/WilsonShearUniform.lean) passed individually.
For β≥1 rotate a spatial link by two opposite SU(2) rotations
with imaginary coordinate ±y and 80β y²=1. Write Δ₊ and Δ₋
for the decreases in the action multiplied by β. The two
exponentials have expectation one by Haar invariance. Their
logarithms sum to at least −2 by
[Tangent.bounds](../lean/oblique/WilsonPlaneSignedChange.lean).
Thus E[((Δ₊−Δ₋)/2)⁴] ≤ 144.

Use just the upper arm's contribution X to (Δ₊−Δ₋)/2.
Adding its reflection gives the full quantity. Subtracting
its reflection cancels every spatial face exactly. The
remainder is β y times a difference D of imaginary coordinates
of the outgoing and incoming squares in a common frame. Hence

    β² E[D⁴] ≤ 288 · 80²,
    β² E[A_ab,j⁴] ≤ 115200,
    β² E[F²] ≤ 4147200.

For β in [0,1] the last line follows from |F|≤2. The constants
in the plane, absolute sum and distance bounds can thus be made
uniform for β F on every even torus and all β≥0. In particular

    (t−7) β² |V_clover(t)| ≤ 33177600,     8 ≤ t ≤ B.

The constants were chosen for easy estimates. This removes the
cost of the bare coefficient. No identification of a renormalized
stress tensor is used or obtained. First builds needed explicit
equalities in place of a rewrite that timed out and a conversion
between SU and the Wilson carrier. The single-link argument uses
both spatial orientations and all time faces including at period two.

Next test the loss from having only two active directions. A wall
multiplier can enter the reflection comparison. Across distinct
spatial links the score products might cancel under a single
rotation if both multipliers are independent of that link.

## 18:31 UTC · A local observable with finite covariance range

[Difference](../lean/oblique/WilsonShearDifference.lean),
[Integration](../lean/oblique/WilsonShearIntegration.lean),
[Multiplier](../lean/oblique/WilsonShearMultiplier.lean),
[Local](../lean/oblique/WilsonShearLocal.lean),
[Cost](../lean/oblique/WilsonShearCost.lean) and
[Range](../lean/oblique/WilsonShearRange.lean) passed.
For the link calculation reverse both squares inside the dot
product as in Shear.reverse_dot. The multiplier g=A_i0,j
uses the rotated link, so
a factorization ignoring its variation would be wrong.

Let S be the full signed action change above divided by y.
It is independent of y. Let J be the centered difference of g
divided by 2y, also independent of y, with |J|≤1. Use the same
orientation for both signed differences and set Z=S g + J.
The integrated remainder after replacing the exponential ratios
by their first order differences is bounded by a constant times
y² for any fixed continuous test. Taking arbitrarily small y
proves E[Z h]=0 whenever h ignores the link. All estimates are
finite. A rewrite timed out and needed an explicit congruence.
Other fixes concerned the SU carrier, integration of pointwise
differences and a sum over a translated group.

Z is local to at most 36 base sites. For all real weights c
on the torus, E[(Σ c_x Z_x)²] ≤ 37324872 Σ c_x². This uses
E[Z²] ≤ 1036802, by the fourth moments and the pointwise cost
at small β. The finite range concerns Z only. It says nothing
by itself about the range of physical correlations. Next use
Z in the comparison across the reflecting wall.

## 18:35 UTC · Spatial and four-dimensional estimates

[Restriction](../lean/oblique/WilsonShearRestriction.lean),
[Spatial](../lean/oblique/WilsonShearSpatial.lean),
[Reverse](../lean/oblique/WilsonShearReverse.lean),
[Slice](../lean/oblique/WilsonShearSlice.lean),
[Torus](../lean/oblique/WilsonShearTorus.lean) and
[Cube](../lean/oblique/WilsonShearCube.lean) passed.
First builds needed a reduction under a lambda, a qualified name
and two unused-instance fixes.

P=β D g is the forward contribution. Z+P is an upper arm
function and reflects to Z−P. For all c on the spatial slice
time zero, the same statement holds for sums of translates.
Thus E[(Σ c_x P_x)²] ≤ E[(Σ c_x Z_x)²]. A coordinate reflection
gives the other orientation with reversed sign on g. Reassembling
all terms, for any even N=2B>0 and β≥0, write F(c)=Σ c_x F_x.

* For spatial c, β² E[F(c)²] ≤ 335923848 Σ c_x².
* For arbitrary spacetime c, β² E[F(c)²] ≤ 10749563136 Σ c_x².
* For spatial c and 8≤t≤B,
  (t−7) β² |E[F(c) τ_t F(c)]| ≤ 2687390784 Σ c_x².
* Take equal weights summing to one on a t by t by t
  spatial cube. Then for 14≤t≤B,

      t⁴ β² |E[F(c) τ_t F(c)]| ≤ 5374781568.

All hold for the full clover in (29) with the stated convention.
Smearing changes the test. Even granting a match of this average
at physical distance R=t a, multiplying by a⁻⁸ still costs a⁻⁴.
A scale invariant upper bound would itself leave the problem of
strict improvement at large R. Test next whether the power four
comes from a loose last step or from missing Wilson information.

## 18:41 UTC · What the power bound cannot decide

[Profile](../lean/oblique/WilsonShearProfile.lean),
[Tensor](../lean/oblique/WilsonShearTensor.lean),
[ExampleGram](../lean/oblique/WilsonShearExampleGram.lean),
[Sharp](../lean/oblique/WilsonShearSharp.lean) and
[Barrier](../lean/oblique/WilsonShearBarrier.lean) passed.
The example is a family of comparison covariances. It does
not come from Wilson fields. Pick any t>0 and N=2B>t,
q=1−1/(2t), and for the residue n of y−x use

    K(x,y)=δ_xy − (qⁿ + q^(N−n))/(4t).

Take K in both active axes and independent copies at the
transverse sites. The covariance is positive and bounded
above by 4 times the identity as a quadratic form. In the
interior of a half period, −K(−x,y) is the sum of two
rank-one positive kernels. The absolute sum over all time
separations for a spatial test is at most twice its squared
norm in the spatial form. Yet the normalized t³ cube pair
at separation t has magnitude at least 1/(16 t⁴).

Comparison.no_uniform_eight chooses t as large as needed
and B/t arbitrarily large. The decay parameter varies with t.
There is no eighth-power estimate from just the listed matrix
conditions. Nothing here excludes stronger Wilson estimates,
tests with other subtraction or a continuum spectral constraint.
First builds needed the symmetry of equality under a conditional,
finite-set support reductions and explicit index types.

Next check the link calculation by a different implementation
and test the full Lean source set. The physical residual is
to use Wilson information beyond these matrix inequalities,
such as the gauge dynamics of the two factors at separation.

## 18:43 UTC · Checks by a second implementation and in one namespace

In /tmp/ym4d-ward.RVuf7z/independent.py a rational Hamilton
quaternion implementation differentiates the six incident faces
directly by the product rule. The first run used A_0i,j as g
against the spatial-link-first derivative A_i0,j. It failed.
The log above now specifies the reversed squares from expand_term.
Corrected the test convention while leaving its direct measurement
of F in the original orientation. The formal calculation already
reversed both squares. With this correction the rational checks
passed on nine fields at N=2,4,6 with 108 link rotation checks.
They cover gauge transformations, both reflection signs, the
tangent, the half-action relation, J and reconstruction of F.
See log/independent-first.log and log/independent.log.

The same script checks the comparison spectrum via the discrete
Fourier transform at five (N,t) pairs through N=1020. This is
a numerical diagnostic. The mathematical check uses geometric
sums at Nth roots of unity. The subtracted kernel has eigenvalue

    (1−q^N)(1−q²) / (4t(1−2q cos θ+q²)).

It is positive and maximal at θ=0 where it equals
(1−q^N)(1+q)/2 < 1. This corroborates positivity independently
of the Lean absolute row proof. Neither diagnostic replaces the
kernel checks or supplies an independent provider review.

The first combined build saw more names in scope than the
individual modules. It failed on slide and sym. Qualified the
references in Axes, Gram and Range. No change of statement.

## 18:46 UTC · Verification at debff4ca48af9d5ea6b447f1779b052fbcb02920

All 52 heat and 684 oblique sources were checked against git.
Rebuilt the exact source text of the previous 35 groups and
checked the build and replay logs, reusing the unchanged objects.
Built the 37 shear sources both individually and as ShearBatch.
All 98 selected axiom reports agreed. There were 2180 reports
in all, using only propext, Classical.choice and Quot.sound.
Fresh LeanChecker replay of ShearBatch and joint import and
signature checks passed. Scratch in /tmp/ym4d-ward.RVuf7z.
See verify.py, log/suite-first.log for the earlier failure,
log/suite-qualified.log (SHA-256
10c656be02c7d44cac91cc28f01c2ca2b70b3d399ba2c6619082b13f100b3130),
log/replay-ShearBatch.log and log/import-all.log.

Next bridge to FaceRay. A flat cube has zeros in Fourier space.
A periodized product of geometric weights has no zeros. Try to
use a cone bound on its limiting Fourier multiplier to pass from
the averaged reading at r to the point reading at 7r. Check
whether the dimension-two normalization suggested by the power
four could have any nonzero covariant stress limit.

## 18:49 UTC · A spatial average without Fourier zeros

[Geometric](../lean/oblique/WilsonShearGeometric.lean) and
[Product](../lean/oblique/WilsonShearProduct.lean) passed.
Use q = t/(1+t) and reduce the geometric distribution modulo N.
For N ≥ 2t > 0, q^N ≤ 1/3. The exact square sum is
(1+q^N)/((1+2t)(1−q^N)), at most 1/t. The product on the time
slice therefore has the same 5374781568/t⁴ bound as the cube.
Every character u has response 1/(1+t(1−u)). Fixed cast and
sum proof errors and removed two unused arguments. Next test
the three-dimensional Fourier limit, including zero frequency.


## 18:55 UTC · Local build failure and recovery

In the working tree I inadvertently used the existing name
WilsonShearMultiplier for a new calculation. Its first build
warned about an unused binder and wrote an object that imported
itself indirectly. The next Lean run hit severe memory pressure
and returned 70 without a Lean diagnostic, see
log/WilsonShearMultiplier.uoufiqva. Retry showed the same
pressure while importing the same series of objects. Checked
our own job by its log. Stopping it with TERM was denied.
Compared individual objects to the recorded hashes. Restored
the original Multiplier source byte for byte from HEAD after
checking its recorded hash. Moved the new proof to ModeLimit.
Checked the directed source graph, 43 modules, acyclic. Added
a no-overwrite test to the file helper. Rebuilding the two
objects under the single-job lock. No collision was committed.

## 18:57 UTC · Finite Fourier checks

[Fourier](../lean/oblique/WilsonShearFourier.lean) passed.
The product response has no zeros. Independent autocorrelation
calculation from the weights compared to the sine formula
1/(1+4t(t+1)sin²(πm/N)) over every 2 ≤ N ≤ 64, 1 ≤ 2t ≤ N,
0 ≤ m < N. Maximum absolute error below 4e-15 in 44208 cases.
The continuum cone inequality also held for 64000 test vectors
at its energy boundary. Numerical checks only. See filter.py
and log/filter-check.log in scratch. The retry still holds
the compiler lock. Moved its bad object out of the import path.

## 18:59 UTC · Continuum consequences conditional on matching

Interrupted the pending retry via the session. Original
Multiplier and [ModeLimit](../lean/oblique/WilsonShearModeLimit.lean)
passed individually with no warnings. The new calculation
covers roots of unity with complex exponents z tending to
zero and t z tending to i r k in each spatial direction,
including the zero mode. The squared response tends to
1/∏ᵢ(1+(r kᵢ)²). It does not pass an interacting measure
through the limit.

[Cone](../lean/oblique/WilsonShearCone.lean) adds measurable
three-momenta with |k| ≤ E to FaceRay.Data. Let M(r) be its
heat integral divided inside by that product. The cubic
Taylor lower bound gives 1+x² ≤ exp |x|. By the cone and
Cauchy–Schwarz the product is at most exp(2rE), improving the
proposed time 7r to 3r. Lean checked V(3r) ≤ M(r) ≤ V(r),
and [Reading](../lean/oblique/WilsonShearReading.lean) gives
H(4r) ≤ 4 M(r). No estimate at a zero of a Fourier mode is
required. The limiting variance still needs identification.

[Ultraviolet](../lean/oblique/WilsonShearUltraviolet.lean)
uses D ≥ 6V from shell positivity. The first moment and a
supporting line at 3 give V(r/2) ≥ 20 V(r). Thus if V is
positive anywhere, r⁴ M(r) is unbounded near zero.
[Refinement](../lean/oblique/WilsonShearRefinement.lean)
turns the lattice bound into a necessary condition for that
match at all positive distances. With mesh a and field ZβF
one MUST have Z²a⁴ → ∞. In particular the bound supplied
by the contact estimate necessarily diverges. This does not
exclude Z of order a⁻⁴. Fixed the measurable division and
power rewrites. All these files passed individually.

[Criterion](../lean/oblique/WilsonShearCriterion.lean)
passed. With Rotation, D ≥ 6, curl identification, the
initial W bound and the stated finite list of matching and
price tests, every positive energy is ≥ 1/(4 R(j+2+m)).
This uses the whole energy set of Axis. No such match,
price bound or physical Rotation has been proved. Next
eliminate the field calibration from the test by comparing
consecutive spatially averaged lattice readings.

## 19:03 UTC · Relative test and converse

[Ratio](../lean/oblique/WilsonShearRatio.lean) and
[Drop](../lean/oblique/WilsonShearDrop.lean) passed. Write X(n,j)
for the bare β² times the absolute shear pair of Product on
refinement n at time t(n,2^j). Ask whether for each sufficiently
late j, at arbitrarily fine n,

    256 (j+2) X(n,j+1) ≤ (j+1) X(n,j).

Here n can depend on j and the comparison itself has no Z.
Adjacent only needs a common nonnegative multiplier sequence
for each pair of scales, allowed to change between pairs.
With those limits, the test forces (j+1) R(j)^8 M(R(j)) to
decrease on the tail. This suffices under Rotation with D ≥ 6
and the curl identification. No division by a lattice value.

[Atom](../lean/oblique/WilsonShearAtom.lean),
[Edge](../lean/oblique/WilsonShearEdge.lean) and
[Equivalence](../lean/oblique/WilsonShearEquivalence.lean)
passed individually. If the law is nonzero and positive
energies are ≥ δ almost everywhere, then
M(2r) ≤ exp(−rδ) M(r). A possible term at zero costs at
most V(t) for every late t, arbitrarily small by half.
Thus a gap and support in the Axis energy set imply the
comparison for every sufficiently fine n at each late j.
Together these are an equivalence conditional on the stated
inputs. Corrected exponent rewrites, theorem arguments and
division monotonicity in the course of verification.

Next bound the ratio from finite Wilson positivity alone.
Can even separated readings be proved nonincreasing when
the spatial geometric law is widened as well? What is the
cost of changing that law without advancing time?

## 19:07 UTC · Exact spatial part of a doubling on Wilson lattices

[Resolvent](../lean/oblique/WilsonShearResolvent.lean) proves
(1+s)w_s(x) − s w_s(x−1) = δ₀(x), including the wrap.
[Widen](../lean/oblique/WilsonShearWiden.lean) translates
the source. If X and Y are averages at lengths s and t in
one coordinate and the same lengths elsewhere, then
U(tY−sX) = (t+1)Y−(s+1)X for the corresponding shift U.
Writing V for the signed reflected quadratic form at fixed
separation, translation invariance gives exactly

    (t−s)(V(X)−V(Y)) = (s+t+1)V(Y−X).

For s<t at even separation 2a with 4 ≤ a ≤ B−4, positivity
on both Y−X and tY−sX gives V(Y) ≤ V(X) and
s(s+1)V(X) ≤ t(t+1)V(Y). Thus for s ≤ t ≤ 2s each
direction costs at most 4. [Balance](../lean/oblique/WilsonShearBalance.lean)
and [Factor](../lean/oblique/WilsonShearFactor.lean)
prove the factor 64 on all three axes together. Actual
finite Wilson result, all β. All four individual builds
passed after correcting wrap arithmetic, shift reindexing
and qualification of names. Next compute the time loss as
a sum of squares on one common pair of reflecting walls.

## 19:10 UTC · A sum of squares at fixed spatial width

[Rectangle](../lean/oblique/WilsonShearRectangle.lean) and
[TimeLoss](../lean/oblique/WilsonShearTimeLoss.lean) sum
the discrete second differences over a (b−a) by (B−a−b)
rectangle for 4 ≤ a ≤ b ≤ B/2. Each entry is Q of the
difference between two predictions two steps apart.
On the closing wall the time argument reverses. The exact
sum L equals 2(V(2a)−V(2b)) for the same odd observable.
[Squeeze](../lean/oblique/WilsonShearSqueeze.lean)
gives 2Y ≤ 2X−β²L ≤ 128Y and Y ≤ X, using the width
2a for L and letting X,Y be the bare samples at 2a,2b
with their respective widths. Requires b ≤ 2a. Thus even
256Y ≤ X requires a loss of at least 3/4 of the initial
pair at fixed width.

[LossTest](../lean/oblique/WilsonShearLossTest.lean) and
[LossConverse](../lean/oblique/WilsonShearLossConverse.lean)
passed. Losing at least 511/512 of the initial pair at
arbitrarily fine n for each late j suffices conditionally.
It is necessary with nonzero law, energy support and even
mesh alignment as specified. Extended strict_drop in
Equivalence to any fixed real factor and reused it. All
these checks passed individually after fixing a missing
period argument. Next test the geometric ratio itself on
the earlier comparison matrices. A limit of the argument
at a single doubling must be distinguished from the
behavior of the actual refining Wilson sequence.

## 19:13 UTC · Comparison result for the actual choice of weights

[Density](../lean/oblique/WilsonShearDensity.lean) independently
lower bounds the geometric square mass by 1/(2t+1) by summing
the difference of squares of (t+1)w and its shifted t w.
[Filtered](../lean/oblique/WilsonShearFiltered.lean) uses the
previous tensor covariances, with parameter d and the three
geometric weights of length t. Let X(t) be the negative pair
at time t. Then [Slow](../lean/oblique/WilsonShearSlow.lean)
and [Window](../lean/oblique/WilsonShearWindow.lean) give

    2d t³ X(t) ≤ 1,     2d t³ X(2t) ≥ 1/216

for t ≥ 2, d ≥ 32t and 2t < N. Hence X(t) < 256 X(2t).
For arbitrary L and period ratio choose d=32L+1 and even N
larger than both 4L and ratio times L. A single covariance
fails every such test on 2 ≤ t ≤ L. This is a limitation of
the matrix estimates. It is neither a Wilson example nor a
matched continuum law. Individual builds passed after sum
simplification, power arguments and unused binder fixes.
Next isolate how much more decay is already forced by the
continuum shell slope and relative matching.

## 19:16 UTC · What shell positivity buys and where the target is sharp

[Bisection](../lean/oblique/WilsonShearBisection.lean) and
[Sixth](../lean/oblique/WilsonShearSixth.lean) passed. For
positive V, a supporting line with exponent 6(v−u)/v and
the lower slope 6 bound the increase of log(r^6 V(r)) on
[u,v] ⊂ [x,y] by 6(v−u)^2/x². Repeated bisection kills
that error. The zero case follows separately. This gives

    y⁶ V(y) ≤ x⁶ V(x) for y ≥ x > 0,
    y⁶ M(y) ≤ (3x)⁶ M(x) for y ≥ 3x > 0.

[Ten](../lean/oblique/WilsonShearTen.lean) passed. With a
nonzero spectral law and Adjacent, every late block of ten
doublings contains one step with 32 X(n,j+1) < X(n,j)
for all sufficiently fine n. Indeed 3^6 < 2^10. The choice
of step precedes the refinement limit. This result needs
neither a physical Rotation nor a gap. It is much too weak
for the factor above 256 on every late step.

[Endpoint](../lean/oblique/WilsonShearEndpoint.lean) passed.
For any fixed v in the closed spatial unit ball set k = vE in
[Control](../lean/oblique/WilsonControl.lean). Changing
variable x ↦ r x against its x⁷ dx law gives r⁸ M(r)=M(1)>0.
Thus 256 M(2r)=M(r) exactly in a gapless example with all
the listed numerical shell and charge hypotheses, even on
nonzero rays. There is no signal of a strict saving at the
endpoint from just these hypotheses. No adjacent Wilson
matching, field theory or full Lorentz symmetry is asserted
for the example. Fixed a redundant tactic and an unfolding
error in the bisection argument. Next combined verification.

## 19:18 UTC · Verification at dc84c8c4af17d23935ee37fbefd8213189738260

The complete scoped heat and oblique check passed, now 767
sources. Combined ShearBatch, fresh kernel replay and all
68 individual imports together agree on 185 new declarations,
2267 total axiom reports, standard three axioms only. Same
reuse of earlier groups as at debff4ca. Scratch log/suite-shell.log,
SHA-256
4be16091f0aa03f138a8eb694a84044590ca140111e57f1f7a1ada82ca9ea5b5.
A separate exact-rational implementation in rect.py checked
502 rectangles using the rank-two vectors directly and 36
pairs of geometric weights via direct covariance sums.
See log/rect.log.

Remaining difficulty with Adjacent. The above weights have
infinite tails and depend on distance. Distributional
convergence on smooth compact supports alone does not
directly give this matching. Try one fixed compact probe
instead. At low energy a fixed positive probe sees the
stress if the forward cone holds. The omitted energies
could cost exponentially little. The earlier smooth tests
in WilsonTimeSmear and WilsonTimeGrid use scale-dependent
separated grid sums. Seek a fixed translated mark, including
time smearing, with its own exact finite Wilson estimate.

## 19:22 UTC · A single compact spacetime probe

[Probe](../lean/oblique/WilsonShearProbe.lean) uses any probability
shape on depth [0,1/2] and spatial ℓ¹ ball of radius 1, taking
the spatially even part. In particular it allows a smooth
nonnegative compact test. Write A(z) for the shape average of
exp(−sE) cos(x·k). Then |A| ≤ 1, and A ≥ 1/4 at E ≤ 1. No
extra measurability premise on the energy. With D(r) the heat
integral of A², [Detection](../lean/oblique/WilsonShearDetection.lean)
gives D(r) ≤ V(r) and V(2r) ≤ 16 D(r) + exp(−r)V(r).
This time even Fourier zeros are allowed outside the low cone.

[ProbeDecay](../lean/oblique/WilsonShearProbeDecay.lean)
and [ProbeGap](../lean/oblique/WilsonShearProbeGap.lean)
show that R^8 D(R) tending to zero on the dyadic tail is
equivalent to Gap under Rotation, exponent at least 6, curl
identification and spectral support. Support is used only for
necessity. Even the zero measure is covered. Individual checks
passed after an almost-everywhere equality proof and removal
of an unused simp argument. Next try to use convergence of
mixed matrix elements in place of norm convergence on Wilson
blocks. Do not assume a given clover implements the stress.

## 19:24 UTC · Weak matching with arbitrary comparison states

[ProbeGram](../lean/oblique/WilsonShearProbeGram.lean)
establishes the mixed Wilson formula on common walls for
arbitrary odd sources at each time and different block
depths. The sum of mixed pairs at times a+b+i+j with minus
sign is the inner product of the two predicted blocks.
[ProbeLattice](../lean/oblique/WilsonShearProbeLattice.lean)
uses the same block at each separation on a given refinement,
with an explicit constructor for the normalized clover.
[ProbeWeak](../lean/oblique/WilsonShearProbeWeak.lean) needs
a vector of squared norm D(R j) approximable by vectors w
for which the mixed pair and the w self pair have the right
limits. The lower estimate follows from 2⟨ξ,w⟩−‖w‖² and
closure. No convergence of the unknown self pair is needed.
A separate upper estimate Small still has to be proved.
Individual builds passed after a cast repair.

New test. For the same finite source at all times use the
Gram inequality to push a fixed-lag contraction backward.
This could replace the entire late list by arbitrarily late
individual drops, provided the anchor and drop hold at the
same refinements. Retain the zero and finite-period cases.

## 19:28 UTC · One late measurement on each of selected lattices

Changed the sampling heights for Probe to multiples of
s(n)=floor(t(n,1)/2), with 2a(n)s(n)→1. Thus lag k has
separation 2ks in lattice units. Checked the rounding limit
and rebuilt ProbeLattice and ProbeWeak. For a block X fixed
on that refinement at every lag, let G(k) be its reflected
pair. [ProbeLag](../lean/oblique/WilsonShearProbeLag.lean)
uses positivity on the difference of predictions at lag
indices i+2 and i with coefficients 1,−κ. This gives

    G(i+2) − 2κG(i+1) + κ²G(i) ≥ 0.

[ProbeChain](../lean/oblique/WilsonShearProbeChain.lean)
shows that if G(1) ≤ C, 0 < κ < 1 and at a single late m

    G(m+1) ≤ κ G(m)  or  G(m+1) ≤ C κ^m,

then G(k) ≤ C κ^(k−1) at every 1 ≤ k ≤ m provided
s(n) ≥ 4 and (m+1)s(n) + depth + 4 ≤ B(n)+1.
In fact if the second alternative holds and G(m) exceeds
its exponential allowance, the first alternative follows.
Thus a backward step never needs division by a small value.
The initial proof with only the first alternative was
strengthened to allow both. A loose absolute tolerance
tending to zero would be the wrong test for a massless tail.

[ProbeCriterion](../lean/oblique/WilsonShearProbeCriterion.lean)
proves sufficiency conditional on Weak, Rotation with
exponent ≥ 6, and curl identification. For each lower
cutoff on m require arbitrarily fine n admitting one such
m, with the same κ,C throughout. The late m can depend
on n. The argument passes only fixed early distances to
the limit. [ProbeConverse](../lean/oblique/WilsonShearProbeConverse.lean)
proves necessity under full matching at the positive integer
translates of the one probe and spectral support. In that
case take κ=exp(−δ/2) for any lower energy edge δ and use
the exponential alternative with strict slack. Fixed induction
dependence and positivity arguments. All individual checks
passed. No lower bound on the observed Wilson contraction
uniformly in the refinement has been obtained.

## 19:32 UTC · Verification at 896078703427172d6edfa62b508f4806b7a96903

Full scoped suite passed. Matched all 52 heat and 726 oblique
sources to git, reused the unchanged 35 groups as described at
debff4ca and rebuilt the combined ShearBatch. All 79 new modules
passed individually and imported together. The 220 new axiom
reports agree in both builds. All 2302 reports use at most
propext, Classical.choice and Quot.sound. Fresh combined
LeanChecker replay and joint signature check passed. This
covers heat and oblique only. Scratch paths under
/tmp/ym4d-ward.RVuf7z with SHA-256 follow.

    fc77105dab2b25c25c1ac885b3e7cf1a2cfc56540d63546c92c89051054c121f  log/suite-probe.log
    89cf26aad830dc858c1d40c3a59037114ee4e5d5f5b34bbd1997b9cb38e8ab7e  log/replay-ShearBatch.log
    62a98cd2f61fce494ceb8c75818cb16375070b2430137b9f0c4e7930ac8c08fc  log/import-all.log
    a2ff2907f6604e53cf70aeee3d2a482bf0d81480b51f46ff10a792415d51a200  out/ShearBatch.lean

In lag.py a separate implementation expanded the two by two
moment minors by a Vandermonde formula, including zero and
growing modes. Checked 10206 identities by exact arithmetic.
Of 87480 choices of weights, constant, ratio and last lag,
77403 failed both tests, 4497 passed only the absolute one,
none passed only the fractional one and 5580 passed both.
All passing examples obeyed the full early envelope. See
log/lag.log. These are diagnostics on moment sequences.
They do not establish any decay property of the Wilson measure.

## 19:34 UTC · Test a fixed range of physical separations

The diagonal test still needs information from arbitrarily
large Wilson boxes in physical time. Try a calculation using
only translates at separations in [1,3]. A naive replacement
of x by 1−c(1−x) has large absolute value at x=0 for c>2.
Use F(x)=(2x−1)² instead. Its j-fold iterate has degree 2^j,
maps [0,1] into itself, fixes 1 and has derivative 4^j there.
With N=n·2^j, seek to prove

    (iterate(F,j,exp(−E/(2N))))^(2n) → exp(−2^j E).

Then the squared norm of a signed combination of translates
within one half unit could recover arbitrary late readings.
Compare its norms at separations one and two for a fixed
fractional drop. Take the refinement limit first at each
fixed polynomial. No stability in polynomial order is expected.
Decisive test for this route is whether both the matching and
the proposed finite inequality can use the fixed interval,
without assuming anything about an unknown late Wilson pair.

## 19:35 UTC · Sharper plan, no second limit

Use t=2^j, h=1/(2t⁵), f=F^[2j], c(x)=f(x)^(2t²).
Then c has degree at most 2t⁴. All evaluations of the
ordinary pair use times 1+i h in [1,1+1/t], with only
one accumulation point over the sequence of tests.
At E≤t expect

    exp(−2tE) ≤ c(exp(−h E)) ≤ exp(−tE).

Use F(x)≤x⁴ for x≥1/2. The loss 1−F(x)≤4(1−x)
should keep every iterate in that range and give the
lower estimate. At E>t pay exp(−t/2) V(1/2) instead.
This would make it sufficient to match short pairs,
at fixed j before passing to growing j. Seek a criterion
using ratios within each grid so a common normalization
can cancel when the limiting probe is nonzero.

## 19:38 UTC · Extrapolation from a shrinking neighborhood

[LocalTime](../lean/oblique/WilsonShearLocalTime.lean),
[LocalBand](../lean/oblique/WilsonShearLocalBand.lean),
[LocalSignal](../lean/oblique/WilsonShearLocalSignal.lean),
[LocalError](../lean/oblique/WilsonShearLocalError.lean)
and [LocalDecay](../lean/oblique/WilsonShearLocalDecay.lean)
passed individually. Write p(x)=f(x)^(t²), c=p² and
b_i=[x^i]p. The form

    Y_j = Σ_{0≤i,k≤t⁴} b_i b_k D(1+(i+k)/(2t⁵))

equals the integral of exp(−E) A² c(exp(−hE)) for the one
fixed probe of amplitude A. At low energy the planned
bounds hold. At all energies 0≤c≤1. With
ε_j=exp(−t/2) V(1/2), Lean verifies

    D(4t) − ε_j ≤ Y_j ≤ D(t) + ε_j.

In particular t⁸Y_j→0 iff t⁸D(t)→0 along t=2^j. This
calculation uses neither an analytic extension premise nor
a limit of increasingly many lattice samples at once.
Removed an unused premise, an excess tactic and an unfolding
error. Next check actual lattice heights, finite positivity
and the precise passage through refinement.

## 19:40 UTC · Finite Wilson realization and the sparse question

[LocalGrid](../lean/oblique/WilsonShearLocalGrid.lean) and
[LocalSquare](../lean/oblique/WilsonShearLocalSquare.lean)
passed individually. Use lag 2s(n) + i L.t(n,h) with the
same integer tick for every term of a fixed grid. The pulse
fits on common walls eventually. Its form is exactly Q(Y)
for the signed sum Y of conditional predictions. In
particular it is nonnegative despite cancellation.

Try to weaken the required number of successful orders.
At a chosen dyadic charge radius S compare the majorant
directly at heat times u below one, between one and 16t
and beyond 16t. In the middle use u⁸Q(u) bounded from
the sixth power law, so the cost is at most a constant
times t⁴/S² when D≥6. In the last range expect a cost
of order S² t⁶ V(8t). Try S=2^m t², m fixed from the
early cost. Thus a single sufficiently small t¹⁰ Y_j
could give an explicit exclusion interval. This would
give a sparse relative test without using a long lattice
time or an exponential threshold.

## 19:44 UTC · An explicit lower energy bound and sparse local test

[LocalCharge](../lean/oblique/WilsonShearLocalCharge.lean),
[LocalEdge](../lean/oblique/WilsonShearLocalEdge.lean),
[LocalSparse](../lean/oblique/WilsonShearLocalSparse.lean),
[LocalTest](../lean/oblique/WilsonShearLocalTest.lean) and
[LocalConverse](../lean/oblique/WilsonShearLocalConverse.lean)
passed individually. Use Rotation J for the energy axis A
with exponent D≥6 and the same curl and cone data as before.
Choose m with

    max(J.B,2 V(1/2) 16⁴) ≤ floorW(J) 2^(2m).

By single_edge, if t¹⁰ V(8t) ≤ floorW(J)/(128·8⁶·2^(2m))
at t=2^j, then every positive energy is at least
1/(4·2^m t²). For u<1 the majorant proof needs the full
power 2D. The attempt to replace it by 12 used the wrong
inequality direction there. For 1≤u≤16t one can use power
12, and for 16t≤u power 8. The last two estimates use
u⁸Q(u) ≤ 128 x⁶ V(x) at 2x≤u, by the support line and
the sixth power bound. By filtered_edge the same exclusion
holds with V(8t) replaced by 16 Y_j + 17 ε_j.

Let G(n,j,i) be the reflected pair on the above grid. Let
Y(n,j) be the same form as Y_j applied to G(n,j,·).
For all sufficiently large fixed j, assume a nonnegative
common multiple w(n,j) of these pairs tends as n→∞ to the
corresponding continuum probe values for i=0,…,2t⁴.
The condition Wins asks for arbitrarily large j, each
admitting arbitrarily fine n, with

    t¹¹ Y(n,j) ≤ G(n,j,0).

No division or matching at late separations. The successful
refinements can be different at every j. This condition
implies Gap A. Conversely, given spectral support and
D(1)>0, Gap A implies eventual success in j and then n.
Fixed a missing include, a variable power simplification
and beta reduction in the sum limit. This is a conditional
reduction. Both matching and the finite inequality remain
open. Test next the sensitivity to small growing modes.

## 19:46 UTC · Why the order of limits matters

[LocalGrowth](../lean/oblique/WilsonShearLocalGrowth.lean),
[LocalWrap](../lean/oblique/WilsonShearLocalWrap.lean) and
[LocalOrder](../lean/oblique/WilsonShearLocalOrder.lean) passed
after limit, rewrite and positivity proof fixes. For comparison,
put L_n=1+2^n log 2 and g_n(r)=exp(−r)+exp(r−L_n). On the
interval from zero to L_n this is symmetric under reflection
about L_n/2. Its Hankel form is a sum of two nonnegative
squares. It tends to exp(−r) at every fixed r. At all large
fixed j it eventually passes the test as n→∞. On n=j≥1
it always fails. Indeed the exponentially small return mode
in the short grid has response at least exp(t log 2), by
the tangent inequality at one and Bernoulli's inequality.
The filtered value is then at least one. This is a moment
example only. It has no Wilson or stress realization here.
An exact finite inequality for one growing order at each
refinement would need an additional argument before using
gap_iff_wins.

## 19:48 UTC · Verification at 82b435203bc807253fa0c932b4dd10fe056d5d17

The scoped suite passed for 52 heat and 741 oblique files.
Same baseline groups and receipts as at debff4ca. All 94
new modules passed individually and imported together.
Fresh combined compilation and LeanChecker replay passed.
The 259 new axiom reports agree with the individual runs.
2341 reports overall, same standard three axioms. Paths
under /tmp/ym4d-ward.RVuf7z with SHA-256 follow. The
previous replay log, joint import log and batch source at
89607870 have copies under probe/.

    1659fea77cca07205b0add3a644963c0bf2bfcc51a0a612ede0bb491b8dbfad4  log/suite-local.log
    89cf26aad830dc858c1d40c3a59037114ee4e5d5f5b34bbd1997b9cb38e8ab7e  log/replay-ShearBatch.log
    89fd4968a10c1791e5938434ca6ace540425ea6e6a6ae8ccd8804296f43e43fb  log/import-all.log
    c49246a05c5f3bbf0abbfbdffadf236a07a48368915d29d51b0ffbe4c6b31996  out/ShearBatch.lean

Separately short.py formed the bend coefficients by binomial
expansion of the real part of (√x+i√(1−x))^(2t²), then
rescaled and raised to t². On orders zero through two, exact
arithmetic checked 219 identities, 195 comparisons in the
low band and 24 growing modes. See log/short.log. The sum
of the absolute values of the pulse coefficients takes 620
bits already at order two. Try to control the complete form
directly in the Wilson law with no charge for the individual
coefficient sizes. An upper bound at long lattice separations
might then suffice under the short grid matching premise.

## 19:50 UTC · Transfer polynomial inequalities through common walls

For a grid with even lattice spacing write x for translation
through half a tick. Try the polynomial, nonnegative for
every real x if the E<0 case is also controlled,

    exp(−t/2) + x^(2(b+M)) − x^(2b) p(x²)²,

where b=t⁵ and M=2t⁶. Against a positive Hankel form
starting b ticks before distance one, the middle term is
the pair at distance 1+t. This would replace the whole
signed form by two ordinary readings even before taking
limits. Need all real x, a degree budget and common walls.
[Minimum](../lean/oblique/WilsonShearMinimum.lean) passed.
Peel off the minimum of a nonnegative real polynomial and
divide out a double root. This permits induction using only
positivity of the moment functional on squares. Fixed syntax
of a typed existential.

## 19:53 UTC · An unconditional long to short Wilson bound

[Positivity](../lean/oblique/WilsonShearPositivity.lean) and
[Moment](../lean/oblique/WilsonShearMoment.lean) passed.
The polynomial functional is specified on monomials by
g(i). Its nonnegativity on squares of degree ≤d in the
base polynomial suffices on every nonnegative polynomial
of degree ≤2d. The minimum argument carries a polynomial
square factor through the induction. No finite-volume
transfer diagonalization is used.

[Spectral](../lean/oblique/WilsonShearSpectral.lean),
[Envelope](../lean/oblique/WilsonShearEnvelope.lean) and
[Hankel](../lean/oblique/WilsonShearHankel.lean) passed.
For y=x²>0 split by t⁴ log y ≥ −1/2. There p(y)²≤y^M,
including y>1. Below that threshold y^b≤exp(−t/2)
and p(y)²≤1. Zero is direct. The proposed polynomial
has degree at most 2(b+M). For lattice half tick l and
g(i) at lag 2a+i l with a≥4, the common walls need
a+(b+M)l+depth+4≤B+1. The weighted sum on the grid of
g(2b+2i) is then at most g(2(b+M))+exp(−t/2)g(0).
Fixed degree, logarithm and monomial lemma uses.

Next try grids with s=2b l and tick 2l, so ordinary lags
are exactly 1/2 and 1+t in units of 2s. With a bound on
the earlier pair, a single relative late drop might now
suffice under just short matching. The absolute bound
on the actual Wilson late pair is still the hard step.

## 19:55 UTC · Signed coefficients eliminated from the Wilson upper bound

[Aligned](../lean/oblique/WilsonShearAligned.lean),
[Late](../lean/oblique/WilsonShearLate.lean) and
[Near](../lean/oblique/WilsonShearNear.lean) passed after
qualifying Moments.row and repairing an integer inequality.
Let G(r) be the ordinary reflected block pair at lag 2rs.
For s≥8, s=2t⁵ l and lattice tick 2l, if the block fits at
(1+t)s with four spare sites, ordinary gives

    0 ≤ Y(n,j) ≤ G(1+t) + exp(−t/2) G(1/2).

Here the upper inequality is ordinary. The lower one uses
the same common walls as as_square, which states eventual
positivity for each fixed order. The spacing is automatic
eventually on clocks reading 2^(n−k) at each 2^(−k).
No continuum data entered the finite upper inequality.

With these clocks, [gap_of_late](../lean/oblique/WilsonShearNear.lean)
uses the short matching Grids and the continuum charge,
curl, spectral and cone data for sufficiency. Seek constants
0<κ<1 and C, independent of the mesh. At arbitrarily fine
n seek a single arbitrarily late m with room on the torus,

    G(1/2) ≤ C G(1), and
    G(m+1) ≤ κ G(m)  or  G(m+1) ≤ κ^m G(1).

The half comparison is required with either alternative.
No normalization or absolute bound on G(1) is needed.
The backward recursion applies to this same block. For
fixed j it supplies G(1+t) ≤ κ^t G(1) when m≥1+t.
The moment argument now supplies Wins without matching
G(1/2), G(m) or G(m+1). This leaves the actual uniform
relative drop and the half comparison open.

## 19:57 UTC · Verification at 908caf01620ffe3fe279f21e6d75e634c283be76

All 52 heat and 750 oblique files checked with the same
reuse as at debff4ca. The 103 new modules passed separately,
as one combined source with kernel replay, and imported together.
All 280 new reports agreed, 2362 overall, standard axioms only.
Independent offsets.py used a linear Chebyshev recurrence,
tested 200 mesh offsets and 84 rational mode inequalities
including negative and growing parameters. Checked 61 of
these also by direct weighted sums. See log/offsets.log.
Paths under /tmp/ym4d-ward.RVuf7z with SHA-256 follow.
The previous replay, import and source copies are in local/.

    7adc7f1b4891c021a397fe978c2730c9304c1c049a3ed05b012ff46f66439547  log/suite-near.log
    89cf26aad830dc858c1d40c3a59037114ee4e5d5f5b34bbd1997b9cb38e8ab7e  log/replay-ShearBatch.log
    1cbb4ee94f3b5aab1043047d0ce1ec5caeb7bd0e8dc83f5e6efe6186a757db95  log/import-all.log
    2011b347929c67537cfd3fdf25e7b186657e06db7673d4f12a5641c10bb826ba  out/ShearBatch.lean

New test to remove G(1/2) completely. The high energies
below the transfer threshold y≤exp(−1/(2t⁴)) have
1−y^(t⁴/16) bounded below. Instead of spending the earlier
pair on them, try a multiple of (1−y^(t⁴/16))^12. Its
expectation is a finite difference within the same short
table. In the limit it should cost O(t⁻¹²) by the spectral
law at time 1/2. This would leave a purely relative late test
with no other Wilson bound.

## 20:00 UTC · No half-distance hypothesis

[Penalty](../lean/oblique/WilsonShearPenalty.lean),
[Correction](../lean/oblique/WilsonShearCorrection.lean)
and [Internal](../lean/oblique/WilsonShearInternal.lean)
passed. At j=k+1 let t=2^j and d=t⁴/16. For x≥0,
Lean bounds p(x)² by x^(2t⁶)+[64(1−x^d)]^12.
For the second summand use 1−x^d≥1/64 when
x≤exp(−1/(2t⁴)). Its degree 12d fits in 2t⁴.
The Wilson bound becomes

    Y(n,j) ≤ G(1+t) + Σ_i c_i G(n,j,i),

where the c_i are the coefficients of that second
summand. It uses the same grids as before.

[Twelfth](../lean/oblique/WilsonShearTwelfth.lean),
[Budget](../lean/oblique/WilsonShearBudget.lean) and
[Single](../lean/oblique/WilsonShearSingle.lean) passed.
For each fixed j match all the short pairs with the same
weight. The matched correction is at most

    4¹² · 12! · V(1/2) / t¹².

Indeed 64(1−exp(−E/(32t)))≤2E/t. Use half of the heat
weight exp(−E) to pay for E¹². This is continuum heat
finiteness only. No assumption on the Wilson pair at
half distance or on the normalization at one.

Keep the aligned clock, short matching Grids, stress
data, cone, curl, Rotation with D≥6 and physical Axis.
Either of the following sufficient Wilson tests remains
to be proved for an actual sequence.

* Thin. For arbitrarily large j, for arbitrarily fine n,
  t¹¹ G(1+t) ≤ G(1).
* Single. There is 0<κ<1 such that for every lower
  cutoff b on m there are arbitrarily fine n admitting
  m≥b with room and either G(m+1)≤κ G(m) or
  G(m+1)≤κ^m G(1). No half comparison. Single implies Thin.

The two readings in Thin are ordinary reflected pairs
at lags 2s and 2(1+t)s. The successful n can depend
on j. Only the short table is matched. The proof never
interchanges the order and refinement limits. Corrected
an inverse lemma, positivity, an algebraic simplification
and an extra tactic. Renamed the intermediate polynomial
file Correction before any imports or commit.

## 20:02 UTC · Verification at 701136ace1c12215823b8a82ad58e5e3853ac2a6

Full heat and oblique suite passed. Checked 52 heat and
756 oblique sources against git. The 699 unchanged files
in the previous 35 groups used their matching grouped text,
builds and replay logs. All 109 new modules passed individually
and together. A fresh LeanChecker replay of the combined source
passed. A joint import checked all 296 selected new signatures.
The individual and combined axiom reports agree. All 2378
reports use only propext, Classical.choice and Quot.sound.
This was a check with the same Lean kernel, with no external
provider review. No monorepo build, PR or external publication.

Scratch logs and scripts are local to /tmp/ym4d-ward.RVuf7z.
The previous replay, import and source copies are in near/.
SHA-256 for this run follows.

    44427ed3e1bc6ec754fc0e8166646944a64514fea6fd2ded6177657884645928  log/suite-single.log
    89cf26aad830dc858c1d40c3a59037114ee4e5d5f5b34bbd1997b9cb38e8ab7e  log/replay-ShearBatch.log
    6c95391c94b22c1aa8877b70f3528ab78f9ec8738704bdcc4f76bdbdac99f944  log/import-all.log
    6137a857831d32fd703c38511f6ba1b6acf19d3fd7f289faf9033cdb4b8c24dc  out/ShearBatch.lean
    9fe7f727c5bb365fd7a25ad066f3a4fc1e5efc2bfbbef845a0ac418b09f89583  log/twelfth.log

In twelfth.py an independent direct differencing calculation
checked 158 rational examples against the polynomial and
the long pair. In 59 of those the long pair alone was too
small. Checked 132 heat bounds in the decaying range. These
are diagnostics. The proof of the inequalities is in Lean.

For an individual rebuild use Lean 4.33.1 with Mathlib
and the sa-ym4-lean-3932084a fixture as in the
[plane verification](gap--plane.md#verification-and-open-work).
Prepend a fresh output directory to LEAN_PATH. In local import
order over lean/heat and lean/oblique, compile each source f
with basename m without extension using

    lean -R "$(dirname "$f")" -o "$out/$m.olean" "$f"

The local launcher supplies -j1 and -M 7000. The final theorem
is ObliqueWilson.Time.Shear.Probe.LocalTime.gap_of_thin.
Read the signature with its named hypotheses. An axiom report
tests proof dependencies and does not discharge hypotheses.

## Remaining decisions

1. Seek a bound on the ratio of the two ordinary, reflected
   Wilson readings in Thin for a common, physically matched
   block. The candidate is the spatially even compact smear of
   the clover. One possible attack is to estimate the norm of
   its conditional prediction at (1+t)s directly against the
   norm at s. The [common-wall identity](../lean/oblique/WilsonShearProbeGram.lean)
   fixes the squared norm and the sign. A gain of t^(−11/2)
   in norm would suffice on the specified subsequences. It
   must come from the dynamics. No such estimate is known here.
2. The link integration by parts made the auxiliary variable Z
   orthogonal outside a finite neighborhood. The stress contains
   an additional term. Transferring the variance bound by
   reflection leaves the fourth power estimate. Even exact
   positivity and finite Gram identities permit slow moment
   tails. For example the [control](../lean/oblique/WilsonControl.lean)
   has V(r)=1/(3r⁸), for which t¹¹V(1+t)/V(1) grows without
   bound. The [return example](../lean/oblique/WilsonShearLocalOrder.lean)
   separately shows the danger of growing the grid and volume
   together. Neither comparison is a Wilson counterexample.
   Further changes of polynomial weights alone give no proof
   of the needed Wilson decay.
3. Even a proof of Thin needs actual short-scale matching and
   the charge hypotheses in the same theory. No construction in
   this work establishes those inputs, the Wightman axioms, the
   full curvature field correspondence or the required
   short-distance laws. This is a checkpoint on the shear
   route. The full Yang–Mills problem remains open here.
