# SW30. Two time grids improve the rank bound in each energy interval

16 December 2026 UTC. Same-lineage working improvement of [EX30.7](exterior30.md) for the supplied normalized isotropic Wilson SU(2) transfer. Uses the signed Ward and transport inputs of [AR30](array30.md). No passing premise.

For any fixed 0<ε<1/2, any fixed nonempty open I⊂(0,∞), spatial side n even and at least 1024 times the dyadic ceiling of √λ, λ=√β, and dyadic m→∞ with m≤λ^(1/2−ε), we get eventually

    log rank Π 1_I(−m log ℛ) ≥ c_{I,ε} log λ · log(n/m).          (SW30.1)

Here ℛ is the stationary transfer at infinite time for each fixed n,β and Π the flat-neutral gauge-invariant projection. The projector excludes zero energy automatically. This removes the log log λ denominator. The probes are now wider than m by a logarithmic factor, but the window remains on the scale 1/m. This is a lower count of states, not a lower bound on their energies.

## Design and the grid obstruction

Take h=floor(ζ log λ) for a sufficiently small fixed ζ>0. Fix an inner interval [A,B]⊂I with 0<A<B. Choose a small constant a>0 and let M be the dyadic floor of a h m. Use growing packets of AR30 at size M, with ε'=ε/2 and η'=ε/16, fixing kη'/2>2. This fits since M≤λ^(1/2−ε') eventually. Use s≥c(n/(DM))³ paired locations with integer spacing factor D=ceil(λ^(ε/8)) in a half box, rounding to the M-grid. We have log s≥2 log(n/m) eventually.

For integer lags 1≤j≤K' h with K' fixed, take left time cell [−M,−1] and right cell [jm,jm+M−1]. These two intrinsic dyadic trees need not belong to a single aligned M-grid. Simply invoking AR30 on this pair would leave a gap. We require a comparison of the entire array with independent paired Gaussians, with the same lag-independent past vector and the same future vector translated by jm. The comparison is made separately for each lag. No independence in time is needed.

## Joining two aligned trees

Take H the dyadic floor of M λ^η' and r the dyadic floor of M λ^(η'/2). Work first on a sufficiently long even time circle. Each paired location fits in its own spatial H-cube, with the selected spatial M-cell beginning at the spatial midpoint, since D≫H/M. In this cube use two ordinary forward dyadic trees with common spatial lower corner.

* Use the tree of time box [−H/2,H/2) for all sites of time <jm in that box. Every path to such a site stays there by monotonicity.
* Use the tree of [jm,jm+H) starting at its lower corner for later times, attaching its root by the straight temporal line from the first root.

The connector up to jm−1 is already the path of the first tree along its lower spatial corner, so this is one prefix-consistent tree. The two packet paths have their required intrinsic suffixes. Both packets are at distance ≥12r from the **outer** boundaries eventually, since jm≤K'hm=O(M) and r/H→0. All Ward cutoff supports and their singleton extensions fit. Boxes for different pairs are disjoint.

In [W11.2](signed11.md) the Haar divergence cancellation and path derivative still hold. The new interface costs an extra O(H t³) in the sum of local seam sizes over any radius t≥1 ball. For an edge crossing it use size O(H). Indeed the two paths have total length O(H) and sum of square roots of segment lengths O(√H), including the connector. Segment sorting and rectangular second moments give C H/λ for its deviation. Paths not crossing the interface keep their ordinary estimates, since the common connector cancels in the second half. Consequently all four bounds of AR30.3 survive with the same powers and all local words have the required moments.

There is one additional point in the singleton residual [S11.1](stokes11.md). Its smooth weights have size O(M^−4) and first differences O(M^−5) inside a radius O(M) box. Split their sum into the two time regions. The upper tree admits S11 directly with the common connector acting by a single rotation. For the lower portion use its virtual complete H-tree, multiplying the weights by 1_{time<jm}. This is only a norm estimate. The frames actually used below the interface have not changed. In the aligned-square proof S11.4 no modification is needed for individual squares of the complete tree. In a spatial plane the extra indicator is constant. In a plane containing time the child-minus-parent mean may now cost C M^−4 when the parent straddles jm. At dyadic side u≤M there are at most C M/u such child squares per plane, with O(M²) planes. The additional second-norm cost at this level is at most

    C M² (M/u) M^−4 [u+u³ √log(2u)/λ].

