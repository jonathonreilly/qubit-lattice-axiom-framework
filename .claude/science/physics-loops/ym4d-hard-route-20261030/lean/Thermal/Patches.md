# Local gauge invariant replacements for SU(2) plaquette observables

## What the bound controls

Use the periodic [Wilson law](../gapchain/GapChain/Wilson.lean) on a
four-dimensional rectangular torus. Write wₚ for half the real trace
of a plaquette and Dₚ = 1 − wₚ. The density is proportional to
exp(−β ∑ₚ Dₚ), counting each geometric plaquette once. Distances
between sites are the largest of the four circular coordinate
distances in lattice steps. For faces and positive links use their
base sites. All expectations and covariances below use this law.

Let f and g be continuous real functions of the plaquette traces in
finite blocks A and B, respectively, bounded in absolute value by one.
The blocks can have any shape and can contain neighboring faces.
Assume β ≥ 64, all periods at least two, 1 ≤ k ≤ the smallest period,
and distance at least k between blocks. There are explicit continuous
replacements F and G bounded by one. Each depends only on links based
within distance k of its own block. Site gauge transformations and
independent multiplications of the links by ±I leave each unchanged.
The functions can depend on the ambient torus and β.

[local_block_cov](LiftBlockCov.lean) gives

```
|Cov(f,g) − Cov(F,G)| ≤ 8 (2|A| + |B|) exp(−β k/4).
```

[local_reduction](LiftReduction.lean) includes separation of the
replacement supports. Take a sequence satisfying the repository's
FixedObservableWitnesses with admissible L. Write a for its mesh.
Fix m > 0 and natural d,r. Eventually, simultaneously for all these
boxes, blocks and tests, when the initial distance is at least 3k,
k ≥ 24(d+r+1), 0 ≤ t ≤ 3ak and |c| (2|A| + |B|) a^d ≤ 1,

```
distance between the link supports ≥ k,
|c Cov(f,g) − c Cov(F,G)| ≤ a^r exp(−m t).
```

This uses the prescribed coupling sequence. The limit of β/log(1/a)
is 11/(3π²). The arbitrary rate m applies to the **difference**.
Even at fixed β a bound on Cov(F,G) remains necessary. F and G
may depend on k, and the support radius grows with the separation
when using the exponential weight. No passage to a common continuum
family of fields or positive mass gap is asserted.

## Argument and proof map

1. [wilson_joint_moment](MaskMoment.lean) gives
   E exp((1−u)β ∑_{p∈s} Dₚ) ≤ u^(−2|s|) for any set s,
   β > 0 and 0 < u ≤ 1. See the [prior search](../../prior/patches.md).
   The derivative of the normalized marked kernel is positive as
   a quadratic form by a Gaussian Gram calculation. Reflect an
   even circle in two opposite bonds. On an odd circle condition
   on one vertex and [reflect](OddRing.lean) across the opposite
   bond. Spatial weights at the fixed vertex enter once. A maximizer
   with the fewest marked temporal plaquettes has none, since
   reflection makes both doubled halves maximizers and deletes a
   mark on the cut. Permute axes and repeat. The proof only needs
   one direction of period at least two in each plane.
2. M denotes the finite [weighted average](LiftMean.lean) over
   independent changes of link signs, with each field weighted by
   its Wilson density. It preserves the mean. Two independent draws
   given the links modulo signs disagree by a relative sign field c.
   The sign changes on faces form its curl modulo two. Join faces
   in any planes based among x and its four forward neighbors,
   for each x. Every connected component of the disagreement
   satisfies the cube equations separately. If its size is below
   every period, it is a curl by [coordinate summation](FluxFill.lean)
   from missing transverse slices. [Swap](LiftBlock.lean) all
   components meeting A if each has size below k. This preserves
   the pair weight and exchanges the values of f with no change to g.
3. For a root p, let Rₚ be the sum over rooted connected sets s
   of size n, over all n, of
   exp(−β k/4) 2^(−19n) 4^(−n) exp((β/2) ∑_{q∈s} D_q).
   There are at most 2^(18n) such sets at size n by a rooted walk.
   The joint moment gives E Rₚ ≤ 2 exp(−β k/4). A disagreement
   component at p with at least k faces contains a connected
   k-set in the radius k−1 box. Opposite traces on that set make
   the sum of the two losses 2k. At least one copy pays Rₚ ≥ 1.
4. Let H_A = 4 ∑_{p∈A} M Rₚ. The argument also works for two
   different exteriors provided the original traces agree in the
   radius k−1 boxes around A. Thus [block_compare](LiftBlockCost.lean)
   bounds |M(fg)(U) − Mf(V) Mg(U)| by (H_A(U)+H_A(V))/2.
   With V = U this bounds the absolute conditional covariance
   before averaging over backgrounds. With g = 1 take F to be
   the infimum of Mf(V) + H_A(V)/2 over exteriors, clipped at one.
   Retain the links of the boxes and the links based one forward
   step away. [Compactness](LiftBlockWindow.lean) gives continuity
   and [local_block_error](LiftBlockLocal.lean) gives
   |Mf(U) − F(U)| ≤ H_A(U)/2. The same construction for g,
   followed by the product and mean comparisons, gives the result.

For products of scattered individual traces, [local_power](LiftScale.lean)
only needs k ≥ 12(r+1) at every sufficiently late cutoff for error
at most a^r per insertion. A continuous multiplier of absolute value
at most one invariant under all link signs is allowed.

## Remaining tests

[walk_gap](WalkGap.lean) would give a gap log(2)/T in the centred
scalar reconstruction under a restricted partition ratio bound.
[trim_window](TrimSum.lean) uses a bound on the response after
erasing links and removing costly patches. Both sufficient inputs
remain open. See the [work log](../../parts/gap--patches.md) for
the versions tested, failures, exact verification scope and next
questions. Run `python3 -B replay.py --memory 10240 NEW_DIRECTORY`
from this directory with the pinned Lean environment.
