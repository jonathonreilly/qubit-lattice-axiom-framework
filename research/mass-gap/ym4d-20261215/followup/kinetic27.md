# Kinetic Wilson bridge: a common smoothed full-band spatial gradient budget (KB27)

R27, 16 December 2026 UTC, lead OpenAI GPT-6.2, same-lineage research argument. Supplied isotropic Wilson SU(2), no new axiom. This removes B24.6's bounded interaction-order/degree hypothesis for a common **auxiliary smoothed slice**, not for gradients on the original slice. It uses exact Euclidean Brownian bridges to factor almost all of the actual temporal crossing into a deterministic short spherical diffusion and an actual positive residual. It is not a continuous-time replacement for the isotropic transfer, nor a heat/gap estimate.

## KB27.1 Exact Brownian clock and uniformly negligible cutoff of short clocks

Identify SU(2) with the unit round S³. Write P_t=exp(t Δ/2) on probability Haar, Δ the nonpositive round Laplacian; p_t(x,y) its normalized kernel. Fix β>0, b=1/β. For 4-dimensional standard Euclidean Brownian motion starting at unit x, condition its endpoint at time b to have radius 1 (regular conditional via radial density). The angular endpoint density is exactly k_β(x,y)=exp(β x·y)/∫ exp(β x·z) dz from the Euclidean Gaussian density in polar coordinates. The spherical clock is A=∫_0^b |B_s|^(-2) ds. The skew product can be proved using the generator in polar coordinates:
    
    (1/2) Δ_R4 = (1/2)(∂_r²+3/r ∂_r) + (1/(2r²)) Δ_S3 .

Take a 4D Bessel radius independent of a spherical Brownian motion, start from (1,x), time-change its sphere part by A. Itô's formula gives this generator and hence the same Euclidean Brownian law (no hit at zero in dimension 4). Conditioning on the radial endpoint leaves the independent sphere process with this random clock. The radial bridge exists between positive endpoints by ordinary positive radial transition density; equivalently disintegrate Euclidean bridges over the endpoint y on S³ with density k_β. Thus for a common probability clock law η_β,
    
    k_β(x,y) = ∫ p_A(x,y) η_β(dA).

