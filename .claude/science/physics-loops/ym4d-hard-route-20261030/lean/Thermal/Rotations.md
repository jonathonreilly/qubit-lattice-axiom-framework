# A block criterion for the SU(2) scalar gap

[su2_shell_result](ShellPersistence.lean) combines a sufficient
criterion, a restricted one-step estimate and a consequence of
failure. It uses the same fixed-observable witnesses and rich
scalar sector as [su2_channel_result](ChannelResult.lean).

**Open step.** Find one fixed mass m > 0 and infinitely many
cutoffs on the extraction where a single block length works for
all centred shell observables on all sufficiently large cubes.
The theorems below do not establish that bound. The
[full problem](../../library/cmtev-contract-r8.md#01-done-the-clay-contract)
also requires a common continuum theory with the requested
fields, short-distance behaviour and spectrum for every group
in the contract.

## The test to prove

Use the periodic Wilson law at coupling β on a cube of side V ≥ 2.
A shell consists of times at a fixed cyclic distance from a time
origin. Start on any shell with a real continuous centred observable
G₀. To obtain Gᵢ₊₁, average Gᵢ over the interior of the next shell
conditional on its exterior, including the shell itself.
[ShellRun](ShellRun.lean) uses the exact Wilson density in this
average. Each prediction is centred and reads the next shell.
Write vᵢ = E Gᵢ² and let a denote mesh, t = ma.

[ShellBlock](ShellRun.lean) at length N ≥ 1 requires

    v_N ≤ exp(−2tN) v₀

for every run, including every time origin and starting radius.
[ShellAt](ShellPair.lean) chooses N *before* taking the volume
large. N may depend on the cutoff. [shell_gap](ShellLimit.lean)
requires [ShellAt](ShellPair.lean) at infinitely many cutoffs on
the same extraction and concludes HasMassGap at m and
HasUniqueVacuum for centredOf S.

Each projection preserves pairings with the next shell and
everything beyond it. Its variance loss is nonnegative. Starting
again after each block gives vₖ ≤ exp(2tN−2tk) v₀, since a final
incomplete block costs at most a factor exp(2tN).
[shell_cov](ShellBlock.lean) takes a square root and bounds the
covariance of two separated windows by

    ‖f‖∞ ‖g‖∞ exp(tN) exp(−tk)

when f reads through radius h and g starts at radius h+k+2.
[ShellPair](ShellPair.lean) and [ShellLimit](ShellLimit.lean)
carry that estimate through the same volume limits as
[ChannelPair](ChannelPair.lean) and [ChannelLimit](ChannelLimit.lean).
The prefactor is independent of k. Taking N beyond the diameter
of one particular cube would not meet the volume quantifier.

## What can already be proved at one step

Fix any m > 0 and degree parameter d. [rotate_contract](RotateContract.lean)
works at every sufficiently late cutoff of the calibrated extraction
and every V ≥ 2, uniformly over the starting shell. It gives

    E G₁² ≤ exp(−2ma) E G₀²

when G₀ passes the probe condition against every centred continuous
real g, for some n with (1+n)^(4d) a ≤ 1. Here are two ways to
meet that condition. The words use raw spatial links indexed by time,
site and direction, with either orientation. Each index occurs at
most once in each word. Distinct words may overlap. Add an arbitrary
constant and use any finite real linear combination of half-traces.

| Sufficient hypothesis | Parameter d | Parameter n |
|---|---|---|
| [Bounded length](RotateLoopProbe.lean) | Upper bound on word length | Upper bound on size of the union of indices |
| [Weighted cover](RotateCover.lean) | 1 | Upper bound on the sum of absolute mark weights |

For the second row choose weights on spatial link indices such
that their sum on **each** word is exactly one. These weights are
separate from the coefficients in the linear combination.
[RotateExamples](RotateExamples.lean) gives three constructions.

* A link shared by every word gives n = 1. The lengths and total
  support can grow with the box.
* If each word visits exactly l > 0 marked links, use weight 1/l
  on every mark. At most nl marks suffice.
* In particular a family of length-l words whose union uses at
  most nl links works by marking every index in the union.

For example, a centred sum of spatial plaquette traces on one
shell with p distinct spatial links satisfies the weighted test
with n = ⌈p/4⌉ whenever each plaquette has four distinct links.
The theorem only uses the stated word representation. It does
not identify an arbitrary renormalized continuum observable
with such a sum.

## Why the comparison works

Write g for the conditional mean of the input G and H for the
conditional variance of G under the same conditioning. Let
v = E g² and T be a proposed approximation to g. The comparison
only uses the [majorant](ChannelMotion.lean) property of H, which
holds for actual predictions. Write xz for [left multiplication
of the spatial links](RotateField.lean) by a family x of SU(2)
matrices. Leave the temporal links fixed. Choose p ≥ 0 with
2^p ≥ 24βd. Allow at most d replacements from the identity,
each with 4^p (1 − halfTrace xᵢ) ≤ 2.

1. There are at most two temporal cuts. Each affected face changes
   its loss by at most 6/2^p. [RotateFace](RotateFace.lean) bounds the
   four-density comparison for filling the interior. A
   [single score](ChannelSingle.lean) in the majorant gives
   (g(xz)−g(z))² ≤ exp(1) H(z) by
   [rotate_local](RotatePoincare.lean).
2. To transport errors in mean square, keep the spatial action too.
   [RotateSpatial](RotateSpatial.lean) sums four link charges for
   each of three orientations, reindexing by periodic translations.
   [RotateLayer](RotateLayer.lean) adds the two temporal occurrences.
   The action exponent costs at most 84βd/2^p ≤ 4. For each fixed
   allowed x, [rotate_transport](RotateDensity.lean) then gives
   E f(xz) ≤ exp(4) E f(z) for every nonnegative continuous f.
3. Form the scalar correlation F(x) = E[T(xz)g(z)].
   [Cauchy–Schwarz and the two estimates](RotateProbe.lean) give

       |F(x) − v|² ≤ M²
       M² = 2 v [exp(4) E(g−T)² + exp(1) E H].

   The rotations here are fixed before integrating. A rotation chosen
   as a function of z would not justify this change of variables.
4. A [probe](RotateProbe.lean) must satisfy the SU(2) affine
   midpoint relation in each link. In the bounded-degree case F
   reads at most n indices, is a sum of functions of at most d
   indices each and is nonpositive somewhere. For spatial words,
   averaging inverse rotations against Haar gives zero since g
   is centred. [RotateHaar](RotateHaar.lean) and
   [RotateLoopProbe](RotateLoopProbe.lean) verify these facts.
   [RotateSpread](RotateSpread.lean) extrapolates from the small
   changes by doubling on one link and taking differences that
   lower degree. In the weighted case a central flip changes
   the sign of each term using the link, including inverse
   traversals. The weighted differences recover 2 F(1).
   [RotateBalance](RotateBalance.lean) only needs one-link
   extrapolation in this case.
5. Both estimates give v ≤ 3 B M with B = (1+18 n 4^p)^d.
   For v > 0, [rotate_averaged](RotateAverage.lean) gives

       v ≤ 18 B² [exp(4) E(g−T)² + exp(1) E H].

   Taking T = G₀ and g = G₁, both E(g−T)² and E H equal v₀−v₁
   by orthogonal projection. This is the identity used in
   [rotate_step](RotateStep.lean). It puts the restriction on the
   input alone. For a prediction that already has the exact
   spatial representation there is also a [pointwise
   argument](RotatePoincare.lean) giving 2v ≤ exp(1) B² E H.

[RotateRate](RotateRate.lean) uses the calibration in
FixedObservableWitnesses. At cutoff K, β ≤ (0.38 log L) K eventually.
Choosing a dyadic scale with 2^p ≤ 2(1+24βd) makes B² at most
a constant times (1+n)^(2d) K^(4d) at fixed d. For
(1+n)^(4d) a ≤ 1, the square of a B² is bounded by a constant
times K^(8d) a, tending to zero. In particular for any fixed rate
r > 0 and δ = exp(2ra)−1 one can ensure 32 δ exp(1) B² ≤ 1.
The same p works across all volumes and all n in range.

## What failure would force

Fix a proposed mass m > 0. Suppose the scalar conclusion at m
fails. By [shell_persistence](ShellPersistence.lean), for any
fixed positive integer q and any fixed d, at every sufficiently
late cutoff, **for every** N ≥ 1 there are arbitrarily large
cubes with a single run satisfying

    v_N > exp(−2maN) v₀
    q · #{0 ≤ i < N with vᵢ₊₁ ≤ exp(−2qma) vᵢ} < N.

Indeed vᵢ never increases. Multiplying the factors on just
the counted steps would contradict the first inequality if
their number were at least N/q. This is [shell_sparse](ShellCount.lean).
For instance with q = 4, more than three quarters of the steps
of this run fail the faster contraction test. They need not
be consecutive.

For every uncounted step, set g = Gᵢ₊₁, v = vᵢ₊₁ and
δ = exp(2qma)−1. [ShellLoss](ShellLoss.lean) gives v > 0,
E H < δv and, for all matching probes in the admissible range,

    E(g−T)² > v / (48 exp(4) B²).

See [rotate_separation](RotateSeparation.lean). There is a
separate [uniform error bound](RotateCompare.lean) for the
pointwise tests. [RotateLimit](RotateLimit.lean) also allows
any fixed multiple of δv in the mean square lower bound for
an isolated slow step by changing the comparison rate.
The starting shell, cube and run may vary with N. None of
these statements selects a single infinite run.

Excitation.Rich and the existing ceiling give persistence for
*some* positive m on the same extraction. The proof would need
to exclude persistence at *one sufficiently small* m to give
a scalar gap. The two alternatives in ShellResult may overlap.

## Checks and limits of this route

The following are separate hand checks of the argument. The Lean
results above use the doubling and finite-difference proofs.

**Weighted identity.** Represent SU(2) by unit quaternions. Choose
u with real part s = 1−2/4^p. Average the two left rotations u and
u⁻¹ on the marked index i. The average of the two matrices is sI.
For an inverse traversal the common scalar appears on the right.
Each term visiting i once is multiplied by s in this average.
Let Fᵢ⁺ and Fᵢ⁻ denote the two correlations. The weighted identity
gives

    (1−s) F(1) = Σᵢ bᵢ [F(1)−(Fᵢ⁺+Fᵢ⁻)/2].

Consequently |F(1)| ≤ n 4^p M for these words. This checks the
dependence on n and p without squaring a rotation repeatedly.
For a double traversal, halfTrace(U²) equals 1 at U = ±I and −1
at a trace-zero U. It is nonconstant and invariant under U ↦ −U.
The weighted recovery identity cannot hold for this lone term.

**Degree.** Expand the anchored differences of F on subsets of its
n labels by inclusion and exclusion at identity. A summand missing
any index of the subset cancels, so orders above d vanish. For a
nonempty subset of size j ≤ d, the difference is bounded by 2^j M
on the product of the small caps. It vanishes on setting any of
its j arguments to identity. Hence the one-link extrapolation
multiplies this bound by at most (3·4^p)^j. Summing over subsets
and including the error at identity gives at most
(1+6 n 4^p)^d M for |F−v|. Here binomial(n,j) ≤ n^j and
binomial(d,j) ≥ 1 for j ≤ d.

**Iteration.** A simple positive Markov kernel illustrates the
missing inference. On two independent uniform signs x,y, use
transition probabilities (1+λxx′)/4 to (x′,y′), with
0 < q₀ < λ < 1. The function f = αx + √(1−α²)y has variance
one for 0 < α < q₀. Its first prediction has norm αλ < q₀,
while its lag-k covariance is α² λ^k for k ≥ 1. No finite
constant times q₀^k bounds this covariance for all k.
This example tests the inference from a one-step estimate on a
restricted class. It says nothing about which modes occur in
the Wilson theory.

A direct attempt to cover all plaquette sums runs into size.
If the words are pairwise link-disjoint, the triangle inequality
requires at least one unit of absolute weight per word. The proven
range for n at a fixed cutoff cannot absorb arbitrarily many
disjoint words. A separate argument would be needed to control
the conditional predictions that remain after the fast components
have decayed.

## Verification

Run `python3 -B replay.py --memory 10240 /path/to/new-directory`
from this directory with the repository's Lean environment. The
driver assembles the pinned earlier sources and the Thermal files,
checks the order and verifies the axiom reports. See the
[work log](../../parts/gap--rotations.md) for revisions, hashes,
failed attempts and the outstanding estimate.