Summing gives O(log(2M)/M + M√log(2M)/λ) as required. A single jump cannot be treated as a smooth weight without this count.

Thus AR30 §§2–4 apply inside each joined box with no omitted rows. For derivatives of the entries in other boxes the answer is exactly zero, so take the direct sum of the two-packet covariances as target. This choice avoids any finite-size covariance replacement between separate pairs. Within a box the cutoff discrepancy is estimated by the same Bessel bound on the two disjoint supports, regardless of their grid offset. All constants in AR30.4 are uniform over the stated lags. On the actual Wilson law the resulting KL per label to the independent pair reference and the expected mismatch fraction in a coupling are both O(λ^−b) for some b>0. This follows from the explicit powers in AR30 and holds after Perron passage at fixed cutoff. The individual references use the true displaced infinite-lattice Gaussian kernel. This argument does not turn the Wilson boxes into independent experiments.

## Paying for growing products

Use the conditional products u_S, v_S of EX30 §6 for h-subsets S, with left channels at time zero and right channels at zero before shifting. Write F_S,G_S for the two compressed vectors. By the same telescoping and KL chain estimate as EX30.8, for all the lags,

    |average_S ⟨F_S,ℛ^(jm)G_S⟩ − (L_{j,M,m}/d₀)^h|
           ≤ h C₀^h λ^(−b')                                   (SW30.2)

for fixed b'>0 after the Pinsker loss. Here d₀ is the Gaussian bit standard deviation and L_{j,M,m} the Gaussian bit covariance at this offset. The product family in the past remains orthonormal before compression. In particular no different orthogonalization is being used to estimate different coefficients of a polynomial.

The recurrence of EX30 §7 gives L_{j,M,m}/d₀ as a Laplace moment at j of a positive measure κ of mass ≤1. The energy variable for its underlying one-color measure ν is now **mω**, with ω the lattice frequency. The time weights have size M and separations M+v−u before applying the lag. As before κ dominates a fixed positive multiple of ν*ν. We claim

    ν([A/(2h), B/(2h)]) ≥ c > 0,    κ^{*h}([A,B]) ≥ c₁^h.        (SW30.3)

Restrict to a fixed open cone segment in hm p with radius strictly between A/2 and B/2 away from the axis 3 and its orthogonal plane, so hmω has the desired range eventually. The annulus in M p has radii bounded above and away from zero since a/2<M/(hm)≤a. Choose a sufficiently small that the spatial bump transform is bounded below there by continuity near zero. The finite-difference factor is bounded below in scaled coordinates too, with constants depending on a,k. Hence the spatial transform including the normalization is ≥c M in modulus. The kernel with numerator is ≥c/M, time pairs have weighted mass ≥c M² and volume is ≥c M^−3. This proves the first bound, and the convolution proves the second. The crucial improvement over EX30.9 is the absence of h in the single-factor lower bound.

Choose the polynomial W and inner interval as in EX30 §7, so sup W≤1 on [0,1], W≥exp(−c_in) on exp(−[A,B]) and W≤exp(−c_out) outside exp(−I), with c_out>c_in>0. Fix this interval and polynomial before choosing a. With N=ceil(Kh) the reference pairing for W^N is ≥L=exp(−c_in N)c₁^h. Choose K large enough that exp(−c_out N)≤L/4. The needed lag bound K' is now fixed by the degree. The sum of absolute coefficients is at most exp(CN). Choose ζ sufficiently small that exp(CN)h C₀^h λ^(−b')≤L/4 eventually. As in EX30 the averaged pairing restricted to I is at least L/2, with the outside leakage controlled in operator norm even though the cross measures can be signed. Bessel gives rank ≥binom(s,h)L²/4. Thus its log is ≥h log(s/h)−O(h), proving (SW30.1).

## Falsification and remaining scale loss

The free massless comparison itself has this supply of low energies. Independent sampling across the cut destroys L_{j,M,m}. The combinatorial growth uses shared bits with conditional normalization, and is not a count of independent samples. The estimate requires full polynomial slack and does not exclude rare lower energies. If the matching length in lattice units greatly exceeds m, these bounded packet-energy windows are at high physical energy. Larger replicated products would require either a smaller comparison cost or a way to prevent exponential amplification of its errors. No physical continuum or group-general conclusion follows.
