# CF28. Erasure of thick cross-section transports after actual Wilson flow

16 December 2026 UTC. OpenAI Codex, same-lineage R28 working calculation, effort unspecified, based on the R27 handoff at 433cc2c06d5b30062d169ec7f1f9728d2c9bcacd. This is an obstruction for a specified matching proposal. No framework axiom, perturbative running law, heat-trace hypothesis, independent validation or physical gap assertion.

## Result and decision test

Use the normalized finite four-dimensional SU(2) Wilson law on a periodic box, sides at least four, probability Haar on each positive link, with density proportional to exp(−β H), H = sum over elementary faces of 1 − Re U_p in unit quaternion conventions, β ≥ 0. Set V = F_t(U) at **lattice** flow time t ≥ 0. We allow the actual Wilson gradient field −grad H with the unit round link metric, just the spatial plaquettes on each time slice, or the sum restricted to plaquettes contained within specified disjoint time slabs. The flow generator excludes β. A constant change of convention rescales t. The identity map t=0 is included.

On one slice, form a rectilinear coarse grid as in [BL27D](independent27-dense.md), each coordinate-circle partition having at least two intervals of lengths between b and 2b, b large. A graph can use any r ≥ 1 distinct coarse links. Along each coarse link multiply **one SU(2) thickness-averaged transport per longitudinal position**, in order. For example at position x and axis μ, take longitudinal links at transverse offsets y of max norm ≤ w, w ≤ b/32, and put

    Z_y = L_y V_(x+y,μ) R_y,             T_x = Π( sum_y a_y Z_y ),        (1)
    Π(z) = z/|z| for z ≠ 0.

Here L_y goes from x to x+y and R_y from x+y+μ to x+μ using transverse flowed links in the corresponding two planes within the same tube. Use the straight central link for a zero sum. Include the central link, with identity attachments. Real constant weights are enough, including the usual one-step projected staple averages. The same construction works in any subset of axes including four, or using full transverse offsets in a slab if the support requirements below hold. A is an upper bound on the number of longitudinal links included per cross section, counting the central link. Allow A, w, t, r to grow with the cutoff.

Write G for the r resulting ordered transports. There exist absolute constants C,c > 0, adjustable from line to line, such that for

    Λ = C (1+β) A exp(C t),          b ≥ C Λ,

the following bounds hold. There is an exterior record E consisting of all flowed links except selected central cross sections, **plus** all their relative longitudinal link data as specified below. For the conditional law of G given E=e, there exists a product probability Q_e with single-coordinate densities within d = C exp(−c b/Λ) of one relative to Haar, such that

    exp(−2ε) ≤ d Law(G | E=e) / d Q_e ≤ exp(2ε),
    ε = C Λ (r b)^2 exp(−c b).                                         (2)

Bounds are uniform in the exterior, including extreme configurations. For d < 1 this implies for every centered L² function f of the whole graph, in its **true marginal**,

    || E[f | E] ||₂ ≤ κ ||f||₂,
    κ² = exp(6ε + 4 r d²/(1−d)) − 1.                                  (3)

One can cap κ by one. In particular b/Λ → ∞ and log(2r) = o(b/Λ) suffice for erasure. If log r ≤ D β, bounded t and A, b = K β² suffices for sufficiently large fixed K depending on those bounds and D. If b = exp(γ β+o(β)), γ > 0, and log r = O(β), even log A + C t ≤ (γ−δ)β for fixed δ > 0 suffices with the constant C of Λ. For purely spatial square cross sections A = (2w+1)² and fixed t, widths b^α with any α < 1/2 are allowed in this last regime. A separate illustration with genuinely growing t is t = o(β), fixed α < 1/2 and the same b. All these smoothing times collapse in physical units when a decays exponentially in β. The bound gives **no decision at t of order a^(−2)**.

