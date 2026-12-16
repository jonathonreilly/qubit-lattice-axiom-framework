# L30. A decaying heat cost per spatial site and the number of independent circles

16 December 2026 UTC. Supplied ordinary isotropic SU(2), probability Haar and the conventions of [L29](lift29.md) and [MP29](packing29.md). Same-lineage working proof. The local analytic input is the direct Gaussian comparison at the end of [N17](norm17.md), with [H17.3](heat17.md) and the rectangular estimate used there. This gives an actual upper bound on growing-box heat, conditional on those earlier arguments. There is no matching or spectral gap assertion.

## 1. Statement and strategy

The first proof gives the power 1/30. Section 8 improves it to **1/14 with positive slack** by using the same local Ward estimates before the variation comparison.

Write λ=√β, N=n³, let r be the Wilson Perron top and R=T/r. For even n and even u both at least 1024 times the dyadic ceiling of √λ, and β sufficiently large, put M(u)=Tr R^u and p(u)=M(2u)/M(u)². For each fixed 0<ε<1/30,

    log M(u) ≤ C_ε N β^(−1/30+ε),
    p(u) ≥ exp(−2 C_ε N β^(−1/30+ε)).                       (L30.1)

These inequalities hold separately with R replaced by RΠ for the commuting flat-neutral projection Π. Indeed the ordinary heat dominates the projected heat with the same top, and either numerator M(2u) is at least one. No comparison of the two purities or identification of their endpoint laws is needed. The heat estimate extends to longer periods by monotonicity. At fixed β the right side for log heat is still extensive. The improvement over [H17.2](heat17.md) concerns the coefficient in the joint limit.

At opposite times on the **ordinary** u-circle let X,Y be all raw spatial links, with joint density J(x,y)=A(x,y)²/M(u), A=R^(u/2). If m is the marginal density, the affinity with the product of marginals is ⟨√m,A√m⟩/√M(u) ≤ 1/√M(u). Jensen in J therefore gives

    log M(u) ≤ I(X;Y).                                          (L30.2)

This is the forward version of [I18.1](audit18.md) and [L29.5](lift29.md). The new point is to bound the **whole** information by local slice-to-shell comparisons without requiring a product approximation to a dense array. All the information below is under one true ordinary circle until the Gaussian comparison is explicitly made.

## 2. The slice chain and a thin separating shell

Fix 0<α<1/15 and take b the dyadic floor of λ^α. Work at b sufficiently large. Tile a subset of the spatial torus by disjoint cubes of b³ sites, separated by gaps of at least 20 sites in each tiled coordinate, using floor(n/(b+20)) cubes per axis and leaving the remainder in the final gap. Let X_i contain **all three** positive spatial links with lower vertex in cube i at time zero, including outgoing links. Z denotes the remaining links of X. There are O(N/b) links in Z since b²≤n. The information chain gives

    I(X;Y) ≤ Σ_i I(X_i ; Y,X_1,...,X_{i−1}) + I(Z;Y | all X_i).

The last term is O((N/b) log(2λ)). Indeed order its links individually. Conditional on all other raw links a single link has density proportional to exp(v·q) on the unit three-sphere, |v|≤6β. Its maximum is ≤C(1+β)^(3/2) by integrating on an angular ball of radius (1+6β)^(−1/2) about the maximizer. Conditioning on fewer other links averages such densities. The upper differential entropy relative to probability Haar is zero and the lower is minus the log of that maximum. Apply the conditional chain rule. No independence of the residual links is used.

For one cube take coordinates 0,...,b−1. In four dimensions form the region of lower vertices

    D = [−5,b+4]³ × [−b,b]

with integer coordinates, and let S consist of every positive link of every orientation based in the outer one-site layer, i.e. in the sup-norm enlargement by one minus D. Write U=X_i. A plaquette involves lower vertices at sup distance at most one from one another. Thus all links based inside D are conditionally independent of the far exterior given S, by factorization of the actual raw Wilson density. Y and all earlier X_j are in that far exterior. Consequently

    I(X_i ; Y,X_1,...,X_{i−1}) ≤ I(U;S).                      (L30.3)

Both sets together have O(b³) links. Their incident vertex sets are disjoint. The latter detail prevents a shared auxiliary gauge from simulating an information channel. No shell from another cube has been added as a conditioning variable. It suffices to prove I(U;S) ≤ C_α b² log(2λ).

## 3. From the rooted Gaussian to raw links on this shell