This is the same Hartman–Watson type mixture (see Alili–Matsumoto–Shiraishi, Section 2 (2.1), https://warwick.ac.uk/fac/sci/statistics/staff/academic-research/alili/publications/alili-matsumoto-shiraishi.pdf#page=3 for the I_ν/I_0 transform; here the mixture is proved directly by the radial bridge, rather than assuming infinite divisibility or identifying a time generator). No deterministic strictly positive heat factor is asserted for the entire kernel.

Fix L>1, d=1/(β L²), δ=8 exp[-β(L−1)²/2]. For a Euclidean bridge with unit endpoints x,y, its mean is the straight line (norm≤1) and each of the four centered coordinate bridges has one-dimensional Brownian bridge law of duration b. The probability that a centered coordinate exceeds a threshold h in modulus is at most 2 exp(-2 h²/b) by reflection of the Brownian bridge (upper excursion exactly exp(-2h²/b), obtained as ratio of reflected endpoint Gaussian densities). If A<d then sup radius>L, so one centered coordinate has absolute supremum >(L−1)/2. Union bounds give for all x,y
   
    Pr(A<d | x,y) ≤ δ.                                     (KB27.1)

In disintegration of η_β against p_A, this proves the pointwise relative kernel estimate (a.e. sufficient; the same continuous bridge version gives it for all x,y)
   
    (1−δ) k_β ≤ k_β^g := ∫_(A≥d) p_A η_β(dA) ≤ k_β.

Both the good and omitted kernels are PSD; the former is a subprobability, not a renormalized crossing. The product over k=3 n³ spatial links has K^g= P_d S =P_{d/2} S P_{d/2}, where P_t now means product sphere diffusion over all links and S is the product of residual mixtures of P_(A−d), A≥d. S is a positive symmetric Markov subkernel, possibly with a diagonal part, commuting with the product diffusion and the gauge and flat symmetries. By independent clock integration conditional on the actual pair of full endpoints, the good product kernel satisfies
   
    0 ≤ K−K^g ≤ ε K  pointwise, ε=min(1,k δ).             (KB27.2)

The bound is relative to the whole actual kinetic kernel, not an assumption of independent Wilson pairs. Given n≤exp(Cβ) and desired error exp(−Dβ), choose L fixed large enough that (L−1)²/2>3C+D+1. Then for large β ε≤exp(−Dβ). Arbitrarily fast cutoffs at other rates require the explicit L and cost, not a uniform exponential claim for superexponential n.

## KB27.2 Common auxiliary interpolation of every actual slow vector

Use TE26 temporal-gauge finite transfer T=M K M on product Haar, with M the exact positive spatial half-action, and normalize the kinetic kernel by its scalar integral (the actual Perron-normalized transfer is unchanged by this common scalar). Let r=||T||, ψ positive unit Perron, π=ψ² dx, v=Mψ. Work on the gauge-invariant, optionally flat-neutral subspace: unprojected temporal-gauge T acts there as the gauge-projected one, with the same simple top. The construction uses ordinary positive raw slices; all the smoothed functions are invariant under the same symmetries. Let g∈L²(π) (complex allowed), h=vg, E_g=<g,(I−R)g>_π, R=ψ^(-1) T ψ/r. Set τ=d/2. Define for 0≤t≤τ
   
    u_t=P_t v,   h_t=P_t h,  F_t=h_t/u_t,
    w_t=P_(d−t) S v,   ν_t(dz)=u_t(z)w_t(z) dz/r.

ν_t is a **common subprobability** independent of g, each of mass <v,K^g v>/r∈[1−ε,1]. At 0, ν_0 lies pointwise between (1−ε)π and π because K v gives exact ψ via eigenfunction. At positive t u_t,w_t are smooth strictly positive (at fixed finite cutoff). All integrals and Hermitian forms are finite. Write J(t)=∫ |F_t|² dν_t. The heat equations ∂_t u_t=Δ u_t/2, ∂_t h_t=Δ h_t/2, ∂_t w_t=−Δ w_t/2, plus the identity
   
    ∂_t (|h_t|²/u_t) = (1/2) Δ(|h_t|²/u_t)−u_t Σ_e |∇_e F_t|²

give, by integration by parts on the compact Haar manifold,

    −J'(t)=∫ Σ_e |∇_e F_t|² dν_t.                        (KB27.3)

No commutation of spatial potential with kinetic generator was used. For general L² g, pass from positive t to zero by strong L² continuity and the positive finite-cutoff lower and upper bounds for v and u_t,w_t (ψ and M are strictly positive continuous). This also justifies the integrated gradient for arbitrary g, no polynomial support or smoothness assumption.

At τ the symmetric latent pair (Z,W) has subprobability density u_τ(z) S(z,dw) u_τ(w) dz/r. Both marginals equal ν_τ. Conditional endpoints independently attach with exact normalized P_τ(z,dx)v(x)/u_τ(z) and P_τ(w,dy)v(y)/u_τ(w). Their original joint law is v(x)K^g(x,y)v(y) dx dy/r. Thus by Cauchy–Schwarz,
   
    J(τ) ≥ Re E[F_τ(Z)* F_τ(W)]
         = <g,R^g g>_π ≥ ||g||²_π−E_g−ε||g||²_π ,

where R^g=ψ^(-1) M K^g M ψ/r and ||R−R^g||≤ε by the kernel pointwise comparison: |(R−R^g)g|≤ε R|g| and ||R||=1. The expectation in this display uses the subprobability, with no division by its mass. Since J(0)≤||g||², (KB27.3) yields the simultaneous quadratic form estimate
   
    (1−ε)||g||²−E_g ≤ J(t) ≤ ||g||²       (0≤t≤τ),
    ∫_0^τ ∫ Σ_e |∇_e F_t|² dν_t dt ≤ E_g+ε||g||².       (KB27.4)

Equivalently, the linear map g↦F_t(z) on the common measure dt ν_t(dz)/τ is an approximate isometry of the **entire** spectral band [exp(−aH),1], with loss ≤aH+ε and genuine aggregate spatial gradient form ≤2βL²(aH+ε) for unit vectors there. This bound is independent of spectral rank and spatial volume except the explicit clock error. No per-vector choice of smoothing time or separate bad-union energy charge; all estimates are quadratic forms on one shared auxiliary law. By polarization the approximate-isometry errors have operator norm bounded on the whole band. Constants are finite for explicit n,β,L and any a,H. On exponential matched scalings aβ→0, ε can be chosen so βε→0; then all finite-energy band images have vanishing aggregate gradient. This is more than B24.6 for a smoothed representative but does not claim a comparable gradient on the raw g or an equality of the two dynamics. A fixed time t small enough for all functions need not realize the averaged gradient bound individually, and no state-count bound follows.

## KB27.3 Physical obstruction and concrete use

The latent density ν_t depends on the unknown true Perron function v. It is not product Haar or a law of independent Wilson slices. An estimate coercive in aggregate gradient under this common actual density, of scale adequate to beat βa, remains unproved. Even a product angular Brownian convolution with an additional slow exterior coordinate not affected by the spatial Laplacian would pass the smoothed bound with a gapless physical eigenvalue. More specifically a lattice massless Gaussian transfer with one regulator mode of per-step ω≈a² has unit slow linear eigenstate and heat at u≈1/a diverging; its kinetic intermediate Gaussian interpolation satisfies the same derivative identity and latent-pair energy bound (integration by parts with Gaussian decay), giving small gradient but no lower physical edge. Thus neither positivity/radial smoothing nor collective small-gradient information by itself rules out slow states. For the Wilson dynamics the next non-equivalent attack is a spatially local decomposition of ν_t (the two positive endpoint factors with a common deterministic heat time), e.g. show no invariant slowly varying nonconstant band images in this explicit measure by bounding cross-color angles or the conditional covariance of the smoothed probes. Do not substitute a Haar Poincaré inequality with extensive RN loss.

Normalization and sampling: from one true stationary amplitude-weighted endpoint pair with density v(x)K(x,y)v(y)/r, attach independent Euclidean Brownian bridges per link conditional on those endpoints in kinetic coordinates, integrate the radius clock, and retain only if all A≥d. Acceptance probability ≥1−ε, and normalized retained distribution is exactly the good pair, with the corresponding mixing clocks and spherical conditional paths. This is an existence construction with ideal continuous draws, not a finite-bit exact clock integration/simulation algorithm. The initial pair and v still lack an efficient iid preparation oracle; repeated latent samples from one pair do not create independent stationary pairs. Each independent complete accepted pair costs expected ≤(1−ε)^(-1) independent proposals, with k auxiliary Brownian bridges per proposal, and independent group of m pairs multiplies that cost by m. No reference to independent time slices or arithmetic height is used. The actual normalized kernel comparison and gradient estimate do not require random simulation.

Prior search (this branch's notes, keywords Hartman, Watson, subordinat, random-time/Bessel Laplace, Brownian bridge): no clock construction found. B24.6 gives arbitrary exterior but bounded polynomial degree and interaction order; TE26 full conditional entropy pays local KL for arbitrary band states, not this smoothed spatial gradient. AL26S polynomial kernel approximation does not factor a spherical diffusion. R26 source reading record kept; primary Brownian mixture reference above consulted Section 2 (2.1), while the derivation here uses Euclidean Gaussian disintegration and radial generator. This is a common compatible label/normalization comparison in the sense of the requested methodological inspiration only, not a number-theory implication. Same-lineage proof attempt, finite diagnostic kinetic27.py. Matched nontrivial continuum construction, unique vacuum and positive physical spectral edge unproved for SU(2); general compact simple problem separate.
