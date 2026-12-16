# CP31. Testing the missing momentum planes and the geometry of a shared bit

16 December 2026 UTC. Two adversarial controls for [J31](jet31.md). These deliberately change the system. Neither construction is a counterexample to a conjecture about pure Wilson dynamics. The first preserves the stated qualitative per-bit comparisons to the **same** AR30 Gaussian reference. The second has a local finite-state generator and needs no Wilson premises.

## 1. A vanishing admixture can carry a normalized slow direction

Take the growing cells, b=Dm and n=bN from J31 with even N. Fix any nonempty subset S of the three spatial axes, d=|S|. Write F for the remaining axes, f=3−d. Use a centered Gaussian field Y independent of the Wilson field, of variance one and with product covariance on the spatial torus times infinite time. Along a periodic axis use

    c_γ(l)=[exp(−γl)+exp(−γ(n−l))]/[1+exp(−γn)],     0≤l≤n.

Use γ=1/n² in S, γ=1/b in F. Along time use exp(−|t|/n²). Each circle factor is the normalized periodization of the positive definite exponential. Its precision is proportional to the circulant with diagonal 1+ρ² and neighbors −ρ, ρ=exp(−γ), by the geometric series. Thus these fields exist. One may first periodize time, then take its length to infinity. The precision in four dimensions is the tensor product of these nearest-neighbor precisions, up to scale. In each axis the coupling across a cut is a positive multiple of the positive definite transverse precision. The Gaussian transfer is positive by the exponential inner-product expansion, with nonnegative kernel. This respects positivity in every axis even though the rates need not be identical. Including independent copies with all coordinate permutations restores permutation symmetry on a four-cube if desired.

Let p_W denote the stipulated reading probability on each cell. At the translated spatial basepoint and last time site of the cell use instead

    p'=(1−a)p_W+a(1/2+sin(Y)/4),        0<a<1,    a→0.

