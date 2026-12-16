# GR29. Weighted polynomial degrees and an exterior approximation bound for the Wilson slice

16 December 2026 UTC. OpenAI GPT-6.3 Astra (persistent worker selection), same-family exploratory derivation. Supplied isotropic SU(2) Wilson transfer on a periodic spatial cube of side n≥4, β>0. This uses the true Perron slice π and temporal-gauge transfer R of [W28](wedge28.md), with the stationary triple of W28.2. Everything holds on the raw slice and hence on the invariant and optionally flat-neutral sectors. No construction, matched trajectory, positive physical gap or independent verification is inferred.

## Result

Write f as a finite sum of products of single-link quaternion polynomials, with link degrees b_{α,e} for term α (zero on unused links). For a nonempty set S of s spatial links define

    w(k) = k(k+2+12β),     c_n = 3n/floor(n/2),
    M = c_n max_α Σ_{e in S} w(b_{α,e}),
    q = max_α #{e in S : b_{α,e}>0},    b = max_{α,e in S} b_{α,e}.
    D_S(f) = E_π Σ_{e in S} |∇_e f|²,    E(f) = ⟨f,(I−R)f⟩_π.

Assume q≥1, the other case being constant in S. Let Π_S average exactly the S links in product Haar at fixed complement, not in the Wilson conditional. Put

    B = w(b),    C = [∏_{j=1}^b (1+√3 B/[j(j+2)]) − 1]/√B,
    L = Σ_{k=1}^q √[binom(s,k)/k!] (C√M)^k,     γ = (1+√2)/2.

Then with all norms in L²(π),

    D_S(f) ≤ M ⟨f,(I−R²)(I+R²)^(-1) f⟩ ≤ γ M E(f),                (GR1)
    ‖f−Π_S f‖² ≤ (L²/M) D_S(f) ≤ γ L² E(f).                       (GR2)

In particular if every nonconstant Haar tensor harmonic of f meets S then Π_S f is constant and

    E(f) ≥ Var_π(f)/(γ L²).                                        (GR3)

There is no bound on degrees or support outside S. In GR1 with S the full slice one can use M≤c_n q b(b+2+12β), improving W28.14 and the subsequent transfer conversion. For fixed b,q, L²=O_{b,q}(s^q(1+β)^(2bq)). The dependence on s allows a common set meeting every nonconstant term, even when those terms extend arbitrarily far outside it.

## Proof of GR1

Condition the middle spatial slice X of a stationary triple (Z,X,Y) on both neighboring slices and the complement of a collection of links no two of which belong to a common spatial plaquette. The selected coordinates have independent S³ laws with densities proportional to exp(r x), where x is the latitude in the respective resultant direction and 0≤r≤6β. There are four spatial staples and two temporal neighbors. A zero field permits any axis.

The following matrix estimate keeps the actual orthogonal degree, including its zero coefficient. For a transverse S² harmonic of order j write a link function as (1−x²)^(j/2) Q(x) times that harmonic. This decomposition follows by removing traces from each transverse homogeneous polynomial. An original polynomial of degree b' has deg Q≤b'−j. In the weight (1−x²)^(j+1/2) exp(r x) dx choose orthonormal polynomials with positive leading coefficients, indexed by h≥0, and set k=h+j. The energy matrix H in each such sector is the matrix of

    −(1−x²)Q'' + [(2j+3)x−r(1−x²)]Q' + [j(j+2)+r j x]Q.

Indeed the round Laplacian has radial part (1−x²)∂²−3x∂ and angular part Δ_(S²)/(1−x²), and the drift is r(1−x²)∂. Integration by parts gives symmetry, and degree can increase by at most one. On any initial finite compression let X₀ be multiplication by x compressed to the same degrees and d_h its diagonal. Then

    H = diag(k(k+2)) + r [diag(Σ_{i<h} d_i) + Σ_{ℓ≥1} P_ℓ X₀ P_ℓ],       (GR4)

where P_ℓ selects k≥ℓ. To verify it, the coefficient below leading in the monic polynomial of degree h is a_h=−Σ_{i<h}d_i by the three-term multiplication recurrence. The next-higher entry of H is r k times that of X₀, by leading coefficients. Its diagonal after subtracting k(k+2) is r[(k−1)a_h−k a_{h+1}]=r[−a_h+k d_h]. These are precisely the entries in (GR4), since the sum uses min(k,k') copies of the (k,k') entry of X₀. Both matrices are tridiagonal, including at the last retained degree.

Now −I≤X₀≤I, so Σ P_ℓ X₀ P_ℓ ≤ Σ P_ℓ=diag(k). Also Σ_{i<h}d_i≤h. Thus

    H ≤ diag(k(k+2)+r(k+h)) ≤ diag(w(k)).                         (GR5)

