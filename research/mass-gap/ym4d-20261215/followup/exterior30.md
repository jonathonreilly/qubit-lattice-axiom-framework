# EX30. Conditioning on a remote raw field and resolving positive energy windows

16 December 2026 UTC. Ordinary isotropic Wilson SU(2). This uses the signed simultaneous [AR30](array30.md) estimates, same lineage, including their earlier Ward and moment inputs. Two consequences are an upper information estimate with the **whole unobserved exterior** and unseeded neutral rank in each fixed positive energy interval in packet units. These statements concern polynomial weak-coupling scales. They do not imply a matched construction or a physical gap.

## 1. An exterior inequality with no volume factor in the error per bit

Use the growing smooth m-cell case of AR30, including its parameters n,λ=√β, ε,η,k,H,r and bit channels. Thus m is dyadic, m→∞ and m≤λ^(1/2−ε). Take arbitrary s such bits X in the allowed geometry. For any integer R with 16m≤R≤r, let O be **all** raw links at sup distance >6R from the union of these cells (use the torus metric and both endpoints). The Q below is the full correlated Gaussian bit reference of AR30. Uniformly in the number and locations of the bits,

    [I(X;O)+D(P_X‖Q)]/s = E D(P_{X|O}‖Q)/s
                          ≤ C (m/R)^(k+2) + o(1).                (EX30.1)

The little-oh is uniform over this range of R as well. In particular the information bound holds at every large fixed multiple R/m with arbitrarily small right side by choosing that multiple large and then going to weak coupling. This is an average over the actual law of O. It is not a bound for every boundary condition.

The proof needs an improvement over absolute summation of the AR30 outer cutoff residual, which would cost m²(m/R)^k. Use a scalar convolution cutoff **before** applying it to the source. Write G for the four-dimensional lattice Green kernel, G_R(x)=χ(x/R)G(x) for a smooth cutoff one through unit radius and zero outside radius two. Put

    a_R=δ₀−ΔG_R,       q_i=a_R*f_i,
    h_i=d*G_R*f_i,     l_i=dG_R*f_i.

Here d and d* act on forms. The exact identities are f_i−dh_i−d*l_i=q_i and dh_i−P f_i=−P q_i by scalar commutation and P=dd*Δ^−1. The Green difference bounds of [W10.5](ward10.md) imply

    ‖a_R‖₁≤C,      ‖q_i‖₂≤C (m/R)^(k+2).

Indeed a_R vanishes off a slightly enlarged annulus. There its j-fold differences cost C_j R^(−4−j) by the product rule. Move k spatial differences from the source to a_R. The undifferentiated source with the prefactor has ℓ¹ norm O(m^(k+2)), and there are O(R⁴) possible output sites. Fixed k is allowed with sufficiently large m. This argument retains high moments that a cutoff of an already convolved potential could lose.

## 2. Estimating the discarded field in its original frame

Let ξ=⟨q_i,F⟩ for one color in the same H-tree frame as the retained row. We claim

    E|ξ| ≤ C (m/R)^(k+2) + o(1).                               (EX30.2)

For every translated test f_{i,z}=f_i(·−z) with z in the support of a_R, run the **outer** AR30 §§2–3 calculation at the original radius r with multiplier ψ(ξ). Use no exterior multiplier in this step. The 12r guard permits these shifts and their supports, the 2r potential cutoff and the m-radius singleton step. A translated test need not define a separate radial probe. Its basepoints may cross dyadic seams. The weights and (AR30.3) are uniform in the center, and the single multiplier derivative uses

    D ξ = Σ_{z'} a_R(z') D ⟨f_{i,z'},F⟩.

For each pair z,z' the drift and derivative entry bounds in AR30 apply before their final support count. In particular the cutoff pairing error is bounded by C(m/r)^(k+2) by the norm of that one test. No Bessel inequality for this overlapping family is used. Multiplying by a_R(z) and summing costs at most ‖a_R‖₁ for drift and ‖a_R‖₁² for derivatives. Thus for error e=o(1) independent of R,

    |E ξψ(ξ) − ⟨q_i,P q_i⟩ E ψ'(ξ)| ≤ e (‖ψ‖∞+‖ψ'‖∞).