The Wilson component is untouched. The reading and the combined dynamics have changed. Each probability stays in [1/4,3/4]. For any array of s cells use common uniforms to couple the old and new bits, so the expected number of mismatches is at most a times s. This also holds conditionally on the combined remote raw exterior, in the sense of conditional expected count. Given that exterior the original bit law still uses only the Wilson exterior, by independence. The conditional entropy difference averaged over the exterior is ≤s h₂(a) for a≤1/2 by the binary error encoding argument in AR30. For the unchanged Gaussian bit reference Q, changing one bit changes log Q by at most log 3, since every one-bit conditional probability given the other bits lies in [1/4,3/4]. Thus

    E D(P'_{bits|exterior} ‖ Q) / s
      ≤ E D(P_{bits|Wilson exterior} ‖ Q) / s + h₂(a)+a log 3.

Here h₂ is binary entropy in nats. The bound also works unconditionally. For the Gaussian exterior take sites outside the same buffer as the raw Wilson exterior. This preserves the vanishing-error conclusions of AR30.1 and EX30.1, with a changed error rate, including the term C(m/R)^(k+2) in EX30. It does not preserve the derivation of those conclusions from the pure action.

### A coherent response on a coordinate plane

Use J31 past cells with last time −1. Take the single grid frequency with zero coordinates on S and π in F. To compare the two contributions, average over the d slow axes with factor N^−d and sum with character signs on the f fast axes with factor N^(−f/2). These common factors will cancel in the final squared-norm ratio.

First consider the original centered Wilson probability mark, noise already integrated out. With the fast coordinates fixed, the variance of its average over the slow axes is bounded by

    C (e_λ + 1/N),

where e_λ→0 is an unperturbed Wilson uniform bound for the pair errors in AR30. Indeed, for two disjoint cells the conditional product channel gives the same covariance as the two probability marks. The reference covariance is absolutely summable on the d-dimensional grid by the second Green difference bound of AR30 §6 and the bounded radial covariance formula. For displacements too close to half a period for the AR30 margin, including a cell width, use the trivial bound on O(N^(d−1)) displacements. The diagonal costs O(N^−d). Translating a shortest representative into an unwrapped rectangle is allowed. This proof needs a uniform two-cell error, not uniform joint variation of a growing array.

The averaging does not enlarge the slab width in any fast axis. Apply the final directional projection estimate in J31 §5 successively there, with θ_i=π. The bound is still C(e_λ+1/N) for the full weighted mark in ordinary probability norm, hence also for its cut image and all propagates.

Now let g_Y be the cut vector of the indicated weighted combination of sin(Y) at time −1. For two standard Gaussians of covariance c, their sine covariance is exp(−1)sinh(c) by their joint characteristic function. By stationarity and reversibility, the squared norm after propagation by t is the covariance with the same weighted combination across time 2(t+1). Thus

    ‖ℛ_Y^t g_Y‖² = exp(−1) N^−d Σ_{l∈(ℤ/N)³} (−1)^(Σ_{j∈F}l_j)
        sinh( exp(−2(t+1)/n²) ∏_i c_{γ_i}(b l_i) ).

For t=o(n²) this converges to the same strictly positive constant as at t=0. Indeed the slow factors tend to one uniformly and the fast factors are bounded by 2 exp(−cyclic distance in grid units), giving summable domination in F. Expand sinh. The limiting sum is

    exp(−1) Σ_{k odd ≥1} (1/k!) [(1−exp(−k))/(1+exp(−k))]^f > 0.

For f=0 the power is one. For f=2 only **one** coordinate is zero.

Finally take a=(e_λ+1/N)^(1/4) at sufficiently large cutoff. In the combined stationary chain the two centered cut components are orthogonal at every t and squared norms add with weights (1−a)² and a²/16. The Wilson contribution is o(a²). Hence for the modified cut vector g',

    ‖ℛ_combined^t g'‖² / ‖g'‖² → 1      at t=7r.

Indeed 7r=o(n²) in the AR30 regime. The normalized squared weight at energies above 1/t tends to zero by the bound 1−exp(−2) on the loss there. Thus even individual coordinate planes can matter. The constant character is the case d=3. This is an obstruction to using the available information and analyticity bounds alone. An estimate using the exact SU(2) dynamics could exclude the extra field.

## 2. What happens when the sites of the tensor price move

The [shared-bit formula, lines 140–166](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L140-L166) assigns normalized mean width to a finite configuration in a Euclidean spectral flat. Place sites at ±g_i in the real Hilbert space of propagated vectors, with at most s positive labels. The price obeys

    2 max_i ‖g_i‖ ≤ W ≤ √(4π log(2s)) max_i ‖g_i‖

by the segment bound and the Gaussian exponential-moment bound on the maximum over both signs. No independence of those projections is required. The width may tend to zero even when a unit coefficient combination survives.

On the n³ spatial torus of independent uniform signs run nearest-neighbor swaps at rate one per unoriented edge and refresh each site to a fair sign at rate n^−2. The finite chain is reversible and positivity improving at positive time. Its semigroup is PSD. A Walsh product χ_A of k≥1 distinct signs evolves as exp(−tk/n²) times the average of χ over k-subsets obtained by random swaps. This follows by applying both generators to the products. At t=n its squared norm is the diagonal transition amplitude at 2n,

    ‖P_n χ_A‖² ≤ exp(−2k/n) min(1,C k n^−3/2) ≤ C' n^−1/2.

To return the set, one tagged label from it must end in the same set. The tagged random walk has heat kernel at 2n bounded by C n^−3/2 by summing exp(−8n Σ sin²(π l_j/n))/n³ in centered Fourier coordinates. In degree one this gives ‖P_n χ_i‖²≤C n^−3/2. Even the moving-site width over all singletons tends to zero. Yet the unit vector n^−3/2 Σ χ_i has norm exp(−1/n) after evolution because swaps preserve that sum. This example explicitly has a unique stationary constant at every n and no uniform lower spectral edge.

There is an exact price test at a cost. For a real PSD s by s propagated Gram G, place sites at ±G^j e_i for j≥1. Then

    2‖G‖^j/√s ≤ W_j ≤ √(4π log(2s)) ‖G‖^j.

For the lower bound a top unit eigenvector has at least one coordinate of modulus ≥1/√s. Taking j-th roots recovers the operator norm with vanishing multiplicative loss if j≫log(2s). These matrix powers require coherent index contractions. Repeating the measurement independently merely adds log prices. No cheap norm estimate follows without bounding the powers on the actual law.

## Scope and next test

The three fresh proof and challenge workers on this link follow-up used OpenAI GPT-6.3 Astra with persistent reasoning, the strongest listed selection. Lead recorded at the exposed GPT-6 family level, effort unspecified. No independent or formal proof status. J31 and the present controls test the linked tensor ideas while retaining the distinct Alpöge source record in the prior handoff. The next obligation is a Wilson-specific inequality on the near-plane components at physical scales, including possible coherent accumulation of small local errors. A useful test is to keep a nonzero lower bound on the normalized response of the auxiliary field above and identify the exact pure-action step it fails. The sparse packet span itself has no proved coverage of the required continuum low-energy sector.
