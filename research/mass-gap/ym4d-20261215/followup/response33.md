# A finite-difference audit of PW32 and J31

16 December 2026 UTC. Working calculation from handoff 1f7f2e7ae5d62947e96e51227c707ce234bc7c24. OpenAI GPT-6.3 Astra at max for the adversarial reader and research lead, same family in separate contexts. The lead reviewed the derivation and reran the finite diagnostic. No independent or formal status. None of the implications here prove vacuum uniqueness, a matched construction or a physical gap.

## Input audit

I used PW32 §§1–3, J31 §§2–4, AR30 §§1–4 and 6, EX30 §§1–5, W11.2–4 and W10.5–7. The needed extension of the elementary moments to the indicated rectangular cylinder and the earlier Ward inputs remain premises. I found no failure in the steps of PW32 consuming these premises. The following details matter.

* For J=log(2λ), Hölder with exponents 2J/(J−1),2J gives an L² product. The first interpolated norm costs (s/λ)^(1−1/J), and the extra factor (λ/s)^(1/J) is ≤e since s≥1. This calculation works for **one** transport factor with an elementary face. It gives no analogous L² size for a product of two growing transport defects.
* A packet in an m-subcell may be read in a larger tree because the initial path conjugates all its faces together. Use this larger-frame Z for the colored Stein identity. Tests B on the future slice may first be smooth, with extension by L² continuity. Only the varied edges need avoid that slice. The cutoff supported out to 2R has unchanged scalar derivative pairing because it is constant near the source. The frame term in the derivative uses λ⁻¹ times the path sum and an elementary face deviation in scaled units. The scalar identity suffices for the three-color Ornstein–Uhlenbeck representation, whose derivatives of orders one and two cost integrals of exp(−s) and exp(−2s) times the corresponding bounded derivatives of p. A constant component drops against centered B.
* In J31.2, scalar bit correlations at distinct cells survive integration of the private channels. The positive mixed diagonal uses the Gaussian convolution measure and the multiplier ∏ sin⁴(pᵢ/2), positive on an open set. No identification of opposite trees by reflection is required. The spatial holomorphic bound applies to raw bounded cylinders before taking the Perron limit. The fourth spatial difference supplies a summable d⁻⁴ in three dimensions. The mixed inverse and dual synthesis estimates give the floor without randomizing the cut.
* Work at integer t for the Markov argument. The explicit PW32 power for the second term is 3/10+51/32+2/64−2=−3/40, while the first squared term is ≤C λ^(1/10+51/32−2k/64). The projection uses the square of the transfer and therefore costs exp(2).

A possible one-packet improvement is to replace the m²R/λ term by m³/λ up to logs. Keep PW32's cutoff **after** convolution. W10.5 gives a potential majorant W≤C/m in a fixed multiple of the m-ball and W≤C m^(k+2)|x|^(−3−k) outside. Choose outer dyadic H comparable with R, sufficiently large for the guard, and average lower corners over a central interval of ≍H/m consecutive m-grid shifts in every axis. For radii u≥m the number of candidates at seam spacing s≤m is O(u⁴/s), also allowing fixed enlargements. At larger dyadic s, only O(u⁴/m) points near m-seams can contribute, each with probability O(m/s) by uniform shifts. Hence the expected sum of s_x on this ball is O(u⁴ log H), including the bounded enlargement in s_x. Dyadic shells give E_shift Σ W s_x ≤C m³ log H since k>1. Choose a favorable shift. For the derivative of the multiplier, the packet support has s_x≤Cm and a monotone path meets each u-ball in O(u) steps, so Σ_path W≤C. Both local and frame errors cost O(m²/λ). The varied edges stay inside 2R plus fixed padding. The same radial mark and v_m work for the chosen frame, giving the claimed improved one-Ward budget under PW32's premises.

## Temporal filtering and a positive spatial alternative

Write T for the stationary PSD transfer, U_i for one-link translations, f,g for the J31 cut vectors and b=Dm, n=bN. Define

    S = ∏ᵢ (I−U_i^m)/2,    W=S* S,    V=W²,    z=T^m Vg.