This addresses [R27-REPLAY](R27-REPLAY.md), obligation 3, where [BL27Q](independent27-chi.md) needs exact pathwise conditional products. Even before flow, adjacent off-axis parallel links in (1) share action faces. After flow, the transformed action may couple every link to every other. The proof uses a normalized auxiliary localization on a compact group, a one-dimensional interval expansion with a joint score bound, and an estimate on the Hessian of the full inverse-flow action. The test for this route was erasure of arbitrary normalized nonlinear readings for a growing width or flow time, or a genuine surviving reflected witness. The former occurs in the regime above.

## 1. Product of interacting group variables

Here is the analytic estimate needed for one path. Write S = SU(2) with unit round metric and probability Haar. For M variables X on S^M let the density be proportional to exp h(X) with h real C². Suppose with Λ ≥ 1 and fixed a₀ > 0

    |grad_i h| ≤ Λ,       ||Hess_ij h|| ≤ Λ exp(−a₀ |i−j|).             (4)

All derivative bounds are pointwise, using the product metric. Then for M ≥ C Λ the density of X_1 ... X_M with respect to Haar obeys

    ||p − 1||∞ ≤ C exp(−c M/Λ).                                       (5)

Constants can depend on a₀. Arbitrary fixed factors inserted anywhere are permitted by unitary invariance in the Fourier calculation. No closeness of the full joint law to a product is assumed.

### Scores and auxiliary rotation

By the row and column sums in (4) the full Hessian operator norm is ≤ C₀ Λ. For any fixed unit vector of coefficients in the orthonormal invariant frames on all sites let D be its invariant vector field. Its divergence vanishes and its integral curves are geodesics, so |D²h| ≤ C₀ Λ. For s ≥ 0, Haar integration by parts under the normalized true law gives

    d E exp(s D h)/ds = −s E[(D² h) exp(s D h)] ≤ s C₀ Λ E exp(s D h).

Thus D h is sub-Gaussian with upper tail exp(−u²/(2C₀Λ)). A 1/2-net of the unit sphere in dimension 3M has at most 5^(3M) points by packing disjoint radius-1/4 balls in the radius-5/4 ball. The norm of the score vector is at most twice its maximal projected value on this net. Therefore for B sufficiently large

    Pr( ||grad h(X)|| > B sqrt(M Λ) ) ≤ exp(−M).                        (6)

This bound is for the genuine interacting law, including after freezing any exterior satisfying (4).

Given X, independently draw Y_i near X_i with symmetric kernel k_ρ(X_i,Y_i) proportional to (1−dist(X_i,Y_i)²/ρ²)_+^4, ρ=α/sqrt(Λ), with a fixed sufficiently small 0<α<1/4. It integrates to one in either argument by Haar invariance. In dimension three, radial volume proportional to sin²(u) du gives normalization comparable to ρ³, sup ≤ C ρ^(−3), and Fisher information ∫|grad k_ρ|²/k_ρ ≤ C ρ^(−2), setting the integrand to zero outside its support. The last bound follows by differentiating the fourth power, leaving a bounded second power. Parallel transport from X to Y along the product geodesic and (4) show that ||grad h(Y)|| ≤ ||grad h(X)|| + C₀ Λ ρ sqrt M. Hence except with probability ≤ exp(−M) in the **actual Y marginal**, at least 3M/4 sites have |grad_i h(Y)| ≤ B' sqrt Λ, with B'=2(B+C₀). Call such sites regular.

### Interval decomposition at the observed Y

Fix Y=y. The exact posterior has density proportional to exp h(x) product_i k_ρ(x_i,y_i). Use the normalized independent reference laws

    q_i(dx_i) ∝ k_ρ(x_i,y_i) exp[h(y with i replaced by x_i) − h(y)] dx_i.

For every site their relative density to k_ρ is at most exp(2Λρ), since the unnormalized tilt exponent has absolute value ≤ Λρ. At regular sites the exponent has absolute value ≤ B' sqrt Λ ρ + Λρ²/2 by Taylor, and its gradient in the ball is bounded by B' sqrt Λ + Λρ. The product rule and the kernel estimate thus give

    ∫ |grad q_i|²/q_i ≤ C₁ Λ                     at regular sites,        (7)
    ||q_i||∞ ≤ C ρ^(−3) exp(2Λρ)                 at every site.          (8)

