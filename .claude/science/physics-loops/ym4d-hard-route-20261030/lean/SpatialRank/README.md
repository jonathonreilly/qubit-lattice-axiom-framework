# Spatial arrays in the SU(2) scalar limit

Run `python3 -B verify.py /tmp/new-result-directory` here with the
repo's Lean runner, Mathlib and the compiled fixed-observable construction.
The directory must be new. The script joins the local proofs to the
pinned sources of [Phase](../Phase/README.md) and
[Momentum](../Momentum/README.md), saves the input and output
and checks each expected theorem's axiom report.

## Many slow probes

[Limit](Limit.lean), `SpatialRank.su2`, uses the same calibrated Wilson
limit as [Excitation](../Excitation/README.md). For a positive-time test
Z in the finite complex span, set

    D(Z,k) = ‖T(k)(I − T(2))[Z]‖²
    F(Z,k) = D(Z,k+1) − r D(Z,k).

Here T denotes reconstructed time translation. The time difference
removes constants in each phase. [Mixture](Mixture.lean) gives the
corresponding linear combination of finite torus readings.

Let q in (0,1] be the best squared one-step contraction factor over
canonical components, from [Phase/Optimum](../Phase/Optimum.lean).
For each 0 < r < q there are a single Z and c > 0 such that for each
ε > 0 and every sufficiently large physical spacing D the following
holds. Take **any** N distinct sites in the integer cubic lattice.
Let X(z) be the sum of the translates of Z to D times these sites,
with complex coefficients z.

* In each component there is a complex subspace of dimension at least
  (1−ε)N on which F(X(z),k) > c r^k for every unit z and every integer
  k ≥ 0 simultaneously.
* For the Wilson measurements there is a subspace of the same minimum
  dimension. For each fixed k the inequality holds at all sufficiently
  late cutoffs for all unit z in this subspace. The cutoff threshold
  may depend on the grid and k. Subspaces may differ between laws.

For a cube of side n in lattice units this gives order n³ independent
directions at fixed spacing. This counts probe directions. There is
no inference here about individual eigenvalues of a finite torus.
The theorem gives some r > 0 unconditionally. If all components lack
a gap, it applies to every 0 < r < 1. Conversely q < 1 would give a
gapped scalar component. Establishing that strict bound remains open.

## Why a volume count works

[Arrays](Arrays.lean) compares the quadratic form F on the array to the
single-site value times the identity, even for a test with arbitrary
finite time differences. At fixed r and Z the error matrix E has zero
diagonal and entries bounded by B / (D² ‖i−j‖∞²) off the diagonal.
The bound is uniform in k and component. Consequently

    ∑ᵢⱼ |Eᵢⱼ|² ≤ N B² D⁻⁴ ∑ₘ≠₀ ‖m‖∞⁻⁴.

The sum converges in three dimensions. [Rank](Rank.lean) uses Bessel
on a maximal orthonormal family with large quadratic error. As a check
by another derivation, compress to the Hermitian part (E+E*)/2.
Its Frobenius norm is at most that of E. Each eigenvalue of magnitude
at least δ costs at least δ² of the squared norm, so keeping the other
eigenvectors gives the same lower bound on dimension. Only the Bessel
argument is formalized here.

Apply this estimate once at k = 0. [Slow](Slow.lean) uses the Phase
persistence inequality for F to keep the subspace for all k. For
finite measurements, entrywise convergence on each fixed grid implies
uniform convergence over its unit sphere.

## Spatial differences and finite times

[Wilson](Wilson.lean), `SpatialRank.su2_windows`, starts with a
single positive-time tuple in the calibrated SU(2) construction.
For each canonical decomposition choose one displacement N along the
first spatial axis. Write U for this translation, B = I − U,
C = 2(2+N) and K = 4C. For any array as above set

    v = T(1)(I − T(2))[X(z)]
    e(n,t) = ‖T(t) B^n v‖².

The tests in [Differences](Differences.lean) use positive-span
representatives of translated vectors. The translation identities
hold in each reconstruction. The cutoff evaluations use the chosen
representatives. No uniform physical support bound is assumed.

For each ε > 0 all sufficiently coarse arrays admit a subspace of
dimension at least (1−ε) times the site count with the following
estimates. There is a common d > 0. On the entire unit sphere of
the subspace, for **all** n, 0 ≤ k ≤ n and integer b ≥ 0,

    e(n,0) ≥ d/2
    4^k e(n,Kk) ≤ e(n,0)
    b^k e(n,bk) ≤ C^k e(n,0).