All products over spatial axes place the denominator in each factor. Denote by M the matrix ⟨f_x,z_y⟩. The J31 argument gives σ_min(M)≥c and bounded synthesis of z for the fixed D there.

Let A be one of I,S,W. Use dual vectors z_A equal respectively to z,T^m S Wg,T^m Wg. Their mixed matrix against Af is exactly M. Each dual has bounded synthesis by the J31.2 spatial estimate, since its Gram has at least four differences per axis. For any fixed integer p≥0 let D_p=(I−T^m)^p. Then at the same D, uniformly for all coefficients and all allowed volumes,

    ‖Σ a_x D_p A f_x‖² ≥ c_p Σ |a_x|².                         (1)

Indeed for a large fixed integer L take the dual family (Σ_{k=0}^{L−1}T^{km})^p z_A, of synthesis norm ≤C L^p. The mixed matrix is M plus Σ_{j=1}^p (−1)^j binom(p,j) [⟨f_x,T^{jLm}z_y⟩]. Each last matrix has uniformly summable bounds C(Dd)^−4 at nonzero cyclic maximum distance d. On any fixed set of displacements the entries become uniformly small by the single-site EX30 estimate with R≈Lm/16, choosing L large and then the cutoff so R≤r. The tail is summable before those choices. Schur's estimate keeps the inverse bounded. Duality proves (1).

For v=Σa_x f_x, the spectral theorem gives

    ‖T^t D_p v‖² ≤ [(t/(t+pm))^(t/m) (pm/(t+pm))^p]² ‖v‖².   (2)

Use the natural p=0 convention. This is relative to the original norm. Relative to the filtered norm one obtains ≤C_p N³(pm/t)^(2p) by (1) and ‖f_x‖≤1. Taking p sufficiently large for a prescribed polynomial N-window gives contraction there for t/m growing at a fixed positive power. This step cannot control the original low-energy weight because the filter vanishes at T=1.

In contrast, let A=S or W. If ‖T^t f‖²≤δ≤1, δ>0, then for **all** coarse combinations u=Σa_x D_p A f_x,

    ‖T^t u‖² ≤ C_p δ log³(2/δ) ‖u‖²,                           (3)

uniformly in N. It suffices to prove the synthesis upper bound for p=0, by commutation and ‖D_p‖≤1, then use (1). Applying this instead at t₀<t and (2) to the remainder also gives the extra multiplier (pm/(t−t₀))^(2p) with the δ at t₀. The same estimates times exp(2) apply to the relative weight at lattice energies ≤1/t. The fine shifts change the observable. Coarse zero momentum includes aliases even though the true zero-momentum component vanishes.

### A sampling estimate

Suppose a kernel obeys J31's axis disk bound 1, and has absolute value ≤a≤1 on all integer displacements in that axis. At grid distance d and separation bd, the 2q-th centered difference of step m divided by 4^q, for q=1,2, is bounded by

    a' = min(a, C_q a [log(2/a)/(1+d)]^(2q)).                 (4)

Only fixed q is needed. Use a single disk interpolant covering the whole real difference interval, recentered inside it for derivative estimates. For small d≤C_q log(2/a) use total variation one. Otherwise take any real center within qm of the separation, rescale by R=bd/32, and use the original axis disk. In the new coordinate the kernel K is holomorphic and bounded by one through |z|≤2. On the rescaled grid of mesh 1/R in [−1,1] its values are bounded by a. Take Taylor polynomial P at zero of degree L≥4, L≍log(2/a) sufficiently large. Then |P|≤2 on the unit disk, the tail there is ≤2^(−L), and H=(1−z²)^L P has real sample values bounded by 2a. On the real interval with 1/2≤|x|≤1, |H|≤2(3/4)^L≤a.