Choose a dyadic patch of side B=8b containing the region and the endpoints of all the specified links, aligned in a translated N17 grid with its outer margins. For large λ, B≤√λ/4. Use the final direct comparison of [N17](norm17.md), with σ=b^(−3). The signed variation error for its tuple of rooted non-tree quaternion links relative to the clipped upper-chart Gaussian is at most

    C[b^5/λ² + b^(−1) + b^(13/2) λ^(−1/2) log^C(2λ)
                      + b^13/λ + b^(17/2)/λ] ≤ C_α/b.        (L30.4)

Here and below the earlier N17 proof is an input. To specify its use on the present rectangles, the T≥L convention of [match17](match17.md) is unnecessary for this finite patch version. H17.3 bounds elementary moments on each ordinary rectangular torus. The two one-axis trace steps for rectangles in [cylinder11](cylinder11.md), paragraph following its statement, use positivity and each axis's own half-period. Our smallest period suffices for both, also when u<n. Stokes sorting, Haar differentiation and the cut-off Green arguments take place in the embedded patch. None requires relabeling two unequal sides as a symmetry or taking a Perron limit. One may also rotate the choice of longest axis in the moment proof. We use no rectangular extension of the *projected* local law.

Here is a convenient realization of the N17 Gaussian. On the positive links of the infinite lattice use three independent colors of a real Gaussian 1-form A₀, with independent orientations and scalar covariance G=Δ^(−1) in each component. Δ is the positive nearest-neighbor Laplacian with symbol 4Σ sin²(k_i/2). Its inverse is locally integrable in four dimensions. The covariance of dA₀ is dd*Δ^(−1), the N17 projection. The signed face list of a rooted non-tree link telescopes to its fundamental tree cycle. Hence its Gaussian entry is exactly the signed sum H_e of A₀ along the tree path, link, and reversed tree path. The common prefix up to the lower patch corner cancels. The two internal paths have length O(b). In particular E|H_e|²≤Cb² by bounded single-link variance. This construction uses the **joint** cycle covariance.

Take instead the synthetic raw patch

    Q_e = g_x exp(A₀,e / λ) g_y^(-1),   e=(x,y),

identifying colors with imaginary quaternions and using independent Haar g_x at vertices, independent of A₀. For comparison, transform the exp-links first into the same tree gauge as N17. Their non-tree entries are ordered products along the cycles above. The random vertex rotations remove any dependence on this choice of gauge. Likewise applying independent Haar rotations to the rooted Wilson tuple with identity tree links recovers its exact raw patch marginal. For each original field the rooted tuple is a vertex transform of that field, even when its prefix uses exterior links. Further independent vertex Haar rotations absorb that transform conditionally, then ordinary gauge invariance gives the marginal. No assertion of independence of rooted coordinates and the original gauge frames is needed.

For each non-tree link the expected geodesic distance between the synthetic tree product and the clipped upper-chart image of H_e/λ is ≤Cb²/λ². Indeed the curve of ordered products with all exponents multiplied by t has second derivative bounded by (Σ |A₀,f|/λ)² over the cycle with repetitions. Its value and derivative at zero are 1 and H_e/λ. The clipped chart differs from 1+H_e/λ by ≤C|H_e/λ|², also on the clipped part |H_e/λ|>1/4. Use chord to geodesic comparison on the sphere and the second moment estimate. Tree links coincide exactly. The same rotations on both tuples preserve these distances.

## 4. Entropy transfer at the natural link resolution

Apply independent left rotations uniform in a geodesic ball of radius h=1/(λb) to each of the O(b³) retained links in (U,S). Denote smoothed variables by primes. The distance in signed variation between two such single-link kernels is ≤C min(1,d/h) for input distance d, by the shell volumes of concentric balls of radii h±d when d<h/2 and the trivial bound otherwise. Tensor telescoping, the preceding coupling and (L30.4) show that actual and synthetic **smoothed** joint laws differ by at most

    δ ≤ C_α/b + C b³ b²/(λ² h) ≤ C'_α/b.                     (L30.5)

Only the observed links are counted in the smoothing step. All three smoothed densities (joint and two marginals) are bounded relative to probability Haar by K=(C/h³)^(C b³). The entropy modulus of [I17](info17.md) costs at most δ[1+2 log K+log(1/δ)] for each, by integrating the pointwise modulus for x log x and Jensen. Thus the mutual information changes by O_α(b² log(2λ)) in passing between the two smoothed laws.

