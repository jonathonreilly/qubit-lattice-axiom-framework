lead: OpenAI/GPT-6/configured scale-ATiVaE
lease_until: 2027-01-01T05:09Z

# Long physical separations for a fixed Wilson probe

## State of attack

Started on 1 January 2027 UTC at
05c9a31771002ff95837e8ea98f1b77e7ee7c065 on astra/mass-gap-mini.
No user deadline. This is a research log for
[clause G](../library/cmtev-contract-r8.md#01-done-the-clay-contract).
The Yang–Mills construction and mass gap are open here.

**Checkpoint at a35620ebe.** Read
[spectral_of_mean](../lean/oblique/RecoveryMean.lean) with its hypotheses
and the [test](../lean/oblique/RecoveryAverage.lean). The proof recovers
long Wilson pairs from short tables, cancels the sixth power and
shows what a gapless axis must pay on every sufficiently long list.
The [fixed comparison](../lean/oblique/CircleTest.lean) passes the
short-table and matrix checks and has limiting normalized mean 3/4.
It excludes an inference from those checks to the missing small mean.
The [one-slice Wilson source](../lean/oblique/CircleAligned.lean) has
the required geometry. Its matched physical behavior remains unknown.
See the [remaining work](#remaining-work) and [verification](#verification).

## Obligations

- gap: obtain a relative estimate through refinement for the *same*
  Wilson block at every distance. Target [Dips](../lean/oblique/PrepareDips.lean)
  for [spectral_of_samples](../lean/oblique/PrepareSamples.lean).
- gap: construct the block, its matched short tables, charge identities,
  stress spectrum and local net in one physical theory. Prove E, F, S and
  G for each compact connected group with simple Lie algebra.

## 04:25 UTC · First test

The [finite bound](../lean/oblique/WilsonShearCube.lean) changes
the spatial support with distance. [Sixth](../lean/oblique/WilsonShearSixth.lean)
bounds a continuum heat. Neither gives a relative bound at long
distances for one compact lattice probe through refinement. Try to
recover this bound from the existing [short grids](../lean/oblique/WilsonShearLocalTest.lean)
and time reversal of a symmetric probe. This would support G. It would
still leave two powers and a small coefficient in Dips.

Write R = 2^j. For each *fixed* integer k compare x^(2kR⁵) with
bend(2j,x)^(2kR), where x is the square of the formal transfer
variable. Only the latter polynomial fits the short table for large j.
Test the approximation first on single modes, including x above one
from propagation around the torus. Require a vanishing error after
smearing. If it fails, try two reflected orientations or control the
outer moment directly. A separate route is to estimate the Wilson
conditional expectation by link integration by parts. The charge
identities are another independent target.

Searched the initial revision with rg for clover, shear, momentum
density, short grids, Hankel moments, Chebyshev and time reversal
in lean, parts, the open registries, FINISH and the SA index.
See [the port map](../library/port-map.md#0-four-facts-that-shape-the-map)
on CA-I 2706–2710, [row 2733](../library/astra63-angular-persistence.md#11-acting-on-the-farther-prediction-with-the-su2-weight)
on strict loss at finite cutoff, and [the previous one-sided
estimate](../lean/oblique/WilsonShearInternal.lean). This is an attempt
on the physical scale beyond CA Theorem 0. The
[Jaffe–Witten problem](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
and the search on transfer matrices are context only. No gap,
fitted inputs, new axiom or framework premise is assumed. The separate
Lattice, Qubit, Admissibility, Record framework and its scale,
isotropy and realized-state primitives play no role.

The local mirror offers only the campaign branch. No main, planning
branch, PR data or vocabulary YAML. The direct methodology fetch
failed. Used cached workflow, skill, lab tools and registry checked
against the starting tree by git object ID. Machine preflight and
branch lock succeeded. Model floor untested, ulimit unavailable.
Lean 4.33.1 runs serially with the launcher's 7000 MB cap.
Scratch and logs in /tmp/ym4d-scale.ATiVaE.

## 04:29 UTC · Transfer modes on the whole half-line

[Power](../lean/oblique/RecoveryPower.lean),
[Bend](../lean/oblique/RecoveryBend.lean) and
[Mode](../lean/oblique/RecoveryMode.lean) passed with five axiom
reports, only propext, Classical.choice and Quot.sound. Log suffixes
8ara19sk, 1u9ft0e7 and 22r5ck4g. Fixed the absolute value notation,
square rewrites and a power rewrite which had selected the left side.

For any x ≥ 0 put w = max(1,x), D = 4^n and b = bend(n,x).
Here b₀ = x and bₙ₊₁ = (2bₙ−1)². Lean gives 0 ≤ b ≤ w^D and
|b−x^D| ≤ D² (x−1)² w^D by iterating the difference of squares.
Telescoping m powers and splitting at w^(Dm) = J gives, for J ≥ 1,

    |x^(Dm)−b^m| ≤ J m D² (x−1)² + x^(2Dm)/J.

The large-mode term needs a bound at twice the extra lag.
At x = 2, n = 1, m = 1 the difference is 16−9 = 7.
At x = 0 the reflected polynomial can be 1. Neither endpoint
is discarded. Next apply the estimate under a positive Hankel
functional and pay the second difference from the short grid.

## 04:33 UTC · A finite Wilson comparison

[Reverse](../lean/oblique/RecoveryReverse.lean) and
[Ceiling](../lean/oblique/RecoveryCeiling.lean) passed, logs
swr1z274 and ubqym4q7. On a torus of period 2B write F for the list
of m odd observables. Let p(a) denote its pair at separation 2a.
For a+b+m=B+1, p(b) equals the pair at 2a for the reversed list.
Indeed the two offsets sum to 2B after swapping and reversing the
slice indices. This works also for m=0. In between, the common-wall
Gram formula gives 2p(i+1) ≤ p(i)+p(i+2). Thus p never exceeds the
larger endpoint if a ≥ 5. Symmetric lists need only the starting
value. A single slice is allowed. Neither sign restrictions on
the coefficients nor a physical spectrum enter.

[Order](../lean/oblique/RecoveryOrder.lean),
[Moment](../lean/oblique/RecoveryMoment.lean) and
[Lattice](../lean/oblique/RecoveryLattice.lean) passed before extracting
the common exponent formulas, logs gxvb1awk, qmrs6chh, tyxsl_19.
I corrected the exponent associations, polynomial degree arguments,
one missing import and a collision on the name row.

For k from 1 to R use n=2j and m=2kR in the mode estimate.
Write Hᵢ for table entries, T for the pairing of those entries
with the coefficients of b^m, and G for lag. The finite estimate is

    |G(k+1)−T| ≤ 2JkR⁹ (H₂−2H₁+H₀) + G(2k+1)/J.

It requires the aligned even tick, initial height at least 4,
and room through lag 2k+1. In the polynomial variable y, x=y².
Both signs of the bound yield a nonnegative polynomial of degree
at most 4Dm. The Hankel functional is positive to this degree
by the existing Wilson packet theorem. The short degree 2kR³
is at most 2R⁴. No long-lag matching was used.

A separate check used rational kernels z^s+z^(2B−s), summed for
z=3/4, 7/8, 1. It built b by the linear Chebyshev recurrence,
convolved the source itself and evaluated the resulting double
sum. All twelve source and grid combinations passed for four J
values. See reciprocal.py and log/reciprocal.log in scratch.
This checks examples and indexing only. No independent provider
review. The proof is the Lean argument.

Order, Moment and Lattice passed after extracting the common
exponent formulas. Log suffixes 6qmog3xb, i18ogk78, azac5iub.
Next take the limit at fixed grid first, then send j and J to
infinity in that order.

## 04:37 UTC · Matching at arbitrary fixed integer lags

Pushed the finite result as 3f3c29044.
[Energy](../lean/oblique/RecoveryEnergy.lean),
[Thermal](../lean/oblique/RecoveryThermal.lean),
[Integral](../lean/oblique/RecoveryIntegral.lean),
[Budget](../lean/oblique/RecoveryBudget.lean),
[Long](../lean/oblique/RecoveryLong.lean) and
[Anchor](../lean/oblique/RecoveryAnchor.lean) passed, logs
h3w44qdl, 2n1mr9h6, 558vifqo, cgpknq5h, o6atm2kf, 1vop3l62.
I supplied a missing square identity and an explicit integrable
function, removed an unnecessary tactic and reversed an eventual
equality pointwise.

Write S for the continuum probe signal and V for the unsmeared
heat. The second difference at tick h costs at most 16h² V(1/2).
Indeed 1−exp(−hE) ≤ hE and E ≤ 4 exp(E/4) for E ≥ 0.
At fixed k the scaled cost is at most 8Jk V(1/2)/R.
The approximation evaluated on continuum entries has the same
error with J=1, without the exterior term, since x ≤ 1 there.

For positive S(1), divide each table by its own rescaled first entry
and multiply by S(1). All tables now use sₙ=S(1)/Gₙ(1).
The denominator is eventually positive. For a symmetric block
sₙ Gₙ(2k+1) ≤ S(1) eventually for each k. First fix J large,
then a large fixed table, then take sufficiently fine n.
Thus sₙ Gₙ(k+1) tends to S(k+1). This uses Grids and Aligned.
More generally long_lag needs only a common scaling, eventual
nonnegativity of the scaling and a finite upper bound at 2k+1,
possibly depending on k. It uses the same alignment. The proof
takes no diagonal limit in k and n.

## 04:38 UTC · The relative sixth power

[Six](../lean/oblique/RecoverySix.lean) passed, log c5cdgge8,
after correcting the order of divisions. On Grids, positive S(1),
Aligned and Symmetric, the ratio Gₙ(k+1)/Gₙ(1) converges to
S(k+1)/S(1) for each natural k. The theorem sixth_power gives
one C > 0 such that for every k and all sufficiently fine n,

    (k+1)⁶ Gₙ(k+1) < C Gₙ(1).

The proof uses S(r) ≤ V(r) and the existing monotonicity of
r⁶ V(r). It takes C=(V(1)+1)/S(1). The block stays fixed at
each refinement. This supplies a power estimate with physical
normalization given the stated matches. It does not produce
the matches or imply Dips. The comparison is compatible with
a positive multiple of r⁻⁸. I will test whether the two missing
powers can be obtained by controlling the spin-two part alone.

## 04:42 UTC · Cancel the leading sixth power

Pushed the matching and relative bound as c1275f545. The
[pointwise shell](../lean/heat/FaceRay.lean) only gives
D−6V = 4(b+c)+20C/3 whereas H = 5C+20B/3. In particular
a pure B coefficient gives D=6V with H=3V. The
[projection](../lean/oblique/PrepareShell.lean) allows this.
The sixth power alone cannot control the curl.

Try a *separate* radial identity −tB′=4B+3C on the spin-two
coefficient. For fixed x put f(t)=t⁶V(t) and subtract
(20/9)x(t−x)t⁴B(t) from f(t) for t ≥ x. The subtraction
vanishes at x and costs at most (x/t)f(t) later. Its derivative
should allow a bound on the charge from a difference of f at
two times. Test first with a probe at the origin, for which
S=V. This identity is absent from the current numerical shell.
I will keep its use explicit.

## 04:44 UTC · Two-time charge estimate

[Heat](../lean/oblique/RecoveryHeat.lean),
[Radial](../lean/oblique/RecoveryRadial.lean) and
[Drop](../lean/oblique/RecoveryDrop.lean) passed, log suffixes
1wwiimgk, 1s2ck97d and nizs3fwj. Corrected a local definition
rewrite, a conversion among function spaces and the quadratic
coefficient in the C term. The V derivative follows by dominated
differentiation, using the first moment at half the time. The B
derivative follows if B has its own heat and its radial first
moment. No B spectral measure was constructed.

Under Radial and t² Q(t) ≤ H(t), for y ≥ 2x > 0,

    x⁸ Q(2x) ≤ 3 [f(x)−f(y)+(x/y) f(x)].

The derivative of the adjusted heat is at most −x t⁴ H(t)/3
for t ≥ x. The mean value theorem on [x,2x] uses decreasing Q.
On [2x,y] the derivative stays nonpositive. The endpoint error
uses the sixth power theorem. This pays the curl without charging
any constant part of f in the limit y → ∞. Next use finite scales
in this comparison and in the rotation test.

## 04:45 UTC · Rotation from bounded drops and small intervals

[Tail](../lean/oblique/RecoveryTail.lean) and
[Window](../lean/oblique/RecoveryWindow.lean) passed, log suffixes
bbe2qrzr, jf0h49kt. Fixed the successor rewrite, a name collision,
the factor swapped in the division proof and a simplification of max.

Let F(j,m) = Rⱼ² [f(Rⱼ)−f(Rⱼ₊ₘ)]. The exact splitting at m
discounts what follows by 4⁻ᵐ. If all sufficiently late F(j,1)
are bounded above by B > 0, then F(j,m) ≤ 2B for all m there.
At an index j where F(j,m) ≤ b for *every* m, the previous
estimate gives reading(j+1) ≤ 3072 b. No infinite time matching
enters this argument.

Theorem gap_of_flat uses Rotation with D ≥ 6, Radial and the
upper comparison t²Q ≤ H. Besides the late bound on F(j,1)
it suffices that for each fixed m and each ε > 0, arbitrarily
late j satisfy F(j,m) ≤ ε. This bounds the old charge envelope
and permits one small current reading in
[window](../lean/oblique/WilsonPlaneEnvelope.lean).
The condition is still open for the physical input. Next transfer
the two signed readings to the Wilson lattice.

## 04:47 UTC · Wilson comparison at two distances

Pushed the conditional charge result as 4436db000.
[Point](../lean/oblique/RecoveryPoint.lean) and
[Pairs](../lean/oblique/RecoveryPairs.lean) passed, log suffixes
yo8eybxq and 9uyrlj13. Fixed positivity of the sampling time, an
unnecessary simplification and an unnecessary unfolding. Short
tables for V give Grids for a Dirac probe. No physical momentum
variable is needed in that test. On Aligned and Symmetric,

    Rⱼ⁸ [Gₙ(2ʲ)−2⁶ᵐ Gₙ(2ʲ⁺ᵐ)] ≤ c Gₙ(1)

at arbitrarily fine n gives F(j,m) ≤ c V(1). Zero V(1) is
allowed because then all the late heats vanish. PairDips in
the Wilson lattice thus suffices for Flat in the continuum.

Try deriving the B identity from the rescaled mass-shell integral
itself. With v=tE and s the squared mass, the s q and s² columns
use t⁻⁴ s (v²−t²s)₊³ᐟ² and t⁻² s² (v²−t²s)₊¹ᐟ², respectively,
against a common positive measure with the exponential absorbed.
If this works, the same form in the scalar channel may reduce
the signed test to adjacent doublings alone.

## 04:51 UTC · Positive mass-shell measures and the adjacent test

[Kernel](../lean/oblique/RecoveryKernel.lean),
[Columns](../lean/oblique/RecoveryColumns.lean),
[Deficit](../lean/oblique/RecoveryDeficit.lean),
[Adjacent](../lean/oblique/RecoveryAdjacent.lean) and
[Spectrum](../lean/oblique/RecoverySpectrum.lean) passed, log suffixes
ptzz_vvd, 34skac43, kleruie5, ilhdqle4 and 9qifgd69. Fixed a
square root limit at zero, a name collision, function subtraction,
a division lemma, an implicit subgoal and a power rewrite.

For each spin take a positive measure on (mass, scaled energy).
Columns requires both rescaled integral formulas in the last entry
and integrability for all t > 0. This includes a radial integral
with the heat weight already in the measure. Lean differentiates
x√x across zero. The derivative of the t⁴B integral on a
neighborhood of t is dominated by 6t times the t/2 kernel of
the other column. It follows that (t⁴B)′=−3t³C. The same
representation shows that t⁴b, t²c and t²C are nonincreasing.

Thus 4(D−6V)(2t) ≤ (D−6V)(t), so f(2t)−16 f(t) is nondecreasing.
In particular F(j+1,1) ≤ 64 F(j,1), and F(j,m) ≤ 17ᵐ F(j,1).
The theorem spectral_of_adjacent requires only the previous
inequality at m=1, a uniform late bound and arbitrarily small
upper bounds on a subsequence. The test at j is

    Rⱼ⁸ [Gₙ(2ʲ)−64 Gₙ(2ʲ⁺¹)] ≤ c Gₙ(1).

This conclusion about the translation PVM still requires a common
theory, energy-momentum measure, unique vacuum, nontriviality,
vacuum net and approximants with symmetry, translations and turns,
the upper heat comparison against H, D ≥ 6, both column measures,
V tables, alignment, reversal symmetry and the test. It supplies
none of those physical data. Theorem spectral_of_pairs instead
uses Radial and all fixed m. It does not need the column measures.

Test the strength of the new inputs on the existing gapless
control. In particular check whether even the two integral
representations allow the critical power eight.

## 04:54 UTC · The critical example survives both column tests

Pushed the adjacent criterion as 516d1a59b.
[Primitive](../lean/oblique/RecoveryPrimitive.lean),
[Example](../lean/oblique/RecoveryExample.lean) and
[Obstruction](../lean/oblique/RecoveryObstruction.lean) passed,
logs pfd66gkw, 98kcbjls and 9lag4fy7. Qualified conflicting names
for cube, volume, mixed and q. Unfolded the control projection.

Use the [gapless continuum control](../lean/oblique/WilsonControl.lean).
Take zero scalar measure. Push (21/32) ds on s > 0 forward by
s ↦ (√s,1) for the tensor. Elementary primitives of the form
(a+bs+cs²)(1−t²s)₊³ᐟ² give 3/(40 t⁴) and 1/(10 t⁶).
These are exactly t⁴B and t²C. Lean proves both representations,
Radial, Decays, all the stated rotation exponents and the common
curl. Nevertheless F(j,1) = 1/4 for every j, Flat fails and the
axis has no gap. If this model were matched on symmetric aligned
Wilson blocks, every c < 3/4 would fail at all sufficiently fine
refinements at each fixed j. There is no such matching here.
This is a counterexample at the level of numerical spectral data
only. The tensor measure need not come from a stress field.

Next test for a linear lower bound on the sum of the signed drops
under absence of a gap. The finite endpoint error in drop is
small over the first quarter of a long list. The charge counting
argument could then replace the uniform late bound in Adjacent.

## 04:57 UTC · A positive mean forced by arbitrarily low energies

Pushed the gapless example as 662b1d844.
[Count](../lean/oblique/RecoveryCount.lean),
[Sum](../lean/oblique/RecoverySum.lean),
[List](../lean/oblique/RecoveryList.lean),
[Linear](../lean/oblique/RecoveryLinear.lean),
[Average](../lean/oblique/RecoveryAverage.lean) and
[Mean](../lean/oblique/RecoveryMean.lean) passed, log suffixes
4luk75dc, roelq9zm, u4jrtwai, m_tpgoxb, 3vm46t46 and gidzhoxa.
Fixed the name cost and specified the scale to double.

Put T(N) = ∑_{j<N} F(j,1). For each j < m price the reading
at j+1 from x=Rⱼ to y=R(4m). The total boundary cost before
the factor 3072 is at most m f(1)/2ᵐ ≤ f(1). The discounted
sums to the common endpoint have total at most 4 T(4m)/3.
Lean gives the following finite estimate.

    ∑_{j<m} reading(j) ≤ reading(0) + 4096 T(4m) + 3072 f(1)

With m=12n, if the right side is at most n tol(J), at least
11n indices have reading ≤ tol(J). With D ≥ 6 and
J.B ≤ 2ⁿ floorW(J), this certifies the lower bound 1/(4 R(12n))
for all positive energies of the axis. Consequently, in the
absence of a gap, for every sufficiently large N,

    T(N) > N tol(J) / 786432.

This uses Radial and t²Q ≤ H. There is no scalar column assumption
or per-scale cap here. The [lattice form](../lean/oblique/RecoveryMean.lean)
uses the same aligned symmetric block with V tables. At every
sufficiently long fixed N and on every sufficiently fine mesh a
gapless axis would require, for some common c > 0,

    ∑_{j<N} Rⱼ⁸ [Gₙ(2ʲ)−64 Gₙ(2ʲ⁺¹)] > c N Gₙ(1).

Theorem spectral_of_mean therefore allows one upper bound with
arbitrarily small c on arbitrarily long lists, each at arbitrarily
fine refinements. The theorem telescope keeps the negative final
endpoint term. The list length is chosen before the refinement.
All the physical assumptions of spectral_of_pairs except its test
remain. Cheap for an actual matched Yang–Mills block is open.

## 05:00 UTC · Verification at 2dc62af958990bfb619d434474c5cba9ff6e79ab

All 36 new modules compiled individually. The combined
RecoveryBatch matched all 91 reports, passed replayFromImports
in LeanChecker, and a separate joint import resolved the 91
declarations. The 961 older sources matched their previous batches,
saved records of replay and 2,862 reports, reused without compiling
again. The only reported axioms are propext, Classical.choice and
Quot.sound. This scoped suite covers 52 heat and 945 oblique
sources. These checks share the Lean kernel.

Under /tmp/ym4d-scale.ATiVaE see log/suite-2dc62af95.txt,
SHA-256 6c726fd384abb5db62ef161d553792915de523fe35558fe7c578287971170f01,
out/RecoveryBatch.log, log/replay-RecoveryBatch.log and
log/import-all-recovery.log. The digest of the sorted lines
`lean/oblique/Recovery….lean <lowercase SHA-256>\n` with one
space and LF is 09b8a18961dcd309f86636b411125e1afa3abc6dfec6cb79a99e2d9120fd171a.

A separate rational check in radial.py changes variable to
√(1−s t²), expands the integer powers and integrates monomials.
It recovered A, B, C and tested the final subtraction for lists
of length 0 through 128 with three backgrounds. See log/radial.txt.
This diagnostic tests the constants, not the existence of a field.

The [previous finite comparison](../lean/oblique/WilsonShearBarrier.lean)
changes the kernel parameter with the distance. I will test a fixed
inverse eighth power on every time circle, including both propagation
directions. The question is whether Gram positivity, finite volume
bounds, short tables and the new radial identities can coexist
with a positive mean under the same physical refinement. This
would test a potential shortcut to Cheap before using the Wilson
law. Such a comparison is distinct from a Yang–Mills realization.

## 05:04 UTC · A fixed profile through refinement

[Profile](../lean/oblique/CircleProfile.lean),
[Form](../lean/oblique/CircleForm.lean),
[Operator](../lean/oblique/CircleOperator.lean),
[Gram](../lean/oblique/CircleGram.lean) and
[Limit](../lean/oblique/CircleLimit.lean) passed, log suffixes
677u_n3j, h1cyzj44, h57vrbxq, 773dkaf2 and z_xxkcn3.
Removed unused instances, split on equality inside a dependent
conditional, reduced a lambda, used the inverse limit before
taking the eighth power and expanded the pointwise inverse.

Use the same scalar kernel in the two active directions. At
separation d on a circle of period M use diagonal 1 and off
diagonal −[1/d⁸+1/(M−d)⁸]/6. Removed row mass is at most one.
Tensor with two identity directions. The covariance lies between
zero and four times the identity in quadratic form order.
Reflection with the odd sign is positive in either active
direction. Each arm of the reflected form is the integral of
a positive form using the gapless control's energy density.

At any fixed positive physical time x, multiply the negative
off-diagonal entry by 2/a⁸ where a is the mesh spacing. The
limit is 1/(3x⁸). The volume assumption in Mesh ensures
a(M−d) tends to infinity. No adjustment of the profile with x
or lattice spacing was used.

## 05:07 UTC · The fixed comparison fails the mean test

[Test](../lean/oblique/CircleTest.lean) and
[Source](../lean/oblique/CircleSource.lean) passed, logs gtdx1371
and 9l8_oyci. Removed an unused simplification. The entries
come from a point source in the comparison covariance.
All the short tables match the control. The same rescaling
2/a⁸ gives 1/3 at the reference and m/4 for the signed sum
of any fixed length m in the limit. For every m > 0 and c < 3/4
the proposed upper bound fails eventually in the refinement.
This defeats the proposed shortcut using just the displayed
covariance and spectral constraints. There is no comparison
Wilson measure, field construction or violation of the actual
Yang–Mills conjecture in this example.

[Mesh](../lean/oblique/CircleMesh.lean) and
[Aligned](../lean/oblique/CircleAligned.lean) passed, logs
wr6h6hv1 and 3w5d2slb. Opened the namespace of before, reduced
the pointwise inverse and simplified 2². Use U=4·2⁵ⁿ sites per
unit, spacing 1/U, side 2(U²+1), and times ⌊rU⌋. The mesh is
aligned for all rows j by n ≥ j. Bare couplings are any
nonnegative sequence and Z any real sequence. The one-slice
Wilson clover at the origin, with its built-in factor Zβ, fits
at every fixed dyadic distance eventually on *any* Mesh.
Its reversal symmetry holds by definition. This supplies the
clock, support, oddness and reversal data of the Wilson test.
It gives no scaling law for β or Z. No equality of Wilson
pairs with the comparison pairs is claimed.

## Remaining work

1. The missing estimate is a dynamical one. For the actual SU(2)
   clover, write Pⱼ for the packet at height 2ʲ step and let
   A(j)=2⁴ʲ Pⱼ. The [packet identity](../lean/oblique/WilsonShearProbeGram.lean)
   and [telescope](../lean/oblique/RecoveryAverage.lean) identify
   four times the signed sum with

       ‖A(0)‖² + 3 ∑_{j<N} ‖A(j)‖² − ‖A(N)‖²

   where the last index is the list length N and the norm is
   the Wilson L² norm at a common refinement. The target is an
   upper bound 4 ε N ‖A(0)‖² with the quantifiers in Cheap. The
   [integration by parts](../lean/oblique/WilsonShearLocal.lean)
   annihilates a *corrected* score against tests ignoring the
   rotated link. Replacing the clover by that score would drop
   the extra arm contribution. The [torus bound](../lean/oblique/WilsonShearTorus.lean)
   on the clover controls absolute size in bare units. It lacks
   a lower comparison with ‖A(0)‖² through refinement. The circle
   calculation explains why pursuing just sharper consequences
   of the same matrix bounds cannot supply this estimate.
   The next unresolved calculation is to control the extra
   contribution after projection onto the common wall, keeping
   the Wilson action and the same normalization at every height.
2. A nontrivial physical choice of β and Z and a common short
   table identification have to be proved. Rescaling a block
   cannot change its positive-reference ratio. Making it zero
   cannot realize the positive control heat. Neither a finite
   lattice gap nor a global change of units supplies this match.
3. The vacuum and spectral data, local approximants, translation
   and rotation comparisons and radial upper bound must all be
   realized together. The signed tests alone have no implication
   for other energy channels. No construction of E, full curvature
   family F, all-order short-distance laws S or physical gap G
   for every group in the contract has been obtained. There is
   no claim about the impossibility of those constructions.

## Verification

The last proof revision was a35620ebe7d3daa2dbb371951db98dfbfd1af8d6.
The nine Circle modules built individually and in CircleBatch.
All 31 axiom reports agreed. LeanChecker replay and the joint
import check passed. The scoped verification matched the other
997 source files and saved batches from the previous check. Across
52 heat and 954 oblique files there were 2,984 reports, including
122 in the 45 new modules. Only propext, Classical.choice and
Quot.sound appeared. The conclusion of spectral_of_mean is
conditional on its arguments. Checked the imported signature.

Scratch directory /tmp/ym4d-scale.ATiVaE contains the second
manifest and suite log in log/suite-a35620ebe.txt, SHA-256
00f1e90e7164363a3130bfee80a949604f997d8d907f861df8431135a3624fec.
See out/CircleBatch.log, log/replay-CircleBatch.log and
log/import-all-circle.log. The digest for all 45 new files,
in the same sorted path and SHA-256 format as before, is
50522becd0bcdf0487a66add83c4249c9e03462e339cb7a41c7a7fc8aed8b65b.

The independent diagnostic circle_check.py tested rational pivots
of K, 2I−K and the odd reflected matrix on even periods 4 to 26.
It also evaluated the endpoint formula at list lengths 1, 3 and 5
and refinements 1 through 5. The errors below 3/4 were positive
and decreased in each case. See log/circle_check.txt. This checks
finite arithmetic only.

For reproduction use Lean 4.33.1 and the sa-ym4-lean-3932084a
fixture with Mathlib. Put a fresh output directory first in
LEAN_PATH. Build lean/heat and lean/oblique in local import
order. For each source f with stem m run
`lean -R "$(dirname "$f")" -o "$out/$m.olean" "$f"`.
The launcher uses one thread and a 7000 MB memory cap.
Build products and scratch logs stay local. No monorepo-wide
build, vocabulary lint or independent provider review. Pushed
to the local astra/mass-gap-mini mirror only. No registry update,
external posting or PR.