Write M_* for the sup of |H| on [−1,1]. The maximum principle on |w|≥1 applied to w^(−3L) H((w+w^−1)/2) gives |H(z)|≤M_* |w|^(3L) for the root with |w|≥1. If |Re z|≤7/8, writing w=ρ exp(iθ) gives |cos θ|≤7/8 and ρ−ρ^−1≤C|Im z|. Thus on disks of radius 1/(8L) centered in [−3/4,3/4], |H|≤CM_* and Cauchy gives |H'|≤CLM_* on that real interval. At any interior maximizer with |x|≤1/2 use a nearest sample, obtaining M_*≤2a+CLM_*/R. Choose the large-distance threshold so R≥2CL. Undo the weight on |z|≤1/(8L), where its inverse is bounded. Cauchy now gives |K^(2q)(0)|=|P^(2q)(0)|≤C_q a L^(2q). Restore the original coordinate and integrate over the 2q difference steps to obtain (4).

For W use q=2 in a maximizing axis and pay total variation one in the others. Summation of min(δ,Cδ log⁴(2/δ)/(1+d)^4) costs Cδ log³(2/δ). For S apply q=1 in each axis successively. The other-axis filters preserve the disk bound by total variation, and (4) applies at each stage with the preceding integer bound. For r=0,1,2,

    Σ_{d≥0} a' log^r(2/a') ≤ C_r a log^(r+1)(2/a).

Indeed the first O(log(2/a)) terms are bounded directly and each successive dyadic shell indexed j contributes at most C_r a log(2/a) 2^(−j) [log(2/a)+j]^r. The two signs per distance only change constants. Summing in reverse axis order gives Cδ log³(2/δ). Schur and (1) prove (3) without joint analyticity. A weaker Cδ^(1/4) for W follows directly from the fourth difference and unit disk bound, without the sampling argument.

## A counterexample to the temporal-filter inference

The following changes the dynamics. Here AR30.1 and EX30.1 refer throughout to the growing smooth packets on the stationary cylinder. It refutes a deduction from the *estimates* AR30.1, EX30.1, PW32.2, the cut floor and all-axis spatial reflection bounds, including with the same three-color radial channel and the same Gaussian reference. It does not satisfy the SU(2) field equations and gives no counterexample to pure Wilson dynamics.

Use the AR30 smooth regime on a spatial n³ torus times infinite integer time. Let A be three independent colors of a two-component centered massive scalar Gaussian field of precision L=Δ+μ² in each component, μ=n⁻². For each past cell use the AR30 scalar 12-test φ_m, s=d*φ_m, and take

    Z=⟨s,A⟩+aY,    a=λ⁻².

Here Y means the three-color independent auxiliary field at the spatial base and last temporal site of the cell, independent of A. Each color has unit variance, time factor exp(−|t|/T₀) and spatial factor C(l)=∏ᵢ c(l_i), with c(d)=[exp(−d/n²)+exp(−(n−d)/n²)]/(1+exp(−1/n)) on a period as in CP31. In particular C=1+o(1) uniformly. Use the exact radial p of AR30 and independent private uniforms. The auxiliary precision is proportional to the product over the four axes of 2 cosh(γ_i)−U_i−U_i^−1 with rates 1/T₀,n⁻²,n⁻²,n⁻². This follows by inverting the exponential recurrence on each factor. Each axis transfer couples adjacent slices by exp(⟨X,MY⟩) with M positive definite, using the transverse precision for this product model and the identity for A. The positive expansion of this exponential and the Gaussian single-slice half-weights give PSD transfer on each axis. One may periodize time first and take its length to infinity. Each finite system has strictly positive Gaussian kernel. The rates are anisotropic and chosen along the cutoff sequence. Including independent copies with permuted axes restores permutation symmetry of the local action with the mark selecting one copy.

### Why the local estimates hold

For a single color define h₀=Δ_∞⁻¹s on the cover and h=χ_R h₀, where χ_R cuts off between R and 2R centered on the cell. Put W₀=⟨Lh,A⟩. This variable is independent of the entire raw exterior at EX30 distance and of all of Y by joint normality, since Cov(W₀,A)=h. Moreover

    Cov(W₀,Z)=⟨h,s⟩=v_m=⟨φ_m,Pφ_m⟩,
    E|Z−W₀|² ≤ C[(m/R)^(2k+4)+μ²m²+a²].                       (5)