All constants may depend on fixed α. To describe the remaining interactions let h_[i,j] be h at x on the interval and y elsewhere, with empty intervals evaluated at y. For i<j set

    b_ij = h_[i,j] − h_[i+1,j] − h_[i,j−1] + h_[i+1,j−1].

Summing these mixed differences telescopes to h(x) minus the constant and unary terms already used. Integrating Hess_ij along the two endpoint geodesics while holding the interior fixed gives on this posterior support

    |b_ij| ≤ u_ij = α² exp(−a₀(j−i)).

Write F_ij = exp(b_ij + u_ij) − 1. The posterior relative to product q_i is **exactly** product_(i<j)(1+F_ij) divided by its expectation Z' ≥ 1. Every F_ij is nonnegative, supported as a function on [i,j], with sup ≤ exp(2u_ij)−1 ≤ C u_ij on the product support. Expand this product over interval sets D. Let T(D) be the union of their sites. For s=a₀/2,

    sum_(|T(D)| ≥ M/4) product_(ij in D) ||F_ij||∞
      ≤ exp(−sM/4) product_(i<j) (1 + C u_ij exp(s(j−i+1)))
      ≤ exp(−sM/4 + C₂ α² M) ≤ exp(−sM/8).                            (9)

Choose α small depending only on a₀. This choice is made before the constant in (7). The sum over **all** sets without the restriction or exponential markers is ≤ exp(C₃ α² M), which we also arrange ≤ exp(M/4). The shift by +u_ij was important to avoid a small denominator or signed weight.

### Fourier contraction and rare readings

For a regular site take the unitary degree-l representation D_l, dimension l+1, and a unit vector v. Put W=D_l(X_i)v, m=E_q W. For the three infinitesimal generators J_k in the unit imaginary quaternion directions, sum_k ||J_k m||² = l(l+2)||m||². Indeed the negative sum of their squares is central by rotation invariance. Its scalar follows by taking the trace, since each generator has eigenvalues i(l−2j), 0≤j≤l, and 3 sum_j(l−2j)²/(l+1)=l(l+2). Integration by parts for left multiplication gives J_k m = −E_q[(W−m) D_k log q_i], with derivatives taken where the density is positive. The C¹ extension by zero and (7) justify this formula at the cutoff of the ball. By Cauchy–Schwarz,

    l(l+2)||m||² ≤ C₁ Λ (1−||m||²),
    ||E_q D_l(X_i)||op ≤ (1+l(l+2)/(C₁Λ))^(−1/2).                      (10)

For a nonexceptional y and a summand with |T(D)| < M/4, at least M/2 regular sites are untouched. Conditional on all touched variables these sites are still independent under the normalized summand. All intervening matrices have norm one. Thus the l-th Fourier coefficient in operator norm is ≤ (1+l(l+2)/(C₁ Λ))^(−M/4). Fourier inversion bounds the relative density error by the sum over l≥1 with factors (l+1)². For M ≥ C Λ this sum is ≤ C exp(−cM/Λ). To see this, use half the exponent at l=1. In the remainder Bernoulli's inequality gives (1+l(l+2)/(C₁Λ))^(M/8) ≥ (1+l(l+2))³ once M/24 ≥ max(1,C₁Λ). The remaining sum converges. Absolute uniform convergence and density of matrix coefficients identify the density. The estimates survive positive averaging of normalized summands.

For summands in (9), bound their unnormalized measure by the product reference times the corresponding product of suprema. The reference product pushes to a density bounded by the largest bound in (8), by conditioning on all but one factor. Since Z' ≥ 1, (9) bounds the exceptional contribution to the density by C ρ^(−3) exp(2Λρ−sM/8). For exceptional y use the same argument with all interval sets, and average against (6), giving at most C ρ^(−3) exp(2Λρ−3M/4). Both are ≤ C exp(−cM) once M ≥ C Λ, increasing C as needed. Their total masses satisfy the same bounds, so subtracting one in (5) is justified as well. This proves (5), including the rare tails. Total variation alone would have been insufficient for (3).

