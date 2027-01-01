# Conditional correlations in strips of interacting links

Use the SU(2) Wilson law on a periodic four-dimensional rectangle
with all periods at least two. See [the normalization](Patches.md).
Direction 0 denotes time. Let E be a set of sites such that

    x ∈ E implies x + e₂ ∉ E.

Free the links in direction 1 based at E and hold all other links
fixed. Call the fixed variables the exterior. Write P for
[ribbonMean](RibbonMean.lean), the expectation over the free links
given the exterior. It uses the original Wilson density, normalized
anew at each exterior. In particular, spatial plaquettes can couple
adjacent free links in direction 3. No independence of columns is
assumed.

For continuous real tests f,g bounded in absolute value by one, let
f read free links only at time o and g read free links only at times
at cyclic distance at least d from o. Both can also read any exterior
links. With d a positive integer and w ≥ 0 such that |E| ≤ wd,
[ribbon_mixing](RibbonMixing.lean) gives, for **every β > 0**,

    E_β |P(fg) − (Pf)(Pg)| ≤ 6 exp(−d exp(−32w−16)).

Here E_β averages the absolute conditional covariance over exteriors
with their Wilson distribution. In particular, take the time period
2d and select m consecutive sites in direction 3 at fixed coordinates
1 and 2, at every time. Then w = 2m works. Squared half-traces on
12 faces based at opposite times on this strip qualify. Their
dependence on the free links survives the averaging over link signs
in [the other argument](Patches.md). The rate here is small, and
falls exponentially with m. For m ≤ (log d)/128 it still gives a
bound of 6 exp(−exp(−16) √d).

## Why averaging permits a rate uniform in β

1. Draw V and W independently at fixed exterior. Write Dᵢ for the
   change in β times the sum of actions when exchanging free links
   at cyclic distances ≤ i, for i = 0,…,d−1. This exchange reverses
   (f(V)−f(W))g(V). A temporal face crosses at most one of these
   cuts. Spatial faces are either exchanged intact or left alone
   when comparing the two copies. Thus [the exchange](RibbonSeam.lean)
   negates Dᵢ and preserves all other Dⱼ.
2. The common part of the weights at a pair and its exchange
   cancels. [Applying this for all cuts](RibbonCancel.lean) inserts
   the product of 1 − exp(−max(Dᵢ,0)) in the integral. When
   ∑ max(Dᵢ,0) ≤ bd the product is [at most](RibbonProduct.lean)
   exp(−d exp(−b)). Use b = 32w+16.
3. Write ℓ(a,b) = 1 − Re tr(ab⁻¹)/2. The increase of the two losses
   on a cut face is [at most](RibbonCost.lean) the sum of ℓ between
   copies at its two free-link positions. Each position occurs at
   most twice across the cuts. At x ∈ E the 12 face provides a
   shared three-link path because x + e₂ is outside E. Comparison
   through that path costs at most twice the sum of its face losses.
   With A the set of those 12 faces and L the sum of losses on A,
   [ribbon_charge](RibbonSum.lean) therefore gives

       ∑ max(Dᵢ,0) ≤ 4β (L(V) + L(W)).

4. If the threshold bd is exceeded, one copy has βL ≥ (4w+2)d.
   For that copy the score H = 4^(−|A|) exp(βL/2) is at least
   exp(d). The bound [before averaging](RibbonEnvelope.lean) is

       2 exp(−d exp(−b)) + 4 exp(−d) PH.

   This bound is simultaneous for the whole test class at each
   exterior. The conditional normalization [preserves the mean](RibbonMean.lean)
   and [wilson_joint_moment](MaskMoment.lean) gives E_β H ≤ 1.

## What remains after an exchange

The ordinary covariance is the sum of the mean conditional
covariance and Cov_β(Pf,Pg). The theorem controls the first term.
Both conditional means can depend on the same exterior at all times.
Even an exact zero in the first term would leave the second. For
example, an observable of a 23 face is fixed by P. A direct iteration
of the bound for a second set of links needs control of what the
first integration has done to the observables or the law. The
[earlier calculation](../../library/gap-blockstep4-astra62.md#adjacent-columns-and-the-remaining-normalization)
shows how temporal interactions of unbounded range can arise in
the marginal after just one column. The proof gives no bound on the
ordinary mass gap.