To see the second inequality, expand its left side as ⟨s,L⁻¹s⟩−2v_m+⟨h,Lh⟩+a². Dropping the mass gives an upper bound for the first term. The massless spatial zero mode vanishes in s. The massless torus value differs from v_m by O((m/n)^(2k+4)) since every nonzero spatial image at nℓ contributes O(m^(2k+4)|nℓ|^(−2k−4)) by the W10 Green estimate with 2k+2 differences. The periodization identity follows by Fourier sampling of the continuous multiplier |ŝ|²/ω, with value zero at the origin, after time integration. Its spatial Fourier coefficients are absolutely summable by the same image bound. Also ⟨h,Lh⟩=v_m+‖∇(h−h₀)‖²+μ²‖h‖² by ⟨h−h₀,s⟩=0. W10's potential decay and its one further difference give ‖h‖²≤Cm² and ‖∇(h−h₀)‖²≤C(m/R)^(2k+4). This proves (5).

For a bounded smooth multiplier ψ and any square-integrable exterior B, Gaussian integration by parts yields E[B W₀ ψ(Z)]=v_m E[B ∂_i ψ(Z)] with W₀ in color i. Approximate B by smooth finite cylinders, where its differentiated term vanishes by zero covariance. The remaining error is ≤‖B‖₂‖ψ‖∞ times the square root of (5), within PW32.2 since μm=m/n² and n≥1024√λ.

For an array, the vector of W₀'s is jointly independent of the exterior. Its law can be realized with pairings of ∇h against one white noise plus μh against an independent white noise. All supports lift simultaneously because of the AR30 margin and r=o(n). Pair ∇h₀ against the same first white noise extended to the full cover to realize the reference vector of law Σ. This coupling has mean squared error per color ≤C[(m/R)^(2k+4)+μ²m²] by the preceding calculation. Glue the coupling through the W₀ vector conditionally on the exterior. This keeps the reference conditional law fixed, while (5) controls the averaged error between the actual readings and W₀. Lipschitz continuity of p and the quadratic Bernoulli divergence bound on [1/4,3/4], followed by convexity, give conditional divergence per bit at most C[(m/R)^(2k+4)+μ²m²+a²] in expectation. This implies the stated AR30 and EX30 comparisons on this cylinder. In particular J31.2 and (1) apply by the same mixed-diagonal argument.

### Why the coherent direction survives