## 2. Actual density after Wilson flow

We give the estimate because omitting the flow Jacobian or assuming independent smeared links would change the measure. Let d(e,f) be periodic ℓ¹ distance of the two start sites, allowing distance zero across different directions. All link sums of exp(−d) about any fixed site are bounded by an absolute constant, uniformly in the periods. For the log density h_t of V relative to product Haar,

    ||grad_e h_t|| ≤ K,        ||Hess_ef h_t|| ≤ K exp(−d(e,f)),
    K = C(1+β) exp(C t).                                              (11)

Indeed set B = −grad H_flow for the plaquette set used by the flow and write W(s)=F_(−s)(V). Smoothness on the finite compact product gives a global diffeomorphism with inverse F_(−t). The exact log density, up to an additive constant, is

    h_t(V) = −β H(W(t)) − ∫₀ᵗ (div B)(W(s)) ds.                         (12)

The negative sign is the inverse Jacobian, by differentiating the pullback volume element along −B. In our round conventions div B = −12 sum_(p in flow) Re V_p since each of the four link Laplacians acts on a linear coordinate by −3. In particular this too is a sum of local terms with bounded first two derivatives. A twist changes a face sign and leaves these bounds valid.

For details of uniformity, embed each sphere in real four-space. The tangential gradient components admit smooth local ambient extensions by using the orthogonal tangent projector I−q q^T in each differentiated link and the polynomial face expressions (quaternion inversion on the sphere uses conjugation). Along the compact orbits the first and second derivatives of the reverse vector field are bounded by absolute constants. Its link component at z depends only on links within a fixed distance R₀ and a bounded number thereof. A link sensitivity J_ze(s) for a unit initial variation at e satisfies

    |J_ze(s)| ≤ exp(C s − d(z,e)).