The subspace is independent of n, k and b. There is one such subspace
per component and one for the phase average. For each fixed n,k,b
the Wilson readings on a subspace of the same minimum dimension
eventually satisfy the first and third bounds with d/4 and 2 C^k.
See [Finite](Finite.lean). Taking k = n gives a power bound at
arbitrarily late times along multiples of n.

The cone inequality from Momentum gives

    e(n+1,t) ≤ C (e(n,t) − e(n,t+1)).

Sum over b steps and iterate. Convexity of e(n,0) in n follows
from the parallelogram identity. Equivalently its second difference
is ‖(I−U+U²) B^n v‖², as one can check by expansion. The first
difference is nonnegative on the intersection of just two large
subspaces, one for the original probe and one for its first difference.
All these inequalities survive averaging.

## Consecutive steps

[Rates](Rates.lean), `SpatialRank.finite_horizon`, strengthens
the decay statement for the one tuple. For each finite H and all
sufficiently large orders n, the squared norm at each of the first H
successive steps is strictly less than (1−1/C) times the preceding
squared norm, simultaneously in every component. There is no explicit
bound on the required order in this result.

Here is the key use of injectivity. Vectors with bounded B powers form
a closed subspace because convexity makes boundedness equivalent to
never exceeding the starting norm. T(t) commutes with B and is
symmetric. It preserves this subspace and its orthogonal complement.
It is injective, so a vector with unbounded B powers keeps that property
at any finite lag. Convexity and compactness now give an order that
works for the selected lags and all components. See
[Persistence](Persistence.lean).

None of these estimates gives exponential decay for one fixed order
at all times or for the entire vacuum complement. The fixed-order
late-time estimate above has a polynomial right-hand side.

## Fast early steps and late violations

[Signal](Signal.lean), `SpatialRank.su2_signals`, supplies a fixed
factor a in (0,1) for the canonical decomposition under study.
Recall D from the beginning of this note. For every 0 < r < q and
every finite horizon H, there are one positive-time test W and k > H
such that in **every** component

    D(W,i+1) < a D(W,i)    for 1 ≤ i ≤ H
    D(W,t+1) > r D(W,t)    for every t ≥ k.

The Wilson readings satisfy the first list simultaneously at all
sufficiently late cutoffs. They satisfy the second for each fixed t
at all sufficiently late cutoffs, possibly with a different threshold.

For the proof, start with a finite difference which has the first
property. Increase its amplitude enough that the early defects remain
negative after adding the defects of a test that is slow at an
intermediate factor s in (r,q). At a sufficiently late time the
positive contribution of order s^t dominates any negative contribution
of order r^t. [Superposition](Superposition.lean) uses a distant
spatial translate to realize these strict inequalities simultaneously
with one test. The normalized defect is nondecreasing, so the late
violation persists.

The theorem does not establish a < q. If q = 1, one could keep a fixed
and choose r arbitrarily close to 1. In that case a long record of fast
early steps could hide a slow tail even in the calibrated observables.
This is conditional. There is no conclusion here about whether q = 1.

## How much decay survives taking differences

[Threshold](Threshold.lean), `SpatialRank.threshold`, applies to
**each** positive-time test in **each** clustering component.
For every r > 0, every positive integer axial stride N and every
finite order m,

    (∀ k, D(B^m X,k+1) ≤ r D(B^m X,k))
    ↔ (∀ k, D(X,k+1) ≤ r D(X,k)).

A geometric bound with an arbitrary constant in front is equivalent
to the step bound, by convexity of D(X,k)/r^k. Consequently a bound
at all sufficiently late times gives the same threshold.

To see the reverse transfer from the first difference to X, sum j
consecutive translates. The sum is (I−U^j)X. The squared norm costs
a factor j², which can be removed for each fixed j by convexity.
Now send j to infinity at each fixed k. Clustering gives 2D(X,k).
Iteration handles every finite m.

[Repeated](Repeated.lean), `SpatialRank.su2_repeated`, fixes N and
a in (0,1) for the decomposition. For each 0 < r < q, one can choose
**one** X before choosing H.

* For each H, all sufficiently large m give the early bound above for
  W = B^m X through H.
* For every m, W violates the step bound at r for all sufficiently
  late times. The onset may depend on m.

Both statements hold throughout the component space. In the Wilson
readings the cutoff follows the finite choices as in Signal.

## A bound for the whole time sum