Write G_x=⟨s_x,A⟩ and v_n=Var(G_x^i)≤C. Decompose the centered uniform N^(−3/2) sum of p(G_x+aY_x) into its projection onto Y and the residual. The residual has raw variance ≤C independently of N. Indeed, given Y, the G covariance operator is bounded by C because dL⁻¹d*≤I and the tests φ_{m,x} have disjoint supports and bounded ℓ² norms. The normalized sum has bounded squared gradient by the bounded derivative of p. Gaussian Poincaré now gives the claim. For completeness this inequality follows by differentiating E[F(X)F(rX+√(1−r²)X')] for independent standard normals X,X' using integration by parts. The derivative is the expectation of the dot product of the two gradients, bounded by their common second moment. Integrate from zero to one and apply the covariance square root. Residual and projection remain orthogonal under cut, propagation and temporal filtering by tensor-product independence.

The projection per site is the centered version of B exp(−α|Y|²), with B=(1+2v_n)^(−3/2)/2, α=a²/(1+2v_n). At a scalar correlation c, its covariance is

    B² [((1+2α)²−4α²c²)^(−3/2)−(1+2α)^(−3)]
       = Σ_{j≥1} b_j c^(2j),

where b₁≍a⁴ and 0≤b_j≤C(j+1)(C a⁴)^j. Consequently the squared norm of the Y projection after cutting at zero, filtering by D_p and propagating t is exactly

    Σ_{j≥1} b_j exp(−4j(t+1)/T₀) (1−exp(−2jm/T₀))^(2p)
                · Σ_{x∈(ℤ/N)³} C(bx)^(2j).                       (6)

The +1 is the final site of the past cell, and N^(−3) cancels one of the two spatial sums. This follows by expanding both endpoint differences against the time-reflected covariance. For m/T₀→0 the j=1 term at t=0 is comparable with N³a⁴(m/T₀)^(2p). Higher terms are a relative O_p(a⁴) by 1−u^j≤j(1−u), 0≤u≤1, and the uniform lower bound on C.

Choose t=7r, T₀=λ, and even N growing faster than every fixed power of λ. Then t/T₀→0, and (6) diverges for each fixed p at t=0 with ratio tending to one at t=7r. The residual is bounded independently of N, so the full ratio tends to one. This defeats **every fixed temporal order**, including zero, along the same sequence. The relative squared spectral weight at energies above 1/t vanishes by comparison with 1−exp(−2) in the norm loss. For a given p one can also choose a sufficiently large polynomial N.

A separating control uses T₀=n² as in CP31. The unfiltered projection still dominates for superpolynomial N, but (6) is now O_p(N³a⁴(m/n²)^(2p))=o(1) for p≥1 even at t=0. The residual after propagation and filtering costs O_p((m/t)^(2p)) by (2). The full filtered denominator has the lower bound (1). Thus the filtered ratio tends to zero while the original ratio tends to one. A successful leakage estimate on filtered vectors alone cannot decide original leakage.

### Search and scope

Search of the handoff located CP31 for the product control, J31 and TD30 for the spatial difference mechanism, and W10/W11 for the local kernel estimates. A default-branch code query for temporal differences Wilson packet gave no results. The open-PR query for Wilson packet returned #10114 and unrelated consolidations. Literature search included Coppersmith and Rivlin, The Growth of Polynomials Bounded at Equally Spaced Points (doi:10.1137/0523054), and E. Rakhmanov, Bounds for polynomials with a unit discrete norm (Annals 165, 2007, 55–88). The sampling lemma above uses the additional uniform holomorphic bound and is derived directly. No theorem from these papers or independence claim is used.

[Finite diagnostic](response33.py) compares the two-endpoint expansion with the radial series, deliberately drops the cut offset and an endpoint power, and checks the filter and alias identities. Run `python3 -E response33.py` here. It uses mpmath supplied with the SymPy dependency. No analytic Wilson estimate is certified.

## Why a diagonal reflection does not supply the missing time estimate

An additional test suggested by [H16](physical16.md) and [D17](scalar17.md). On the ordinary even equal-sided n-torus, reflect by θ(x₃,t)=(−t,−x₃), leaving coordinates 1 and 2 unchanged. At the opposite boundary x₃+t=n/2 mod n the reflection translates both coordinates by n/2. For a real 12-plaquette trace G on that boundary, F=G−θG has E[(θF)F]=−E F²<0 for n≥4 by the strictly positive Wilson density. These are boundary links.

There is also a strict-interior example under AR30's elementary comparison. Take G_a,G_b to be the radial elementary 12 marks at a=(n/2−1,0), b=a+(n/2,n/2) in the two displayed coordinates, with all other base coordinates equal. Both lie strictly in 0<x₃+t<n/2 mod n. Then θa=b+(1,1), θb=a+(1,1). For F=G_a−G_b the reflected form is 2(C_far−C_near). Along the AR30 even cubes at weak coupling, each far displacement has both cyclic distances n/2−1, and AR30 gives C_far→0 by the second Green difference bound. The limiting near covariance is positive. Indeed with h(p)=2−2 cos p and normalized torus integrals, the one-color covariance at (1,1) is

    ∫₀^∞ [∫ (h₁+h₂)e^(−s(h₁+h₂)) dp₁dp₂] [∫ cos(p)e^(−s h(p)) dp]² ds > 0.

Use Laplace inversion for the multiplier (h₁+h₂)/Σh_j. The absolute integral before cancellation is finite since the multiplier is bounded, and the second inner integral is positive at small positive s by differentiation at zero. The radial covariance is then positive by AR30.5. AR30 applies to each two-cell placement separately in a shortest lift. Hence even excluding the boundary does not repair this ordinary-torus form in that regime. This argument leaves intact the **different** skew gluing and conditional transfer of local laws in H16. No statement about a diagonal reflection of the infinite-time cylinder follows.
