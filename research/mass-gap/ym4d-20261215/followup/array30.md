# AR30. Joint transport for arrays of Wilson packets and an area lower bound

16 December 2026 UTC. Same-lineage working derivation on the supplied ordinary isotropic SU(2) lattice. This is an unseeded use of the signed second Ward calculation of [W11](signed11.md). The power range below for growing four-dimensional packets exceeds the m≤λ^α, α<1/3 range of the unseeded [W20](ward20.md) thin-slice argument. We use a different class of probes. The stronger seed-dependent scales of [I16](entropy16.md) do not follow here.

## 1. Simultaneous statement

Use λ=√β. Take even spatial side n≥1024 times the dyadic ceiling of √λ and even temporal period at least that large, or use the stationary Perron cylinder. All arrays below are finite, contained in an unwrapped rectangle of widths at most half the periods (arbitrary finite time width on the cylinder). There is no bound on the number of readings apart from the geometry. Use probability Haar.

Fix 0<ε<1/2, η=ε/8, an integer k with kη/2>2 and a real smooth nonnegative nonzero product bump φ supported strictly in (0,1)^4. Choose dyadic m→∞ with m≤λ^(1/2−ε). In each of any s distinct aligned m-cells of the same grid, take the same translated scalar test on spatial faces 12,

    f(x)=m^(k−2) ∇₃^k [φ(x/m)].

Here ∇ is the unscaled lattice difference. For large m the faces are internal. Form the three-color vector by summing f times λ Im of the face transported from the cell's lower corner by the dyadic paths of W11. Observe a bit with conditional probability

    p(z)=1/4 + exp(−|z|²)/2.

Use private independent randomization given the **one** underlying Wilson field. These readings are gauge invariant and flat-sign neutral. We also allow a separate elementary case m=1 with one unweighted face per selected basepoint of a single orientation, taking its own basepoint as root. For this case take η=1/32, and allow the edge endpoints to go one step beyond the basepoint cell.

Let P_W denote the joint bit law, Q the same private bit channels fed by the joint centered real Gaussian vectors of covariance

    Σ_il = ⟨f_i, P f_l⟩ I₃,       P=d d* Δ^(−1) on infinite-lattice two-forms.

The vectors in Q can be correlated. Uniformly over the selected cells and all such periods,

    D(P_W ‖ Q)/s = o(1).                                        (AR30.1)

In fact there is a coupling of the Wilson and Gaussian bits with expected fraction of mismatches o(1). The result permits dense arrays even in four dimensions. This is a rate per reading. It does not say that the joint variation distance goes to zero for arbitrary s.

One may instead use a block-diagonal reference Σ₀ obtained by keeping paired translates together and setting covariances between different pairs to zero. If the omitted scalar covariance rows have ℓ² norm at most ρ≤1, both conclusions hold with O(√ρ)+o(1) in place of o(1). This prices the loss in replacing a common Gaussian law by independent pair experiments. The proof works for any partition with the indicated row bound. All constants can depend on the fixed profiles and exponents.

## 2. Localizing the joint Ward calculation

Take H and r the dyadic floors of m λ^η and m λ^(η/2) respectively. Partition into dyadic trees on disjoint H-boxes, shifting the tiling by multiples of m. Remove every reading within 12r of a box boundary. A shift exists removing at most C r/H of the fraction by averaging on the m-grid. The half-period margin permits embedding the needed boxes without identifications. Their trees agree inside each retained m-cell with the original tree after a common prefix. Thus the length of its reading is unchanged. Work with the resulting vectors Z in the respective H frames. Distinct H-boxes do not need independent fields. Derivatives supported well inside one do not differentiate paths in another. At most C(H/m)^4 vector readings are in any one box.

Use scalar rows i,l including colors. For all smooth vector tests ψ on retained entries there are random coefficients A,B satisfying

    E[Z·ψ(Z)] = E[A·ψ(Z) + (Σ+B):∇ψ(Z)],    (∇ψ)_il=∂_l ψ_i,
    max_i (E|A_i| + E‖B_i·‖₂) ≤ d_λ=o(1).                       (AR30.2)

Here Σ is restricted to retained rows. The matrix norm in the second line is taken on each realization before expectation. We give details, since individual weak limits do not imply this estimate.