[Moments](Moments.lean), `SpatialRank.su2_moments`, proves for every
X, integer N ≥ 0 and n ≥ 0, in each component and in the phase average,

    ∑_{t≥0} binom(t+n,n) D(B^(n+1) X,t) ≤ C^(n+1) D(X,0).

Each fixed partial sum satisfies the inequality with arbitrary positive
slack at all sufficiently late Wilson cutoffs. The proof sums the
cone bound by parts. Pascal's identity lowers the weight by one
degree at each step. The weight is strong enough that just inserting
the earlier pointwise power estimate would leave a divergent harmonic
majorant.

For the X selected in Repeated the series ∑ D(B^m X,t) / r^t fails to
converge for **every** m in every component. There is no conflict.
Higher polynomial moments here involve increasing the order of the
test. For a fixed test the exponential threshold is unchanged.

A separate spectral check of the summation constant uses the commuting
normal operators U and T(1). In a joint spectral representation write
u for the spatial multiplier and x for the squared time multiplier.
The cone bound gives |1−u|² ≤ C(1−x) almost everywhere. For x < 1 the
binomial series sums to (1−x)^(-n−1), which cancels the same power
from the differences. At x = 1 the differences vanish term by term.
This check uses spectral calculus. The Lean proof uses finite sums
and monotone bounds and needs no such interchange.

## Arbitrarily fast early steps

[Separation](Separation.lean), `SpatialRank.su2_separation`, allows
**any** pair of factors 0 < a < r < q in Signal. In particular r = q/2
works and the early factor can be arbitrarily small. There is no
assumption about the value of the gap. Here W can change with a, r
and H. This improves the choice of factors in Signal while retaining
the same Wilson quantifiers.

[Products](Products.lean) starts at the last early time H. Take a
test whose raw squared norm drops by a factor strictly below one
there, uniformly in the components. For any two such tests one can
multiply the two upper factors by taking a product of the tests
sufficiently far apart. Otherwise a subsequence of the offending
phases converges, and factorization at H and H+1 in that limit
contradicts strictness. Repeat finitely many times. If the final
raw ratio is less than a/(1+2a), the ratio for D is less than a,
by expansion of the time difference. Convexity of D divided by
the geometric sequence gives the earlier steps. The superposition
argument in Signal supplies the late steps.

## What has to be bounded at small spatial differences

Fix N > 0, C = 2(2+N), K = 4C. For a test X and order m use

    f(t) = D(B^m X,t)
    g(t) = D(B^(m+1) X,t)
    M(t) = ∑_{0 ≤ i < K} g(t+i).

[Narrow](Narrow.lean) proves M(t) ≤ C f(t) by telescoping. In
particular M(t) ≤ C g(t) when g(t) ≥ f(t). The first inequality
also holds for the finite Wilson readings with arbitrarily small
positive slack, eventually for each fixed X, N, m, t.

The following pattern at a fixed δ > 0 is called `Failure`. One
finite X works at **every** m. At all sufficiently large t depending
on m, in all components and at all sufficiently late Wilson cutoffs
after fixing t, both strict bounds hold

    0 < g(t) < δ f(t)     and     M(t) > C g(t).

[Criterion](Criterion.lean), `SpatialRank.su2_criterion`, proves
that the existence of a component with positive scalar gap is
equivalent to the absence of this pattern for some N > 0, δ > 0.
If a component has factor q < 1, choose N so C(1−q) ≥ 1 and sum
the geometric bound there. In the other direction, if q = 1 choose
r < q so close to 1 that C(1−r) ≤ δ and r^K > 1/2. The common
late violation at r in consecutive orders bounds g by C(1−r)f,
strictly, and keeps each of K terms above g(t)/2. Both strict
bounds pass to finite readings through the average.

[Test](Test.lean), `SpatialRank.su2_test`, isolates the following
**open sufficient condition** using the torus readings alone.
Choose N > 0 and δ > 0 once. For every X there must exist an m and
arbitrarily late t admitting arbitrarily late cutoffs j such that

    0 < g_j(t) < δ f_j(t)  implies  M_j(t) ≤ C g_j(t).

Here the subscript j replaces D with the second difference of the
three torus readings. The same j is used for the entire finite sum.
The condition would give a component of mass at least −log(r)/2
for every 0 < r < 1 satisfying C(1−r) ≤ δ and r^K > 1/2. Such r
exist by continuity. There is no converse claimed for this test
on the torus alone. All conclusions concern the scalar sector.