Smoothing the actual field cannot have discarded large information. For a fixed collection of shifts on the retained links, let P_g be the translated full circle law and P the unshifted law. Then D(P_g||P)=β E_P[H(gU_full)−H(U_full)] for the Wilson action before multiplication by β. Follow the shifts at constant speeds ≤h from the identity. The first variation in expectation vanishes by Haar translation of the partition integral. Each touched face has second derivative bounded by the square of the sum of the speeds on that face, including inverses. Each shifted link meets six faces. Therefore D(P_g||P)≤Cβ b³ h². Marginalizing to the retained links can only reduce this bound. For their joint law the entropy gain under mixing the shifts equals the average translated divergence from the original minus the divergence of the mixture from the original, by invariance of Haar entropy under fixed shifts. The two marginal entropy gains are nonnegative by concavity. It follows that

    I(U;S) ≤ I(U';S') + Cβ b³ h²
           ≤ I(A₀ on U ; A₀ on S) + C_α b² log(2λ).           (L30.6)

In the second step the synthetic smoothed variables use independent private randomness on the two sets, by disjointness of their incident vertices. Data processing is in that direction. No inverse stability of the chart or of the noisy channel is asserted.

## 5. A Gaussian area estimate and conclusion

For one orientation and color let C be the covariance on the slice subset and C₁ the conditional covariance given its shell. The Gaussian covariance on any finite set is ≥I/16 by its Fourier symbol, hence C₁≥I/16 by minimizing the joint quadratic form over shell coefficients. The information is at most

    (1/2) log det(I+C₁^(−1/2)(C−C₁)C₁^(−1/2))
        ≤ 8 Tr(C−C₁).

For a slice point x the conditional mean is the harmonic average of shell values at first exit from D by simple random walk. Indeed the covariance of its residual with every shell value vanishes by discrete harmonicity of G(·−y) in D for each y on the shell. Gaussian orthogonality suffices. Thus the diagonal loss is the exit average of G(x−z), at most C/(1+dist(x,Dᶜ))² by the lattice Green estimate used in [W10.5](ward10.md). Each distance layer on the slice contains O(b²) points, including the deepest layer since the time boundary is at distance b+1. Summing the convergent inverse squares and the fixed number of colors and orientations gives O(b²). Equivalently the killed Green matrix has this diagonal deficit compared with full space, without counting any shell labels as independent experiments.

Equations (L30.2–6) give log M(u) ≤ C_α N log(2λ)/b. Choose α<1/15 sufficiently close to 1/15, absorbing the logarithm, to get (L30.1). For the normalized Hamiltonian with spacing a, rank below physical energy E is therefore ≤ exp(auE+C_ε N β^(−1/30+ε)). The same rank conclusion applies to the indicated projected space. On the MP29 boxes the estimate still has N=(L/a)³ in its exponent. It does not achieve log M=O(log L).

## 6. Iterating on independent circles and paying for repeated labels

Let C now denote T^u/Tr T^u in either sector consistently and write p=Tr C². On k≥2 iid complete u-circles use every unordered pair of opposite endpoint pairs to form the [L29](lift29.md) readings F_ij=2W_ij/(1+W_ij²). Their mean is p. For **overlapping** pairs,

    E F_12 F_13 ≤ 4 E W_12 W_13 = 4 Tr C³ ≤ 4p^(3/2).         (L30.7)

Multiplying the two ratios by the three native squared arc kernels cancels both copies of the first diagonal entry, leaving exactly the alternating six-edge cycle through all three x and all three y labels. Its denominator is (Tr T^u)³. More generally the product of the ratios for two disjoint-transposition matchings on the same k labels integrates to the product of Tr C^j over cycle lengths j of the relative permutation. The two permuted arc products remain after diagonal cancellation. A common edge contributes two fixed points, each of weight one. This is why treating the pair list as iid is incorrect.

Set m=k(k−1)/2, D=Σ_{i<j} F_ij and z=mp. Disjoint pairs are independent. Counting ordered overlapping pairs yields

    Var(D/m)/p² ≤ 1/(mp) + 4 k(k−1)(k−2)/(m² √p)
                 ≤ 1/(mp) + 16/(k√p).                        (L30.8)

Thus k of order ε₀^(−2) p₀^(−1/2) suffices for fixed-confidence relative error ε₀∈(0,1) given p≥p₀>0, by Chebyshev. For example k≥256 ε₀^(−2)/√p₀ gives failure probability below 1/4. Independent batch medians cost O(log(1/δ₀)) batches for failure δ₀ by a binomial tail bound. Each batch pays k full circles and up to k² fully marginalized half-arc values. With [L25.3](lift25.md) each of m log-ratios accurate to η costs O(β²N²η^(−2) log(m/δ₀)) true conditional bridge draws for simultaneous error probability δ₀ per batch. This additional oracle remains expensive. A simultaneous log error η multiplies the reported mean by factors within exp(±η). The unconditional floor (L30.1) still permits an exponential sample price.