Take ψ(x)=x/√(x²+t²). Then |x|≤xψ(x)+t and |ψ'|≤1/t. Use t=‖q_i‖₂+√e (or a positive limiting value) to get (EX30.2). Only its unconditional first moment will be needed.

## 3. Bringing back the exterior

Now use the inner h_i,l_i and the retained row proof of AR30. These potentials obey the same w-bounds since first differences of G_R are bounded by CK. They are supported within 2R+O(1) of the cell. The actual vector fields in both integrations by parts vary no exterior link, including the second singleton step. The initial paths may use exterior links. Their appearance in the frame does not differentiate the exterior multiplier. One may condition on O by holding it fixed in the internal Haar integrals, using the outgoing-link divergence cancellation of W11.2. In particular the derivative part still has identity term ⟨dh_i,f_l⟩, with row ℓ² discrepancy ≤C‖q_i‖₂ by the disjoint support bound. The extra drift has average first norm bounded by (EX30.2). The remaining errors are bounded by (AR30.4) without its original cutoff terms.

Use the uniform inverse covariance bound for smooth profiles in AR30 §4. The conditional ℓ¹ transport cost is bounded by C times the sum of conditional first norms of the drift and of matrix rows. This follows from that velocity proof with σ=0, at each fixed cutoff and almost every exterior. The covariance target is the same for every exterior. Integrating the cost uses just the unconditional bounds above. Private channels give the averaged divergence. For omitted cells use conditional chain rule, paying at most log 4 per bit since every reference conditional probability lies in [1/4,3/4]. The omitted fraction O(r/H) tends to zero. These steps prove (EX30.1) by the divergence chain identity. Finite exterior subsets suffice for cylinder passage, followed by monotone convergence of information via finite-alphabet conditional entropies.

## 4. Conditional variance transmitted to a far slice

For X in the past slab [−m,−1], let C_X and ℛ be the stationary cut map at zero and the normalized transfer of AR30. In any order let p_i=E[X_i|X_{<i}] and w_i=(X_i−p_i)/‖X_i−p_i‖₂. For a future raw slice Y at integer time t≥7R,

    (1/s) Σ_i ‖ℛ^t C_X w_i‖²
         ≤ (8/3s) Σ_i I(X_i;Y|X_{<i})
         ≤ C (m/R)^(k+2)+o(1).                                  (EX30.3)

Indeed the propagated vector is the conditional mean given Y by stationarity, reversibility and the Markov property. Enlarge the conditioning by X_{<i} and apply Bernoulli Pinsker to the conditional change in mean, then divide by the variance ≥3/16. Apply (EX30.1) to the whole string. This controls the average for orthogonalized labels, retaining previous-label conditioning. It cannot be multiplied into uniform contractions over successive time intervals. At t=7R the average squared projection on lattice energies ≤1/t is at most e² times this bound. The probes form only a subspace.

## 5. Volume-order rank in each positive window without a passing hypothesis

In the same regime, for every fixed nonempty open interval I⊂(0,∞), for all sufficiently large m,λ and allowed spatial n,

    rank Π 1_I(−m log ℛ) ≥ c_I (n/m)³.                          (EX30.4)

This strengthens the energy localization of AR30.7. The [E16](exterior16.md) window estimate used passing hypotheses at different scales. Here no passing hypothesis is used. The proof uses asymmetric channels, so reflection of an ordered tree is unnecessary.

Place a left packet in [−m,−1] and the corresponding right packet in [0,m−1] with the same spatial support. Use translated copies of one profile throughout. Write f=C_X(X_i−E X_i) at the left cut, g=C_Y(Y_i−E Y_i) at the right cut (both at zero before translating). For any fixed integer j≥1, ⟨f,ℛ^(jm)g⟩ is the connected bit expectation with the right packet shifted by jm. The cuts use the true stationary law. AR30 for two cells gives its limit. Write φ(t,x)=a(t)b(x), define

    dν(p) = |p₃|^(2k) |b̂(p)|² (p₁²+p₂²)/(2|p|)
            · ∫₀¹∫₀¹ a(u)a(v) exp[−|p|(1+v−u)] du dv · d³p/(2π)³.

