# Spatial tests for the scalar SU(2) limit

Research status is unchecked pending independent review. The positive
mass problem is open. See the [work log](../../parts/gap--paired-array.md)
and [target](../../library/cmtev-contract-r8.md#01-done-the-clay-contract).
This uses the same calibrated sequences, canonical phase space and
[imported construction](../gapchain/RECEIPT-final.md) as [SpatialRank](../SpatialRank/README.md).

## Two copies with a common starting age

[Paired.su2](Wilson.lean) gives a consequence of any strict inequality
`0 < r < q`. Here q is the [best squared one-step contraction](../Phase/Optimum.lean)
among the scalar components. A component with a positive gap exists
exactly when q < 1.

Write d(k) for the squared norm of T(k)(1−T(2))[X]. The defect at
factor r is d(k+1) − r d(k). A Wilson reading applies the same
operation to the second difference of the four raw time samples.
Ages index half the separation between a test and its reflection.

* Phase.below supplies a probe X with positive defect in every
  component at age zero. [Square](Square.lean) uses that sign.
  Apply 1−T(2) to the probe. At infinite separation the reflected
  product energy is d². The second difference of d² has a positive
  defect at factor r² at a common age k. This additional time
  difference is needed for the product test.
* [Rows](Rows.lean) and [Products](Products.lean) control the complex
  matrix for all translates on any finite subset of the three-dimensional
  grid. The off-diagonal modulus after taking the product limit costs
  at most a constant times distance to the power −4. This is summable.
  The row estimate controls every Euclidean unit coefficient vector.
* [Window](Window.lean) returns to a finite separation with a strict
  margin at the four ages k through k+3. The scaled defect is
  nondecreasing, which propagates the margin to every later age.
* [Wilson](Wilson.lean) integrates over components and passes to the
  calibrated tori at each fixed later age. The error is uniform over
  the entire coefficient sphere, including vectors chosen after the
  cutoff.

In `Arrays A F (r^2)`, the probe, k, margin c > 0 and minimum mesh
precede the finite grid. For each grid, every sufficiently large
relative displacement works in every phase and on every unit
coefficient vector. The defect at k+t exceeds c (r²)^t. The Wilson
cutoff can depend on t. The displacement may depend on the grid,
so a bound at fixed spatial support per site would require more work.

## One copy on any fixed grid

[Paired.stencil_iff](Translate.lean) treats any test X in a phase
with unique vacuum and inverse-square clustering. Let Z be a nonzero
finite linear combination of translates of X, meaning the coefficients
are not all zero and the sites are distinct on D ℤ³, D > 0. At every
r > 0 the following two statements are equivalent.

* The squared time-difference orbit of X is bounded by B r^k for some B
  and every k.
* Such a bound holds for Z, with its own constant.

[SpatialRank.bound_iff](../SpatialRank/Threshold.lean) converts each
statement to the nonpositive sign of all its defects. The easy
implication follows from the triangle inequality. For the converse,
assume X has a positive defect at one age. A sufficiently coarse
subgrid with spacing mD has a positive space of at least half the
dimension at that age. The stride m precedes the box size.

1. [Cubes](Cubes.lean) fits the coarse N³ sites and (mN)³ translates
   of the fixed coefficient array inside a box of side mN+a. For
   fixed a and m choose N so the extra volume is less than N³/2.
2. [Convolve](Convolve.lean) proves that these translated coefficient
   arrays are independent. Take the largest site with a nonzero
   coefficient in each factor, in lexicographic order. Only that
   pair contributes at their sum. The dimensions force the span of
   the translated arrays to contain the embedding of a unit vector
   from the coarse positive space.
3. [Translate](Translate.lean) realizes that relation in each
   reconstructed Hilbert space. Any exponential bound on Z passes
   to this vector with a finite prefactor, contradicting positivity
   of the defect.

[Paired.su2_grid](Criterion.lean) uses [UniformGrid](UniformGrid.lean)
to get a single probe working on every fixed finite grid for each
0 < r < q. For one copy the rate stays r, and every D > 0 is allowed.
The starting age and margin can now depend on the grid. They are
uniform over all phases and unit vectors.

## The open Wilson estimate

For m > 0 put r = exp(−2m). [OneDirection](Criterion.lean) asks for
the following inequality using only calibrated torus values Fⱼ.

For each positive-time X, fix a spacing D > 0 and a finite nonempty
set of distinct sites on D ℤ³. For unbounded k, at arbitrarily large
cutoffs j at that fixed k, find a unit coefficient vector z on those
sites. Form the combination Z of the translates of X with coefficients
z. With dⱼ(k) = Fⱼ(Z,k) − 2 Fⱼ(Z,k+1) + Fⱼ(Z,k+2), require

    dⱼ(k+1) − r dⱼ(k) ≤ r^k.

The same z is used in the four samples, and may depend on k and j.
This condition is equivalent to a scalar gap of at least m in **every**
canonical component. The forward direction in [Least](Least.lean)
takes a subsequence of the chosen vectors. For s > r the defect at
any fixed earlier i, divided by s^i, is at most 2 (r/s)^k along that
subsequence after passing to the phase average. Take the limit in
the vectors and then let s decrease to r. Full support and
[Excitation.separate](../Excitation/Disintegrate.lean) transfer the
bound to each phase. The stencil theorem recovers X. A singleton grid
suffices for the converse.

The inequality is unproved for any common m > 0. The theorem does
not show that a gap in one component suffices for OneDirection.

## What one spatial difference costs over a time stride

Use [Paired.su2_stride](Application.lean) for the Wilson bound and the
remaining physical estimate. Fix X and let B subtract its translate
by one physical unit on the first spatial axis. For integer b ≥ 0
define

    Eⱼ(b,n) = Δ² Fⱼ(Bⁿ X, b n).

Here Fⱼ is TorusRedraw.Fixed.values, Δ² acts on the age argument with
coefficients (1,−2,1), and j is the calibrated torus index. These
quantities have fixed-observable limits E(b,n). At each fixed b,n
and every positive ε, the comparison at factor a asks for

    Eⱼ(b,n+1) ≤ a Eⱼ(b,n) + ε

at arbitrarily large j. Equivalently E(b,n+1) ≤ a E(b,n).
This formulation never divides by a possibly vanishing reading.

**Proved bounds.** The comparison holds at the factors below,
uniformly in X and n. The required cutoff can depend on X,b,n,ε.

| Strides | Factor a for B | Source |
| --- | --- | --- |
| b ≥ 0 | 8/(b+2) | [Smooth](Smooth.lean), [Ray](Ray.lean) and [Stride](Stride.lean) |
| b ≥ 1 | exp(−2)/b² | [Heat](Heat.lean) and [Quadratic](Quadratic.lean) |

Divide each factor by four for B/2. In one phase write v for the
time-difference vector, U for the spatial unitary and T for the
time semigroup. The phase contribution to E(b,n) is the squared
norm of the nth iterate of T(b)(I−U) on v. The first bound sums a loss of
squared norm over b unit time steps and retains the norm at the end.
The factor is strictly below 4 as soon as b > 0. [Smooth](Smooth.lean)
also bounds the norm after eight differences by a constant times
the inverse fourth power of time.

The second estimate uses the joint energy and axial momentum law.
For t > 0 and |p| ≤ H the inequality

    2t²(1−cos p) ≤ (1+2t)² (1−exp(−tH))²

bounds the spatial difference by a time difference. For a given
vector the three heat integrals at times 0, t/2 and t use the same
measure as its cosine integral. Apply the bound to T(b)v. Express
the resulting three squared norms using the law of v at times b,
b+t/2 and b+t. Their second difference integrates the square of
exp(−bH)(1−exp(−tH)), and

    b exp(−bH)(1−exp(−tH)) ≤ t (bH) exp(−bH) ≤ t exp(−1).

Cancel t² and take t down to zero in the resulting bound. Only
real constants vary in this last step. Averaging the inequality
over phases and taking the cutoff limit require no extra time
samples on the tori.

**Open estimate.** [Strides](Stride.lean) asks for one m > 0 such
that for every X, at unbounded integer strides b, there is at least
one order n with the comparison at a = 4 exp(−2mb). The order may
depend on X and b. This condition is equivalent to the scalar gap m
in all components. With B/2 the proved factor has an apparent
rate (1+log(2b))/b per unit time. It goes to zero. Iterating at
fixed b changes the probe at each step, so the resulting decay in
n gives no fixed positive rate for the time evolution of one probe.

To see the equivalence, the normal operator T(b)(I−U) gives
nondecreasing scaled slopes in the iterate number. One comparison
at a positive factor therefore implies the first comparison. At
unbounded b this gives exponential decay for BX along a subsequence.
Full support passes it to each phase
and [SpatialRank.unchanged](../SpatialRank/Threshold.lean) removes B.
Conversely a gap bounds the first comparison on all strides.

**Why the cone estimate stops here.** [Cone](Cone.lean) studies
the scalar multiplier 2(1−cos p) exp(−2bH). Multiplying this by b²
on the cone gives at most exp(−2). At p = H = 1/b it tends to
exp(−2) by sin(y)/y → 1. Thus even the leading constant is sharp
on the full cone, and no positive m can supply the desired
pointwise exponential estimate there. This example says nothing
about whether Wilson components contain such modes.

## One fixed measure at every stride and order

[Mixture](Mixture.lean) addresses the change of mode with b in the
preceding example. Take any finite positive measure μ on [0,1] with
full support. Put the energy and axial momentum both equal to x.
Write w(x) = x(1−exp(−2x))². Define the scalar comparison

    G(b,n) = ∫ w(x) [2(1−cos x) exp(−2bx)]ⁿ dμ(x).

It has the same time-difference weight, the same curvature inequality
in n and the bound b² G(b,n+1) ≤ exp(−2) G(b,n). Nevertheless for any
0 < r < 1 and all sufficiently large b,

    G(b,n+1) > 4 r^b G(b,n)     for every n.

For the first comparison, an upper bound along an unbounded sequence
would imply exp(−2x) ≤ r at every x with w(x)(1−cos x) > 0, by
[separation](../Excitation/Disintegrate.lean). This fails at small
positive x. Curvature propagates the strict inequality to all n.

This rules out using these scalar bounds alone even when the order
can be chosen after the stride. The example imposes no gauge
interaction or Euclidean field axioms.

## Replay

Run `python3 -B verify.py NEW_DIRECTORY` here with the lab Lean runner
and a fresh output directory. The script checks the SpatialRank source
digest, concatenates the local proof sources, saves Check.lean and
Check.log there, and applies [Phase.check](../Phase/verify.py) to all
expected axiom reports. The runner supplies compiled Mathlib and YM4.
The check does not rebuild those libraries or certify that the
scalar model meets the full Yang–Mills specification.