In fact the maximum over z of exp(d(z,e)) |J_ze| satisfies the integral Gronwall bound with coefficient at most a constant times exp(R₀). For a mixed second variation L_zef use initial product geodesics: the mixed acceleration is zero initially for distinct links and bounded by one on the diagonal by the second fundamental form of a unit sphere (or use polarization). Its inhomogeneous equation has the same linear part and a source bounded by

    C sum_(z',z'' near z) |J_z'e| |J_z''f| ≤ C exp(C s − d(z,e) − d(z,f)).

Multiplying by exp(d(z,e)+d(z,f)) and using Gronwall once more gives |L_zef(s)| ≤ C exp(C s − d(z,e) − d(z,f)). In both arguments we can start with weights exp(2d) instead, increasing the absolute constants, since R₀ is fixed. The chain rule for each local term at z in (12) therefore gives first and second derivative bounds C exp(C s−2d(z,e)) and C exp(C s−2d(z,e)−2d(z,f)). Sum over z using d(z,e)+d(z,f)≥d(e,f), the bounded exponential sums, and absorb the time integral into C exp(C t). This proves (11) for intrinsic first and same-link second derivatives and all mixed blocks. The estimate is uniform even when the flow is restricted to spatial faces or fixed slabs. No bound on field smoothness under the Wilson law was used.

## 3. Thick orbits, geometry and true conditional comparison

Select on each path M=floor(b/3) consecutive longitudinal positions centered in its interval. Their distances along the interval from its endpoints are ≥ b/4 for b large, and any two in a path have periodic longitudinal separation equal to their index separation since the period is ≥ 2b. The selected links at any position are the entire collection of parallel links in (1). Positions on different parallel coarse links either lie on rows with transverse separation ≥ b or on nonoverlapping longitudinal intervals with the stated end buffers. For perpendicular coarse links a selected position's longitudinal coordinate is at least b/4 from every grid coordinate on that axis. The other tube stays within w of one of those coordinates. Consequently the selected groups of distinct paths are separated by at least c₀ b in d, for an absolute c₀>0. Moreover no transverse attachment of another path, including at a nonselected end, uses a selected link: on parallel rows the directions differ, and on perpendicular rows the same b/4 versus w bound applies. The same facts hold across all periodic seams. Within one path every attachment is transverse.

Freeze all links V outside the selected groups. Inside each group use central X_i=Z_0 and relative variables D_y = X_i^(−1) Z_y, with D_0=1, omitting D_0 from the coordinates. The map to X_i and D_y preserves product Haar exactly, by first fixing X_i and using translation invariance for each remaining link. Freeze every D_y as part of E. What remains has log density h_t restricted to

    V_(x+y,μ) = L_y^(−1) X_i D_y R_y^(−1).

These are linked **isometric copies of one rotation** per position, and geodesics in X_i give componentwise geodesics. Thus no second derivative of this orbit map enters the covariant Hessian. The observed T_x at the position is precisely X_i times a frozen factor, including the zero-sum convention. The proof permits any measurable rule of this form, for example weights depending on the frozen data, provided the final observable has the claimed support and covariance when those are used. It does not require differentiability of a polar projection. The unselected factors are frozen. Arbitrary iterative reprojections mixing different longitudinal positions need not have this property. The continuous Wilson flow was handled separately by (12).

For the log density h of all remaining rotations, let S_i be the set of selected microscopic links at position i. From (11),

    |grad_i h| ≤ A K,       ||Hess_ij h|| ≤ K sum_(e in S_i,f in S_j) exp(−d(e,f))
                                      ≤ C A K exp(−dist(S_i,S_j)/2).

The last step uses the summable half exponent for each e. Thus the cost is linear in cross-section size even when its interior interacts. Within a path (4) holds with a₀=1/2 and Λ=C A K, including the diagonal. Across paths the bound is Λ exp(−c b). In particular these estimates hold for **each** frozen value of all rotations on other paths.

For the combined conditional density anchor each path at the identity vector and take h⁰ = h(anchor) plus the sum of the unary path differences, each varying one entire path with all others anchored. Then ||h−h⁰||∞ ≤ C Λ (r b)² exp(−c b) = ε. To see this, vary paths successively and subtract the corresponding changes with preceding paths at anchor. Integrate the mixed derivatives between distinct paths along the componentwise geodesics, each of length ≤ π per coordinate. Each pair of rotations on different paths is charged once. Exact normalization of both log densities costs at most a further ε in log ratio. For r=1 one may set ε=0. Exponentiating h⁰ and normalizing yields independent path laws, each satisfying (4). Applying (5) separately and pushing the two-sided ratio through the graph map proves (2). Products of independent complete Wilson samples are unnecessary. The independent auxiliary rotations used above are conditional randomization of an integral, not extra physical samples.

To verify (3) let p_e and q_e be the two graph densities in (2) and p̄ the actual marginal, all with respect to product Haar ν. For any e,e' the single-coordinate q laws have chi-square divergence at most v=4d²/(1−d), since each density lies between 1−d and 1+d. Product normalization, then (2), give

    ∫ p_e²/p_(e') dν ≤ exp(6ε) ∫ q_e²/q_(e') dν
                      ≤ exp(6ε)(1+v)^r ≤ exp(6ε+rv).

Convexity of the reciprocal gives the same inequality with p̄ in the denominator by averaging over the true exterior. Subtracting one bounds ∫(p_e−p̄)²/p̄. Cauchy–Schwarz against this density difference proves (3), as in [BL27Q](independent27-chi.md). In particular both directions of graph/exterior relative entropy are bounded by 6ε+rv, by Jensen for log and convexity of relative entropy in either argument. This is information on the retained graph only.

## 4. Physical scope

For graph support inside a positive-time slab, choose flow separately within that slab and its reflection using reflected face sets, or flow independently on each spatial slice. The measured graph is then an exact positive-time observable in the original fields. Its reflected copy is measurable in E. For any true centered f including cutoff-dependent nonlinear functions, reflection symmetry, (3), and Cauchy–Schwarz give

    | E[ (θ f) f ] | ≤ min(1,κ) E |f|².                               (13)

Here θ includes complex conjugation. Where ordinary Wilson reflection positivity applies this is a bound on the squared centered reflected norm. Bounded ordinary second moments cannot give a nonzero reflected limit in the erasure regime. A renormalized reading with fixed positive reflected norm would need an ordinary second moment at least of order 1/κ. For full four-dimensional Wilson flow one still obtains the covariance estimate for disjoint reflected graph supports in **V** with the same geometric separation from selected variables. Such an f need not be supported in positive time in U. No reflection-positivity or state-norm claim for the full spacetime flow is made here.

With spatial flow and slice-local graphs the same estimates pass to the actual stationary slice law at each fixed spatial volume and β by first taking the ordinary time period to infinity. Specifically, the finite-period one- and two-slice expectations converge on continuous tests by the positive compact Wilson transfer's simple Perron eigenvalue and normalized trace gluing as in [BL27 §3](independent27.md). Equivalently at finite spatial cutoff, the single-step continuous strictly positive kernel on the compact slice has a uniform positive minimum. The remainder in its normalized powers tends uniformly to zero after sandwiching the L² operator remainder between two continuous kernel rows of bounded L² norm. Thus bounded measurable graph marks with a possible projection discontinuity pass too, and truncation gives L². For the true gauge-invariant Perron-transformed transition P and f centered under its stationary law, next-slice f is measurable in the exterior, whence

    0 ≤ ⟨f,Pf⟩ ≤ κ ||f||²,      ||1_(P≥exp(−aH_*)) f||² ≤ exp(aH_*) κ ||f||²

for any proposed spacing a>0, H_* ≥ 0. The lower sign uses positivity of the ordinary transfer, from nonnegative degree coefficients of the crossing kernel, commuting gauge averaging and the spatial half-weight sandwich. The bound concerns this observable subspace, not all eigenvectors.

Nothing in the argument proves a universal obstruction to local smoothing. A full slice of flowed links always determines the raw slice by inverse flow at finite cutoff. Arbitrary functions of the **unreduced** field therefore have exactly its original capacity. Retaining all individual factors of each long product, the relative data D_y alongside the graph, or a separate local flowed energy mark falls outside (13) in general. Nonzero reflected signal on the polynomial weak-field scales of [W10](ward10.md) and [F18](flow18.md) is compatible with this result. At those scales the present lower size requirement b ≥ CΛ can fail. The coherent Ward score obstruction in [CW22](matching22.md) and the conditional susceptibility assumption in [NC20](matching20.md) are not premises here.

## 5. Sharpness and controls

**The spatial cross-section price occurs in the actual conditional Wilson law.** At t=0 take a single coarse interval in one spatial direction, with a full m by m square of transverse spatial offsets at each position, m=2w+1, A=m², and positive constant weights. Freeze E to identity, including all relative D_y. Then all selected links in a given cross section are the same X_i. A face with two such links has constant action. A face with exactly one selected link contributes 1−Re X_i. There are 2A such faces from the two temporal sides and 4m from the spatial boundary of the square. No face meets two longitudinal positions. Thus the conditional X_i are genuinely independent with density proportional to exp(λ Re X_i), λ=β(2A+4m). All unselected factors are identity, and the observed product has fundamental mean

    c(λ)^M I,     c(λ)= E_λ Re X = I₂(λ)/I₁(λ).

The ratio follows from the Haar radial integral as in [BL27 §1](independent27.md). For λ→∞ put z=λ(1−Re X). The density is proportional to exp(−z) z^(1/2) (2−z/λ)^(1/2) on [0,2λ]. Dominated convergence for mass and first moment gives λ(1−c(λ))→3/2. Thus if M/λ→u finite, this mode tends to exp(−3u/2). Identity conditioning is a null point, but all kernels and the positive averages at this point depend continuously on the frozen data. Each cutoff therefore has neighborhoods of positive exterior probability with arbitrarily close conditional means. In particular the order β A for (5) as a **uniform conditional** estimate on these spatial orbits cannot be reduced even in original Wilson theory. This does not lower-bound the typical reflected norm. The temporal boundary is important. For a full three-dimensional transverse cube the same identity example has only its surface number of unary faces.

**Hessian summability without range decay fails to give (5).** On S^M take h(X)=Re(X_1 ... X_M)/M. Every link gradient and every mixed Hessian block is at most 1/M in norm by unit quaternion multiplication and geodesic differentiation. Thus the full Hessian operator norm is bounded by one. Yet Haar product sends the ordered product to Haar, so tilting yields c(1/M) = 1/(4M)+O(M^(−3)) for its fundamental coefficient by the uniform-sphere second moment and sign symmetry. This violates any fixed positive-rate exponential bound. The mixed derivatives can reach 1/M even at separation M−1, so (4) fails with uniform exponential constants. Similarly, duplicating X and X^(−1) as separate observations would give a deterministic product. The independent orbit coordinates cannot be counted twice.

**Massless comparison with both outcomes.** In the finite noncompact Gaussian Maxwell model of [BL27 §4](independent27.md), let J be the real current of a simple planar contractible loop of perimeter L, averaged over A edge-disjoint transverse translations. It is transverse, has zero harmonic part, and ||J||²=L/A. For the linear four-dimensional heat flow the real pairing with the flowed potential has variance

    β^(−1) ⟨J, exp(−2t Δ) Δ^(−1) J⟩ ≥ exp(−32t) L/(16 β A)

since the nonzero transverse Laplacian eigenvalues are ≤16. Thus the wrapped U(1) angle loses every fixed nonzero Fourier coefficient, indeed approaches uniform density by summing the Gaussian coefficients, when the lower bound diverges. This real linear averaging is a comparison, not an identification with nonlinear projection in SU(2).

Conversely the massless theory retains local spatially flowed field signals at positive physical scale. In the infinite-volume 4D exact-form Gaussian field with covariance P=dd*Δ^(−1) use the 12-component packet m^(−2) a(x₀/m) b(x_space/m), with smooth nonnegative nonzero real profiles supported at times (1,2) and inside a unit spatial box respectively. Apply spatial heat flow at time τ m² for fixed τ≥0, and reflect about time zero. The cross covariance tends to

    ∫ |b_hat(p)|² (p₁²+p₂²) exp(−2τ|p|²)/(2|p|)
          [∫ a(s) exp(−s|p|) ds]² d³p/(2π)³ > 0.

Indeed the 12 multiplier is (ω₁+ω₂)/sum ω_j, ω_j=4 sin²(k_j/2). Under k=ξ/m the Fourier-transformed packet divided by m² converges by Riemann sums and is uniformly bounded by C_N(1+|ξ|)^(−N) on the rescaled fundamental domain by summation by parts. Dominated convergence applies since both the multiplier and the heat factor have modulus at most one. The time transform of 1/(ξ₀²+|p|²) gives the displayed expression, as in [W10](ward10.md). Spatial heat at τ>0 has infinite spatial tails but remains temporally supported, and τ=0 already gives strict positivity for compact packets. The diagonal variance also has a finite limit. The bounded sine of this centered Gaussian reading has limiting reflected covariance exp(−v) sinh(c)>0 for limiting diagonal v and cross c. UV erasure of the wrapped loop signal and massless survival of linear field smears coexist. There is no spectral-gap inference.

## 6. Search, attribution, verification and remaining obligation

Local search of the supplied follow-up corpus for flowed and smeared links, thick paths and gradient flow led to [BL27D](independent27-dense.md), [BL27Q](independent27-chi.md) and [R27](R27-REPLAY.md). The related weak-field, matching and susceptibility notes above address other classes of readings. GitHub default-branch query “smeared holonomy” returned no match. The open-PR query “Wilson” surfaced the conditional crossover draft #10133 and the broader YM4D draft #10114, among others. Their scope descriptions did not supply the conditional law bound here. This was a targeted search, not a novelty determination.

* B. Simon and L. G. Yaffe, [Rigorous perimeter law upper bound on Wilson loops](https://doi.org/10.1016/0370-2693(82)90815-2), pp.145–147, [text inspected](https://citeseerx.ist.psu.edu/document?doi=0e299f8ac9bfde25f669ee60233a97bb0e5f1bf6&repid=rep1&type=pdf), eqs. (3)–(5), (12)–(13), compare gauge-transformed transfer kernels to bound nontrivial representation eigenvalues and discuss rectangular loops with an infinite-volume order assumption. The conditional link method of S. Chatterjee is recorded with its primary locations in [BL27](independent27.md). The present estimate concerns a finite-volume law of product coordinates after flow.
* R. Gupta, D. Daniel and J. Grandy, [hep-lat/9304009](https://arxiv.org/pdf/hep-lat/9304009), eq. (3.1), describe the spatial APE projected staple sum for SU(3). Formula (1) uses the SU(2) quaternion projection and only the stated cross-section equivariance. M. Lüscher, [Properties and uses of the Wilson flow in lattice QCD](https://arxiv.org/pdf/1006.4518), §4.1, eqs. (4.1)–(4.3), uses the finite-lattice diffeomorphism and transformed action including Jacobian. Formula (12) derives the corresponding identity in the conventions here. No positive-physical-flow-time regularity result is imported.
* Reused [OpenAI reading](reading-openai.md) and directly reread [Arithmetic tensor geometry 2013–2064](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2013-L2064), blob 0a77d073455e0aad605714aed0fc009598b633a6. The modular shared-label estimate separately charges corrections and their placement entropy under a modular spectral-flat premise. Here (9) explicitly sums placements of all intervals and pays for their whole supports. No divisibility or modular estimate is assumed.
* Separately reread L. Alpöge's [November outline](https://alpo.ge/remark.pdf) p.4 items 8–10,12,14–16, on multiplicity, cost, common periods and further averaging. For the distinct December collaboration see [earlier reading](reading-alpoge.md) and the direct [M62381 lines 120–166](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L120-L166) reread, unofficial mirror blob 83dbe76d46db1fe887350e92a9e00fa1765b8fc9, absorbing the logarithmic power and cutoff cost on a square scale. No verification against official archives or Lean replay. The present calculation charges all Fourier dimensions and the rare summands' density bound before taking the limit. Independent repetitions of the entire Wilson experiment would require independent draws. For k such repetitions the pair integral bound in §3 raises to the kth power, so the log budget multiplies by k. The auxiliary kernel is internal to one experiment and supplies no additional independent Wilson fields. No arithmetic conclusion is transferred.

[Finite diagnostics](coarse28.py) use fixed synthetic quaternion inputs, the full interval expansion at M=5, a one-plaquette inverse-flow Jacobian integral, SU(2) Casimir and Fisher comparisons, boundary counts, long-range tilts, and finite Maxwell Fourier checks. They test potential failures of the argument, without sampling an interacting Wilson ensemble or certifying asymptotic constants. The one-plaquette reference is independently reducible to R'=4(1−R²) for R=Re U_p; its inverse Haar Jacobian (cosh(4t)−R sinh(4t))^(−3) follows from the one-dimensional radial density and the inverse scalar map. Omitting it fails normalization. This and the other diagnostics are same-lineage only.

Remaining construction target: retain a gauge-invariant, temporally local spatially smoothed energy or curvature packet at fixed physical radius, and derive a nonzero separated covariance under the actual normalized Wilson law, including control of the connected normalization. The inverse-flow Hessian bound grows exponentially in lattice flow time, so it does not control that regime. Full continuum construction, identification, vacuum uniqueness and strictly positive physical lower edge remain unresolved for SU(2), with the general compact simple case separate.