Here b̂ is the Euclidean Fourier transform with phase exp(−ip·x). The one-color matched covariance limit is c_j=∫ exp(−j|p|) dν(p). To obtain this, invert the time recurrence as in AR30 §6, rescale spatial momentum by m and use that the time separation is (j+1)m plus the difference of within-cell indices. The spatial transform divided by m converges to (±ip₃)^k b̂(p). Repeated discrete summation by parts gives a uniform bound C_N(1+|p|)^−N after rescaling on the principal frequency cube, for any fixed N, using smooth compact support. The time kernel including its numerator is ≤C|p|/m and the two time sums have bounded normalized masses. This gives dominated convergence. The one-color self variance v also has a finite limit by the same formula with |v'−u| in place of 1+v−u inside the exponential (v' is the second integration variable). The pushforward of ν under |p| has positive mass on every open positive interval, since b̂ is real analytic on real arguments, nonzero near zero and cannot vanish on an open annulus.

The limiting bit covariance is

    L_j = [( (1+2v)²−4c_j² )^(−3/2) − (1+2v)^−3]/4.

Expand in even powers of c_j. All nonconstant coefficients are positive, beginning at order two, and the series converges even at c₀≤v. Therefore L_j is a Laplace moment of a finite positive measure μ on energies, a positive sum of even convolution powers of the radial pushforward of ν. In particular μ charges every open positive interval. Near zero the one-color radial density is asymptotic to a positive constant times E^(2k+3), by angular integration. The two-fold convolution alone supplies a positive density of order E^(4k+7) there. This is a massless control at packet scaling.

To make a common positive window test, choose a continuous tent 0≤χ≤1 supported strictly in exp(−I), positive on a smaller interval, and use

    h(x)=χ(x)[Φ(1−x)−Φ(2(1−x))],
    Φ(y)=∫₀¹∫₀¹ (1−yuv)_+³ du dv.

The profile reuses [the separate December reading](reading-alpoge.md). I reopened the [unofficial mirror M40988 lines 12–27](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L12-L27) definitions of the integrand and H and the weighted difference propositions. Integrate in u to see Φ=H(y)/(4y) for y>0. The integral proves strict decrease for finite y≥0. No mirror equivalence or number-theoretic inequality is assumed. This uses a single window and actual transfer across all labels as in [M16](multiplicity16.md). Without the tent, positive response need not come from the requested interval.

Approximate h uniformly by polynomials with zero constant term, since h(0)=0. The bounded cut-vector norms and the moment limits give

    ⟨f,h(ℛ^m)g⟩ → ∫ h(exp(−E)) dμ(E) = d_I > 0.

No positivity of the finite-cutoff cross spectral measure is required. Now pack the left and right cells with spacing Dm as in AR30 §6. Choose D fixed sufficiently large for the single-side KL loss per label to be small compared with d_I². The chain rule gives Σ E|p_i−E X_i|²≤δs/2 by decomposition against the product reference and Pinsker. Thus for at least half the labels ‖p_i−E X_i‖₂≤d_I/4, at eventual cutoffs. Replacing the centered left bit by X_i−p_i costs at most this in the window pairing. Normalizing to w_i can only increase a positive pairing. Every such C_X w_i has projected norm ≥d_I/4 in the indicated window since ‖g_i‖≤1. Summing by the Bessel contraction proves (EX30.4).

## Limits

These are single-law conclusions. Independent replications multiply the information budget and independent samples across the time cut destroy the signal. The finite window argument takes fixed moments before polynomial approximation and only then changes the spatial spacing constant, which may depend strongly on I. It yields no uniform bound as the window shrinks. Both the upper leakage and positive interval count are compatible with the massless control. At putative matching lengths exponentially larger than m, these intervals say nothing about fixed physical energies. The next obstacle is to transfer the conditional upper estimate from these noisy subspaces to the entire relevant low-energy image at larger scales, with quantitative comparison losses and a mechanism absent from the free control.