For row i use h₀=d*Δ^−1 f_i, l₀=dΔ^−1 f_i, each cut off by the same smooth scalar at radii r to 2r, producing h,l'. Let J=log(2λ), K(z)=(1+|z|)^−3. The [W10.5](ward10.md) kernel argument gives, allowing fixed shifts of lattice indices,

    |h(x)|+|l'(x)| ≤ C w(x),    w(x)=m^−2 Σ_{z in cell i} K(x−z) ≤ C/m.
    ‖f_i−dh−d*l'‖₁ ≤ C m²(m/r)^k,      ‖dh−Pf_i‖₂ ≤ C (m/r)^(k+2).

Indeed the first differences of the potential outside the core are O(m^(k+2)|x−center|^(−4−k)) by summing the k differences on the kernel. The first residual only contains derivatives of the cutoff. The squared tail for the second estimate sums over four-dimensional shells. In the elementary case use k=0 for the second estimate only. The first residual there is paired directly against the field using [S11.1](stokes11.md), costing C J^C(1/r+r/λ) in L² by annular size r^−4 and difference r^−5. Denote the respective first costs by e₀, using the elementary moments [H17.3](heat17.md) in the growing case. These tend to zero. Since the f_l have bounded ℓ² norms and disjoint supports, Bessel gives a row ℓ² error ≤C(m/r)^(k+2) for replacing ⟨dh,f_l⟩ by Σ_il, including off-box entries. The zero derivative in other boxes agrees exactly with zero pairing against dh.

Let s_x≤CH be the largest local dyadic side near x as in [T17.3](match17.md), for the terms inside the box. Uniformly in the shift,

    Σ_{x in box} K(x−y)s_x ≤ C H J²,        Σ_x w(x)s_x ≤ C m² H J²,
    Σ_x w(x) ≤ C m² H,       Σ_x w(x)s_x K(x−y) ≤ C(H/m) J².   (AR30.3)

Use O(t⁴/a+t³) points near seams of spacing a in a radius t ball, sum weighted by a≤H over dyadic scales, then sum shells with K. The second estimate sums the first over the m-cell, the last uses sup w. No special alignment of each individual packet relative to the larger seams is needed.

## 3. Signed drift and differentiation of the whole array

Apply W11.2–8 in the H-box with scalar multiplier ψ_i(Z). We detail the row budget in L¹. In each use of integration by parts keep the random coefficient of the multiplier or of its first derivative, instead of bounding the multiplier by a norm depending on the full dimension. All operations are finite at fixed cutoff. The Wilson identities are local with the rectangular estimates used in [L30 §3](lift30.md).

* In λ^−1 D_h Z_l the identity insertion is ⟨dh,f_l⟩. Each local insertion error costs C(H/λ)/m in first norm by the rectangle estimate, bounded local paths and sup w. The frame commutator costs C(H/m)/λ since the path length is O(H) and the commutator vanishes on the identity face. Multiply by ‖f_l‖₁≤Cm². This gives C mH/λ per in-box entry.
* The action and cube errors after this first Ward step are exactly the W11.4 types with weights bounded by Cw(x), up to L¹ drift C m²H/λ². The latter counts real-part errors using the elementary moments. A typical remaining term is a scalar component b_x F_x, with ‖b_x‖₂≤Cs_x/λ. In the notation of W11.4 its coefficient comes from one component of (Ad_V−I)c or Ad_V(c×Im U), with only bounded-length local words.
* Apply the singleton Ward calculation to that same color component of F_x, with multiplier b_x ψ_i(Z), at radius m (a fixed multiple of one for the elementary case). This fits inside the guard. The residual paired with b_x costs C(s_x/λ)J^C(1/m+m/λ) by W11.5. The second action and cube discrepancies cost C J^C s_x H/λ² by W11.6 and the first estimate of (AR30.3). Specifically the product of b_x, a local edge deviation and a scaled elementary face deviation has first norm ≤C J^C s_x s_y/λ² by Hölder as there. Interpolation at exponent 2/(1−1/J) preserves the second-moment bounds up to constants since H is polynomial in λ. The differentiated coefficient costs C s_x/λ² by W11.7. Its leading term vanishes because the contraction takes the same color as the singleton generator. Differentiating a norm in its place would lose this cancellation.
* For the derivative of ψ_i the singleton field has weight ≤CK(y−x). Local insertions summed against |f_l| cost ≤C/m, hence including b_x and the outer sum the expected absolute coefficient of ∂_l ψ_i costs ≤C J² mH/λ. For the frame term use Cauchy on b_x and the scaled face deviation, then retain all path weights. Its cost is bounded by

      C λ^−2 Σ_z |f_l(z)| Σ_{y on path to z} Σ_x w(x)s_x K(y−x)
          ≤ C J² m H²/λ².

  This uses (AR30.3) and length O(H). The second step differentiates a multiplier with no previous derivative. No second derivatives of ψ occur.