There is also a bounded test with no prior floor. Let B=E min(1,D). Then B≤min(1,z). If z≥1, (L30.8) gives E D²≤18 z², so Cauchy on D≥z/2 yields B≥1/144. Consequently B bounded below at k=ceil(L^(κ/2)), 0<κ<3, suffices for the MP29 polynomial threshold, and p≥cL^(−κ) achieves a constant B upon a fixed enlargement of k. This is an equivalence up to constants, with all reused labels priced. No such bound on B at these k is proved here.

## 7. Controls, sources and remaining obstruction

As a massless control take independent scalar oscillator modes of frequencies |2πj/L|, j∈ℤ³ excluding zero, with normalized vacuum energy zero. At t=au=C log L the cube 0<|j|_∞≤L/(12t) gives −log p≥c(L/t)³ by multiplying tanh(t|2πj/L|/2) over modes. Conversely log M=O((L/t)³) by expanding −log(1−e^(−x)) and bounding the exponential lattice sum off zero by C x^(−3) for frequency scale x. Thus even a vanishing per-site heat cost can coexist with failure of every polynomial swap floor. For instance a=β^(−1), L=β, with even rounding of n,u, makes this heat satisfy the size bound (L30.1) while B→0 at any polynomial k. This control is outside Wilson. The Gaussian estimate in §5 itself used a massless covariance.

The main unresolved issue is a much stronger reduction of the information transmitted through the **joint** boundary region. Summing adjacent shell costs loses the distance to the opposite slice. The N17 scale is microscopic. Neither exponential decay through successive shells nor a uniform reconstruction and matching theorem follows. The supplied SU(2) positive edge and the general compact simple group problem remain open.