## 6. Arbitrary fixed powers in the same energy window

The conditional normalization from [IP21](ward21-products.md) gives a stronger result than (EX30.4). For every fixed positive integer h and fixed open positive interval I as above, there is a constant c_{I,h}>0 such that eventually

    rank Π 1_I(−m log ℛ) ≥ c_{I,h} (n/m)^(3h).                  (EX30.5)

Both endpoints of a smaller closed window may be fixed independently of h. The constant and onset are not uniform in h. Here h denotes the degree, and write b_I for the continuous tent times the profile previously denoted h(x).

Use the same past and future geometry. Put p₀ equal to the one-bit Gaussian-reference mean at that m, d₀=√(p₀(1−p₀)), and for an h-subset A of the s packet labels define

    u_A = ∏_{i∈A} (X_i−p_i)/√(p_i(1−p_i)),
    v_A = ∏_{i∈A} (Y_i−p₀).

The denominator in each past factor is **conditional**, different from §4. It lies in [√3/4,1/2]. The u_A are orthonormal. Strip the largest index in the union of two subsets, using conditional second moment one if present in both, and conditional mean zero otherwise. Also ‖v_A‖₂≤1. Write F_A=C_X u_A and G_A=C_Y v_A using the fixed array channels at the two cuts, independent of the chosen lag.

Let d_* be the limit of d₀, which exists by the variance limit and is positive. For every finite list of integer j≥1 and any tolerance τ>0, choosing D sufficiently large and then m,λ sufficiently large gives, for each j in the list,

    | average_A ⟨F_A,ℛ^(jm)G_A⟩ − (L_j/d_*)^h | ≤ τ.            (EX30.6)

Indeed on [1/4,3/4] the standardized Bernoulli function is uniformly Lipschitz in its probability parameter and bounded by √3. Replacing all p_i by p₀ in the products costs on average at most C_h (h/s) Σ E|p_i−p₀| by telescoping, since each index occurs in fraction h/s of the subsets. This is O_h(√δ) by the marginal KL chain. Next use AR30's coupling of the entire paired bit array at lag jm to independent Gaussian-based pairs. The same count and boundedness cost O_h(θ) in the average if the expected error fraction is θ. This comparison is done only after replacing the history-dependent denominators. The paired reference expectation factors exactly, giving the h-th power of the single covariance divided by d₀ to the h-th power. Its limit is the right target. All finite lags can use the same D. Separate couplings merely bound the moments of the same cut operator. No joint coupling in j or independence between subsets is assumed.

The limiting moments belong to the positive measure d_*^(−h) μ^{*h} in energy coordinates, using convolution under addition. It charges I since μ charges every positive interval, in particular a small interval around any interior energy divided by h. Write d_{I,h}>0 for its integral against b_I(exp(−E)). Approximate b_I by one polynomial vanishing at zero to error less than d_{I,h}/[8(1+d_*^(−h) μ([0,∞))^h)]. Use (EX30.6) with tolerance small compared with d_{I,h} divided by one plus the absolute sum of coefficients. The average window pairing is then ≥d_{I,h}/2. Cauchy on the average gives

    Σ_A ‖1_I(−m log ℛ) F_A‖² ≥ binom(s,h) d_{I,h}²/4.

The left side is bounded by neutral rank by Bessel. Since s≥c_D(n/m)³ and n/m→∞ this proves (EX30.5). For fixed h the exponential factors implicit in C_h and potentially tiny window mass are harmless for existence. Sending h to infinity at fixed cutoff, or extracting a physical edge or a uniform extensive heat rate from this alone, would be unjustified. A massless multiparticle spectrum passes the very same test.

## 7. Growing powers and a polynomial that suppresses leakage

The fixed-degree proof gives no automatic rate. We can get one without any rate in passage to the continuum by working entirely with **finite m** Gaussian moments. In the same regime and every fixed open positive I,

    log rank Π 1_I(−m log ℛ) ≥ c_I log λ · log(n/m) / log log λ    (EX30.7)

eventually. The following choices depend on the interval and fixed packet parameters.