All bounds on drift terms above include the outer weight sum when combined below. The support count C(H/m)^4 bounds the row ℓ² norm by adding the absolute random entries in that box. Thus an admissible d_λ is

    C[e₀+(m/r)^(k+2)
        + J^C (1+(H/m)^4)(mH/λ + m²H²/λ²)].                    (AR30.4)

For example the singleton residual contributes at most C J^C(mH/λ+m³H/λ²). The two leading powers in the last bracket after counting entries are ≤C λ^(−2ε+5η) and C λ^(−4ε+6η). In the elementary case m=1 use the displayed formula directly. All decay. The same estimate holds with Σ₀ by adding ρ to d_λ. This is a summed signed Ward estimate, without a uniform conditional-moment premise.

## 4. Moving all readings at once

Write d=d_λ+ρ (ρ=0 for full covariance). Use the [SH30](shell30.md) interpolation with target C₀=Σ₀+σ²I. Leave Z unchanged, so the defect matrix changes to B' with an additional −σ²I as well as the reference change. For a=e^−t and q=√(1−a²), conditional velocity component i has mean absolute value bounded by

    a E|A_i| + (a²/q) σ^−1 E‖B'_i·‖₂.

This follows by conditioning first on the field when evaluating the absolute Gaussian linear form. SH30's flow proof applies literally at fixed cutoff because Z is bounded and C₀ is positive definite. Integrating both weights, summing over rows and coupling off the added target noise costs ≤Cs(σ+d+d/σ) in expected ℓ¹ distance. Take σ=√d for small positive d, or a limiting value when d=0.

For the smooth growing profiles even σ=0 works with cost Csd. In fact for one color put w=d_lat* Σ_i a_i f_i with arbitrary scalar coefficients, where d_lat is the lattice differential. The supports of these individual codifferentials and their nearest differences are disjoint for large m. Riemann sums give ‖w‖²≥c m^−2 Σ |a_i|² from the nonzero transverse derivatives and ⟨w,Δw⟩≤C m^−4 Σ |a_i|². Fourier Cauchy gives aᵀΣa=⟨w,Δ^−1 w⟩≥‖w‖⁴/⟨w,Δw⟩≥c' Σ |a_i|² for nonzero a. This lower bound passes to principal blocks and their direct sums. Thus the inverse square root in the velocity bound costs only a profile constant. This shortcut need not hold on dense contiguous elementary arrays.

Extend the coupling to omitted rows by disintegration of the two full marginals. Charge each omitted bit a constant. On the others, the probability p is Lipschitz and bounded away from 0 and 1. Common uniforms bound expected mismatch by the summed absolute differences of probabilities. Joint convexity applied to the coupled conditional product channels bounds KL in the stated direction by C times the same sum, using the Bernoulli bound on [1/4,3/4]. This proves both assertions with rate C(r/H+√d). The comparison is for noisy observations. No gauge-dependent vector convergence in a preassigned common frame has been deduced. Cylinder passage for finite arrays uses the ordinary Perron limit on fixed finite supports and continuity of finite probabilities.

## 5. A matching area obstruction to SH30

Take U and S as in [SH30](shell30.md) with b large. Select corresponding spatial plaquettes 23 at x₁=0 and x₁=−5 at time zero, separated along coordinates 2 and 3 on a grid of spacing D in the first half of the cube, using s≥c_D b² pairs for b sufficiently large. Their edges belong to U and S respectively. The elementary Gaussian in one color has variance v=1/2 by axis symmetry. With h_j=4 sin²(p_j/2), t=h₂+h₃+h₄ and ω=2 asinh(√t/2), its matched covariance is

    c = ∫ (h₂+h₃) exp(−5ω) / √(t(t+4))  d³p/(2π)³ > 0.