Scope search covered the branch discussions H17, N17, I17, I18, L25, L29, MP29, the working local notes for subextensive heat, shells and birthday estimators, main and open PR searches for Wilson subextensive heat, birthday and mutual information. No priority claim. Context includes Markus Schröfl and Stefan Floerchinger on [Gaussian mutual information](https://doi.org/10.1007/s00023-024-01522-2), Matthew Hastings, Iván González, Ann Kallin and Roger Melko on [two-copy swap measurements](https://arxiv.org/abs/1001.2335), and Ilias Diakonikolas, Themis Gouleakis, John Peebles and Eric Price on [collision testers](https://cjtcs.cs.uchicago.edu/articles/2019/1/contents.html). The finite inequalities here are derived above.

Reopened Levent Alpöge's November [original note](https://alpo.ge/remark.pdf) pp. 1, 3–4, extracted lines 22–31, 101–109, 168–190. The relevant ideas are iterated multiplicity, keeping the period fixed, and pricing norms and extra averaging. Separately read the December Alpöge–Anonymous–Claude [MIT source record](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) lines 0–18 and [project-zeros checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) lines 0–23, reporting the 12 December receipt and checks. In the [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P) read M77734.lean 63–112, blob 2a835af352a5c77b47046bbcad95e09fe1d9e46f (simultaneous modulus conditions, two witness families and separate costs at 69–92), and M24888.lean 85–145, blob c01a8f45aea3c8b2a0d76563f32d2d218b00e5f6. Beyond the R29 prefix, lines 97–100 actually choose the family over the product index by w632221. Lines 101–114 set common powers and 121–145 bound the size-dependent overhead including the cardinality and logarithmic factors. The analogy is the need for one size and tolerance that afford all the terms, here (L30.4–5) and the overlap charge (L30.7). No arithmetic result is a premise. No official archive identity or Lean replay was established.

[Finite diagnostics](lift30.py) exercise the shell geometry, Gaussian covariance, collision moments, exponents and controls. These are same-lineage tests only.

## 8. Stronger exponent via Lipschitz comparison and a bounded divergence cost

The exponent in (L30.1) can be replaced by **1/14** with arbitrary positive slack 0<ε<1/14, using the Ward remainder estimates (N17.3–8) directly. This extension keeps the same rectangles and shell and uses b the dyadic floor of λ^α for any fixed 0<α<1/7. The smaller variation range of (L30.4) is no longer needed. We give the details because merely changing the b exponent in (L30.4) fails.

First let X₀ be the scaled imaginary parts of the rooted non-tree entries, Z₀=JF their N17 linearization and H the cycle Gaussian of §3 with covariance Σ. From the last covariance estimate in N17, Σ≥I/16. For every smooth Euclidean 1-Lipschitz test f, the Stein solution obtained by integrating the centered OU semigroup satisfies

    sup |∇v| ≤ 1,     sup ||∇²v||_HS ≤ 4.

Indeed differentiating once gives e^(−t) times an averaged gradient. For the second derivative integrate by parts in the standard Gaussian of the semigroup noise. The matrix before multiplying by Σ^(−1/2) has entries E[(∂_i f)(e^(−t)z+√(1−e^(−2t))H) G_j] with G standard, H=Σ^(1/2)G. Its squared Hilbert–Schmidt norm is ≤1 by summing Bessel's inequality over i. Integrate e^(−2t)/√(1−e^(−2t)) from 0 to infinity to get one. The N17 Ward identity applied to v and the conversion estimate (N17.4) now give

    W₁(X₀,H) ≤ C[b^(7/2) λ^(−1/2) log^C(2λ)
                         + b^7/λ + b^(11/2)/λ] ≤ C_α.        (L30.9)

Here W₁ uses Euclidean distance. Smooth approximation of Lipschitz tests and Kantorovich–Rubinstein duality are used on finite-dimensional Euclidean space with finite first moments. The compact Wilson arguments lie in bounded sets at fixed cutoff. The support and identity estimates N17.3–8 only need B≤R/4, not the later variation exponents.

Use a Lipschitz inverse chart obtained by projecting the imaginary argument radially onto the ball of radius 1/4 before taking the upper chart. In scaled variables its Lipschitz constant is C/λ. It agrees with the actual rooted entries except on a set of probability ≤Cb^5/λ² by (N17.3) and the seam count. The argument of §3 for the ordered products still applies, now with second moment of the distance error ≤Cb^4/λ^4 by Gaussian fourth moments. Couple the Gaussian H to A₀ by its conditional law and rotate both fields with the same independent vertex gauges. In the product Euclidean sum-of-squares metric d of single-link geodesic distances on (U,S), the resulting raw coupling has

    λ E d ≤ C[W₁(X₀,H) + b^(13/2)/λ + b^(7/2)/λ] ≤ C_α.     (L30.10)

The bad-chart event costs at most Cb^(3/2) in d before multiplying by λ. Each synthetic product error enters through the square root of the sum of second moments. These are coupling estimates, with no oracle assumption.

For each of U and S separately, independently choose a fair bit. In one case apply independent left rotations of density proportional to exp(−h(q)/r₀²) on each link, h(q)=1−Re q, r₀=1/(λ√b). In the other case return an independent product Haar sample for that whole set. Hide both bits. Call P and Q the resulting joint output laws from actual and synthetic raw inputs. The first branch has mean squared geodesic displacement O(r₀²) by radial integration. As in §4, on the event both first branches were selected the information decreases by at most Cβ b³r₀²=Cb². With visible flags, information is the average of conditional informations since the bits are independent and local. Forgetting the flags costs at most 2 log 2. Thus

    I(U;S) ≤ 4 I_P + C b².

For fixed inputs at distance d the divergence between the two joint output kernels is ≤ C d²/r₀², by convexity and the single-link rotation cost (the log density is linear in the quaternion with coefficient r₀^(−2), and the noise mean is a scalar times identity of modulus ≤1). It is also ≤ C b³ log(2λ) since the output density is at least 1/4 and at most (C/r₀³)^(C b³) relative to product Haar. Take the geometric mean of these two bounds and apply joint convexity to the coupling (L30.10). This proves

    D(P||Q) ≤ C b² √log(2λ) · λ E d ≤ C_α b² √log(2λ).      (L30.11)

Finally let Q_* be the product of the Q marginals. For 0<t<1,

    log E_Q (dQ/dQ_*)^t ≤ (t+t²) I(A₀ on U ; A₀ on S).

Indeed local independent channels decrease the left side by conditional Jensen on the likelihood under the product reference. Whiten the original two Gaussian vectors and take singular values ρ of their cross covariance. Gaussian integration in each pair gives −(t/2)log(1−ρ²)−(1/2)log(1−t²ρ²), bounded by −(t+t²)log(1−ρ²)/2 by concavity of log. All ρ<1 by strict covariance positivity. The entropy variational bound with t=1/2 now yields

    I_P ≤ D(P||Q_*) ≤ 3 D(P||Q) + (3/2) I(A₀ on U ; A₀ on S).

Use §5 and sum as in §2. This proves log M(u) ≤ C_α N log(2λ)/b and the asserted exponent 1/14 with slack. Both the uniform branch and the Rényi estimate matter. An unbounded quadratic cost cannot be integrated from a first moment alone, and a small divergence to an arbitrary reference does not by itself bound mutual information. The resulting bound remains far above the MP29 target.