Use integer spacing D=ceil(λ^d) with 0<d<ε/4, so s≥c(n/m)³ λ^(−3d) and log s≥2 log(n/m) eventually. Indeed n/m≥λ^ε up to the fixed margin. All error terms in (AR30.4), including the guard fraction and the off-pair row bound, decay at a power of λ. For any integer j≥1, the time separation can be arbitrary on the Perron cylinder, and the off-pair bounds hold from spatial separation alone. Thus (EX30.6) before replacing finite reference quantities by their limits has absolute error

    h C₀^h λ^(−b)                                                (EX30.8)

for fixed C₀,b>0 independent of j,h, using the explicit telescoping costs and absorbing the Pinsker square root in b. The reference is (L_{j,m}/d₀)^h with the exact finite Gaussian variance v_m and lag covariance c_{j,m}. The one-label p₀ and past array remain identical across all these lags.

The inverse time recurrence used in §5 gives a finite positive measure ν_m on E=mω with

    c_{j,m} = ∫ exp(−jE) dν_m(E).

Its weight is the spatial transform squared from AR30 §6, times (h₁+h₂)/√(t_s(t_s+4)) and the sum of all nonnegative within-cell time weight products times exp(−(m+v−u)ω) for indices u,v in [0,m−1], integrated in lattice spatial momentum. In particular ν_m has mass c_{0,m}≤v_m. As above the bit covariance divided by d₀ is the Laplace moment of a positive measure κ_m, with κ_m≥c ν_m*ν_m by the first expansion coefficient, uniformly in m. Its total mass is bounded by one by Cauchy on the actual paired reference bits at lag zero.

Choose 0<A<B with [A,B] strictly inside I. For all sufficiently large h,m,

    ν_m([A/(2h),B/(2h)]) ≥ c h^(−2k−4).

Indeed choose a fixed open region of scaled momenta hm p with norm strictly inside (A/2,B/2) away from its endpoints and both the axis 3 and the plane orthogonal to axis 3. There hmω approaches that norm uniformly. The spatial transform has modulus ≥c m h^−k by the exact finite-difference multiplier and the positive mass of the undifferenced spatial bump near zero frequency. The kernel including the numerator is ≥c/(hm), the weighted time sum ≥c m², and the volume ≥c/(hm)³. Therefore

    κ_m^{*h}([A,B]) ≥ [c h^(−4k−8)]^h.                         (EX30.9)

This uses a different low-energy portion of the Gaussian reference for each h. It does not require a uniform Wilson band limit on shrinking intervals.

Choose positive integers p,q with x₀=p/(p+q) in exp(−I). Set

    W(x)=x^p(1−x)^q/[x₀^p(1−x₀)^q].

On [0,1] its maximum is one, attained only at x₀. Outside exp(−I) it is ≤exp(−c₂) for some c₂>0. Choose [A,B] above sufficiently close to −log x₀ that W≥exp(−c₁) on exp(−[A,B]) for 0<c₁<c₂. Use W^N with N=ceil(K h log h). The sum of absolute coefficients is ≤exp(C₁N) by binomial expansion. The reference pairing is at least

    L = exp(−c₁N)[c h^(−4k−8)]^h.

Take K sufficiently large that exp(−c₂N)≤L/4 eventually. Then take h=floor(ζ log λ/log log λ) with ζ>0 sufficiently small that exp(C₁N)h C₀^h λ^−b ≤ L/4 eventually. Such ζ exists since h log h ∼ ζ log λ and the other constants are already fixed. The polynomial has no constant term. Applying (EX30.8) to its finitely many lags gives averaged true pairing ≥3L/4. Even with signed cross measures the outside contribution has modulus ≤exp(−c₂N), since both cut vectors have norm at most one. Thus the window captures average pairing ≥L/2. One-sided Bessel as in §6 yields rank ≥binom(s,h)L²/4. The logarithm is at least h log(s/h)−O(h log h), proving (EX30.7).

The two losses, tiny reference mass and coefficient growth, preclude sending h to the full volume by this proof. The energy here is of order 1/m in lattice units. A growing number of states at that energy is not evidence against a gap in units set by a much larger physical matching length.