This follows by Fourier inversion in direction 1 of the scalar difference operator (the decaying recurrence root is exp(−ω)). Thus matched Gaussian bits have covariance

    γ = [( (1+2v)²−4c² )^(−3/2) − (1+2v)^−3]/4 > 0             (AR30.5)

by the three independent colors and the Gaussian integral. Off-pair covariance has row ℓ² norm O(D^−4) by the second Green differences decaying as distance^−4. Hence the true pairs can be coupled to independent Gaussian-based pairs with as small an expected mismatch fraction as desired by taking D sufficiently large **fixed**, then λ large.

Write X,Y for the two bit arrays. Under the reference, I(X;Y)≥2γ²s by Pinsker on each pair. For any two coupled binary strings of length j with mean error fraction θ, both conditional entropies are ≤j h₂(θ) by encoding their bitwise difference and binary entropy concavity (here h₂ denotes binary entropy). Apply this to the two marginals and the joint law. For small enough mismatch the true I(X;Y)≥γ²s. Independent private channels and data processing now give

    I(U;S) ≥ c' b².                                             (AR30.6)

In particular the unconditional nearby-wall step used in SH30 has the correct order b² under those inputs. Sharpening that step to o(b²) is impossible in its range. This does **not** lower-bound the original conditional information across a long time interval. Applying the same construction to the massless Gaussian gives the same area obstruction.

## 6. Positive density of slow states without a seed