This is a quadratic form comparison even on superpositions of unequal degrees. For one link it gives D_e(f)≤B ‖f‖² whenever its degree is bounded by b, by the triple disintegration. On the selected product law, add (GR5) in the different coordinates. Each conditional product basis coefficient comes from at least one term α with k_e≤b_{α,e} on all selected links. The all-constant component has zero cost. Consequently the conditional gradient sum is at most M/c_n times the conditional variance.

Choose an orientation uniformly and retain its links in S for which the sum of the two transverse coordinates modulo n belongs to a uniformly translated copy of {0,2,…,2 floor(n/2)−2}. No two selected links lie on one face, also for odd n. Each link in S is selected with probability 1/c_n. Average the preceding inequality over this choice and all triples. Each conditional variance averaged over the exterior is at most the mean-square error of predicting f(X) by a(Z)+a(Y), a=R(I+R²)^(-1)f. At spectral value u this error has multiplier 1−2u²/(1+u²), by the one- and two-step correlations. This is [KT28](kinetic28.md) (1) before taking a supremum. R is a positive contraction, and (1+u)/(1+u²)≤γ on [0,1]. This proves (GR1). We also have D_S(f)≤M ‖f‖².

## Proof of GR2

Write Q_e=Π_{e}−I. On restrictions of degree at most b, the round Laplacian Δ_e has eigenvalues −j(j+2), 0≤j≤b. Thus

    Q_e = ∏_{j=1}^b [I+Δ_e/(j(j+2))] − I.

Use three unit left quaternion derivatives on link e, whose squares sum to Δ_e. They preserve the polynomial degree bounds. Summing the squared norms of all ordered derivatives of length m costs at most B^(m−1) D_e(f) by iterating the one-link estimate following (GR5). The j-th power of Δ_e is a sum of 3^j words of length 2j, so

    ‖Δ_e^j f‖ ≤ 3^(j/2) B^(j−1/2) √D_e(f),     ‖Q_e f‖ ≤ C √D_e(f).

No Haar projection was treated as a Wilson contraction. For A⊂S let Q_A be the product over its links. Apply this estimate successively on distinct links, commuting derivatives past other links' Q operators. This bounds ‖Q_A f‖² by C^(2|A|) times the sum of squared norms of derivatives with one frame index at each link in A. Summing over |A|=k gives at most

    C^(2k) M^(k−1) D_S(f)/k!.

Indeed each set gives k! orders with identical derivatives. Dropping the distinctness restriction in the nonnegative ordered sum and iterating D_S(h)≤M ‖h‖² proves the bound. Every derivative still has the original termwise degree ceilings. In Π_S=∏(I+Q_e), products of more than q differences annihilate f termwise. Sum the remaining nonconstant levels by the triangle inequality and apply Cauchy–Schwarz across subsets at each level. This gives (GR2). Distance to constants gives (GR3).

## A restriction on actual slow witnesses

If a centered unit g lies in the band [exp(−aH),1] and ‖f−g‖≤η, then

    dist(g,L²(X_{S^c})) ≤ η + √γ L (√(1−exp(−aH))+η).               (GR6)

This follows by testing with Π_S f and using the contraction (I−R)^(1/2). If Π_S f is constant the left side may be replaced by 1 by measuring distance to constants. At fixed H,b,q and a→0 this excludes such constant-projection approximations whenever s^q(1+β)^(2bq)(a+η²)→0. For example, it permits s and β polynomial in log(1/a) and η a positive power of a. It also applies to fixed-order products of disjoint plaquette traces with a common hitting set of chosen plaquette edges, provided every nonconstant product contains a chosen edge appearing only once. For the full-volume W28.4 packing s may instead be of order a^(-3), where this consequence gives no exclusion. General low states can spread over the box or require high order. The comparison does not resolve those possibilities.

Search and scope. Consulted the target gap part, R27 replay, B24.6 in boundary24.md, KB27 and recovered W28.7, KT28 (1) and KT28D. A local followup search for tridiagonal, hitting set, total Casimir and Haar projection with degree found no matching exterior estimate. An open-PR search on the target repo for “Bernstein” “Wilson” “gradient” returned no hits. A targeted literature search on weighted spherical polynomial Bernstein estimates located George E. Backus, [An L² form of Bernstein's inequality](https://pmc.ncbi.nlm.nih.gov/articles/PMC383762/), a different unweighted problem. No literature estimate or priority assertion is used. [Finite diagnostics](gram29.py) test the matrix via direct gradient quadrature, the product projection under a tilted law, coloring, and the near-vacuum cancellation of KT28D. These are same-family controls.