For growing m take matched spatial arrays with spacing Dm, packing s≥c_D(n/m)³ cells in half the spatial box. Use the two time cells [−m,−1] and [m,2m−1], separated by cuts at 0 and m. Each face is spatial. In the Gaussian comparison v_m≤C by projection and the matched covariance c_m is bounded below by a positive constant for large m. Indeed for a product φ the spatial factor in the inverse-time Fourier integral is the modulus squared of the spatial transform, multiplied by h₁+h₂. For each pair of times use exp(−ω|t−t'|)/√(t_s(t_s+4)) with t_s=h₁+h₂+h₃ and ω=2 asinh(√t_s/2). The time weights are nonnegative. On a small fixed box of scaled momenta mp near zero avoiding the vanishing axes, the spatial transform including m^(k−2)∇₃^k has modulus ≥c m by the Riemann sum and the difference multiplier. The kernel including the numerator is ≥c/m, time weights sum in pairs to ≥c m² and the momentum volume is ≥c/m³. All other contributions are nonnegative. Thus (AR30.5) gives a fixed bit covariance floor. Off-pair scalar covariances are ≤C(D|j|)^−4 at nonzero grid displacement j by the kernel estimate and the two ℓ¹ masses. The same entropy argument gives I(X;Y)≥c s.

Let ℛ be the stationary real Wilson transfer conjugate to R by the positive Perron vector, Π its neutral gauge-invariant projection. Let C_X,C_Y map functions of the two arrays by conditional expectation to the adjacent cut slices. The actual stationary Markov pairing is

    K=C_X* ℛ^m C_Y,     I(X;Y) ≤ log ‖K‖_HS² ≤ log Tr(Π R^(2m)).

Indeed K has joint-to-product likelihood kernel and Jensen gives the first inequality. The contractions have neutral image by gauge invariance and flat-sign invariance of the contractible cells. This proves an unseeded lower bound c(n/m)³ on **log** neutral heat up to the stated m. No circle heat has been equated with a slab heatbath.

For clarity, there is also an extensive low-energy rank bound. The reference past bits are independent with common probability p₀. The pair comparison gives D(P_X‖Ber(p₀)^s)≤δs with arbitrarily small fixed δ by the choice of D and then large λ. Thus for any ordering, with p_i=E[X_i|X_{<i}], Σ E|p_i−p₀|≤s√(δ/2) by chain rule and Pinsker. The joint coupling also bounds the sum of absolute differences in E[(X_i−p₀)Y_i] from the matched reference covariances by twice the expected number of bit errors. For at least half the indices,

    E[(X_i−p_i)Y_i] ≥ γ_*/2

where γ_*>0 is a common reference floor, by choosing errors small. Normalize these past martingale differences to unit L² vectors w_i. Their norms before normalization are ≤1 and positive. They are orthonormal. With f_i=C_X w_i one has ‖ℛ^m f_i‖≥γ_*/2 by pairing with C_Y Y_i. Hence the centered neutral spectral projection for ℛ^m≥γ_*/4 receives ≥3γ_*²/16 squared weight per such vector. The f_i are a Bessel family of bound one by contraction. Thus

    rank Π(1−P_vac) 1_[exp(−C/m),1](ℛ) ≥ c (n/m)³.              (AR30.7)

These are upper bounds on excitation energies in lattice units. In particular the argument cannot produce a positive physical lower edge.

### All group sizes

The one-sided version of [TY21](ward21-typical.md) improves (AR30.7). With changed constants, for every integer h₀≤h≤s,

    rank Π(1−P_vac) 1_[exp(−C h/m),1](ℛ)
        ≥ c floor(s/h) exp(c' h).                                (AR30.8)

Use q=floor(s/h) successive groups of h labels. For each group the same comparison applied to that subset gives I(G;G')≥c₀h for past and future strings G,G', with 0<c₀≤1 fixed independently of D once the mismatch threshold is met. Write E for earlier past groups. Chain rule gives Σ I(E;G)≤δs from the above product-marginal KL comparison. Thus at least q/2 groups have I(E;G)≤4δh. Keep these groups, retaining the original ordering and histories.

For one kept group set a=c₀/8. Restrict the past observation to the event P(G|E)/P_G(G)≤exp(ah). Its discarded mass is at most (4δ+1/(eh))/a since the negative part of log likelihood in expectation is at most 1/e. Let μ be the resulting subprobability on (G,G'), of mass p. Choose δ sufficiently small then h₀ sufficiently large that p≥1/2 and I(μ/p)≥c₀h/2. Indeed the loss is at most 4(1−p)h log 2 + 3 log 2 by the binary entropy of mixing. Jensen and domination of mutual information by divergence to any product give

    Σ μ(g,g')²/[P_G(g) P_G'(g')] ≥ p² exp(c₀ h/2).

The left side is the squared Hilbert–Schmidt norm of A* C_X* ℛ^m C_Y B, where A maps a function of G into the past multiplied by the good indicator, B embeds functions of G' in the future. Both are contractions. Hence ‖ℛ^m C_X A‖_HS²≥exp(c₀ h/2)/4. Subtract the conditional expectation of A given E, obtaining A₀. The removed operator has squared HS norm at most exp(ah), since summing the squared good conditional masses divided by P_G uses the defining ratio cutoff once. The triangle inequality gives ‖ℛ^m C_X A₀‖_HS²≥exp(c₀ h/2)/16 at large h. The A₀ are contractions with mutually orthogonal past martingale ranges, including when some groups were skipped. Their images under C_X are jointly Bessel and centered neutral. Subtract the contribution of ℛ^(2m) below exp(c₀ h/2)/(32·2^h), costing at most exp(c₀ h/2)/32 per group by dimension. Summing gives (AR30.8). The asymmetric argument uses no positivity of the rectangular channel kernel as an operator.

## 7. Scope and cost

The simultaneous comparison uses one array and counts all in-box differentiations. An independent copy of the full experiment adds its full KL cost, and r independent copies multiply that total by r. Reusing the same bit strings is not independent sampling. Conditioning on past bits is controlled only on average by the KL chain. Rare conditioned strings can have large defects. Independent fields on the two sides would erase the paired covariance. The reference is itself massless, so reproducing these estimates is compatible with no mass gap. Neither the physical tuning nor survival of matched interacting fields has been shown.

This adapts the joint-comparison and common-period multiplicity questions in the separate [GA30 source record](activation30.md) by a direct Wilson calculation. No number-theory theorem is used as an analytic assumption. The new inputs relative to W20 are the signed row estimate, transport in the summed absolute metric and private bit channels for a correlated reference. Same-lineage checks and finite diagnostics do not certify the earlier Ward premises. Next seek estimates on information transmitted beyond a buffer that retain conditioning on previous tiles. The actual unconditional wall cost saturates its area order.
