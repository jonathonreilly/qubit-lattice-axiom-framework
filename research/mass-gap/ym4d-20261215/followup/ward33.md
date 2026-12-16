# Two local Ward improvements for the radial PW32 packet

16 December 2026. Written by the Ward researcher, with an augmented-coordinate suggestion from the tensor researcher. The research lead reviewed the argument and reran the finite diagnostics. All three used OpenAI GPT-6.3 Astra at max in separate contexts, same family. No independent review or formal verification. On the branch at 1f7f2e7ae5d62947e96e51227c707ce234bc7c24, use exactly PW32 §1, AR30 §1 and J31 §4, including the unseeded period margin, fixed smooth profile, private noise integrated out, λ=√β, n=DmN, and the conditional cut floor J31.2. Let J=log(2λ), R dyadic between 16m and r, and S the dyadic ceiling of √λ. Constants may depend on the fixed profile and exponents. For every nonzero coherent vector u in the PW32 span, including the uniform character, the conditional bounds at integer times are

    ‖ℛ^t u‖²/‖u‖² ≤ C N³ L⁴,   L = m²(m/R)^k + √J m^(13/4)/λ,   t≥7R.       (1)

For R=r≤λ^(1/4), m≤λ^(1/6), a second, larger-patch estimate gives

    ‖ℛ^t u‖²/‖u‖² ≤ C N³ J^C m^16/λ^5,                          t≥7S.       (2)

Both right sides times exp(2) bound relative squared weight on energies ≤1/t. For ε=1/4 and k>128, (1) at R=r goes to zero for m≤λ^(1/16), n≤λ^(11/10) (leading exponent 33/10+10/16−4=−3/40). For m≤λ^(1/32), (2) reaches n≤λ^(3/2) (9/2+13/32−5=−3/32). For m≤λ^(1/80), n≤λ^(8/5) gives −3/80. Both retain the spatial N³ loss. No continuum matching, vacuum uniqueness, or spectral edge follows.

## A. The first error is quadratic

Write f for the scalar face test and take a fixed unit color ξ. Use the dyadic tree of W11.2, with the prescribed intrinsic m-cell. Let X=ξ·Z, Y=λD_(hξ)H_W, A=X−Y, ℒ=D_(hξ)/λ, v=⟨Pf,f⟩. Use both compact potentials h,l at R from W10.5. Then q=f−dh−d*l has ℓ¹ norm ≤C m²(m/R)^k, dh=Pf on f, and a=‖dh−Pf‖²≤C(m/R)^(2k+4) by AR30 §2. In particular ‖dh‖²=v+a since dh is exact and ⟨dh,Pf⟩=⟨dh,f⟩=v. Set D_X=ℒX−v and D_Y=ℒY−v−a, so ℒA=D_X−D_Y−a. For any multiplier B on the future slice t≥7R, the exact identity E BYW=E BℒW holds for smooth W, since the varied links miss the slice and D has zero Haar divergence. This also follows on finite circles long enough to avoid temporal winding, before Perron passage at fixed cutoff.

For g(x)=(1−2x²)exp(−x²), averaging g(ξ·Z) over the unit sphere gives exp(−|Z|²), by integrating the derivative of x exp(−x²). Solve

    g−E g(G)=xψ−vψ′,       ψ=xη−vη′,       G~N(0,v).

The first solution ψ is odd. For either centered source h₀ use ∫₀^∞ e^(−s) E h₀′(e^(−s)x+√(1−e^(−2s))G) ds, by Gaussian integration by parts. All needed derivatives are uniformly bounded. Apply the identity first with W=ψ(X), then with W=Aη(X). This gives exactly

    E B[g(X)−E g(G)] = E B T,
    T = A²η(X) + (D_X−D_Y−a)η(X) + A D_X η′(X) + D_X ψ′(X).                (3)

The same color is essential. The common path rotations cancel from ξ·Im Q and Re Q, leaving just the four local exp(±th_e ξ) insertions. In ℒX one ξ insertion is projected on ξ. In ℒY two ξ insertions occur in a real trace. In each case every single imaginary edge error vanishes by orthogonality or cyclicity. Single real errors obey |1−Re V|=|1−V|²/2. Thus QW21.9–10 apply with face weights |f| for X and unaltered for Y. With w_x bounding nearby |h|,|l|, Δ_x the largest |1−V_e| in a fixed local neighborhood, and b_x the largest λ|1−Q_p| there, the exact local estimates are

    |D_X| ≤ C Σ |f_x| w_x Δ_x²,        |D_Y| ≤ C Σ w_x² Δ_x²,
    |A| ≤ |⟨q,ξ·F⟩| + C Σ w_x (Δ_x b_x + b_x²/λ).                          (4)

The last estimate follows by the action and cube expansion W11.4 or N17.5 before expectation, with no linearization of path lengths.

Take tree side H=32R, lower corner −m floor(H/(3m)) relative to the intrinsic cell corner in each axis. This preserves its suffix. For any dyadic spacing d≥8m dividing H the origin is at distance ≥d/8 from its seams by reduction modulo d/m. In balls of radius z≥m around zero, the largest nearby common side s_x therefore satisfies s_x≤Cz. Counting O(z⁴/d+z³) points per seam scale gives Σ s_x^p≤C_p z^(3+p) for p>1. On the core w≤C/m and on outer dyadic shells w≤C m^(k+2)z^(−k−3), by W10.5. Thus

    Σ w s^p ≤ C m^(p+2),   Σ w² s^p ≤ C m^(p+1),   Σ |f| w s^p ≤ C m^p

for the powers 5/4, 2, 5/2 and 4 used here (k>4). Allow fixed neighbor shifts throughout.

Use M12.2, the separate unseeded fourth norm C(uv)^(5/8)/λ of a rectangle, extended by the two actual antipodal cuts of the respective even periods as in plaquette14, “Moments on the cylinder”. Sorting the dyadic edge loop costs C s_x^(5/4)/λ in fourth norm since the sums of the 5/8 powers of segment lengths are O(s_x^(5/8)). This fourth norm is an additional input beyond W10.6. Interpolate Δ≤2 to order 4/(1−1/J) and use H17.3 on b at order 4J. Hence ‖Δ b‖₄≤C√J s^(5/4)/λ. From (4),

    ‖A‖₄≤CL,      ‖D_X‖₂+‖D_Y‖₂ ≤ C m^(7/2)/λ²,     ‖D_X‖₄≤C m^(5/4)/λ

where the last uses Δ²≤2Δ. Consequently ‖T‖₂≤CL². Pair (3) with centered B of unit second norm, average over ξ, restore the bit factor 1/2 and use PW32 §3 duality. Cauchy and J31.2 give (1).

## B. Recenter the quadratic error using the exterior of a larger tree

This step uses N17.3, N17.5–6 and the rectangular geometry in L30 §3. The elementary moment H17.3, without M12.2, suffices for the inner calculation here. Extend the tree by a common prefix to an outer dyadic patch of side 64S with inner H-cell well inside. All H-cell vertices share that prefix, including the endpoints of all inner edges used. Formula (3) still holds in this frame. All inner quantities in (4) can be written using just its rooted internal faces Q_p and edges V_e because the same-color path derivatives cancel. Averaging ξ recovers the exact mark in either frame.

Here are details of the smooth extension needed for the new Ward test. Use coordinates F_p=λ Im Q_p on all internal faces and u_e=λ Im V_e/s_e² on internal non-tree edges (s_e is the actual dyadic common side). On the event λ|1−Q_p|≤J throughout the cell, unit swaps give |1−V_e|≤C s_e² J/λ, hence positive real parts eventually since H≤32 λ^(1/4). The complement has probability O_M(λ^(−M)) for every fixed M by H17.3 and polynomial cell size. Clamp each real coordinate smoothly to ±2C'J, identically through ±C'J with bounded first two derivatives, with C' sufficiently large. Rebuild Q and V from these imaginary parts and the positive square roots, keeping tree edges one. Treat F,u as independent arguments for this smooth extension. Use the norm

    |U|_* = sup|U| + Σ_i sup|∂_i U| + Σ_{i,j} sup|∂_ij U|.

Products cost an absolute factor. In this norm Q−1 costs CJ/λ, V_e−1 costs C s_e² J/λ, and their real-part defects cost the respective squares by the square-root formula.

Define the extension of A by its exact Hodge expansion in (4), rather than subtracting unrelated large X and Y. More explicitly use q·F, the difference between the ordinary and locally rotated insertions on each action face, and the cube defect dF, with the latter rewritten by subtracting the two equal ordered triple products of transported faces. What remains in λ times the imaginary parts consists of the differences between transported and untransported F and products with at least two factors Q−1 up to local conjugacies, as in W11.4. These identities are needed only on the true event. For D_X,D_Y use the four-edge insertions of QW21.9–10 and their deterministic identity values, expanding face words in V, independently of the Q coordinates. Every remaining term has a real defect or at least two deviations. Thus the same bookkeeping as (4) gives, for W=J m²(m/R)^k + J²m⁴/λ,

    |A|_*≤CW,   |D_X|_*+|D_Y|_* + a ≤ C J² m⁵/λ² + a ≤ CW².

Indeed Σ w s²≤C m⁴ and Σ w² s⁴≤C m⁵. Treat X in the smooth factors ψ′,η,η′ as one additional unrestricted coordinate, as suggested by the parallel tensors33 worker. Since W=o(1) in (2), the corresponding extension T̃ of (3) obeys |T̃|_*≤C W². This saves the m⁴ derivative cost of first expressing X as a linear combination with ℓ¹ mass O(m²). Outside the event the true T grows at most polynomially by (4) and compactness, so the L² difference is smaller than any fixed inverse power.

For each edge replace u_e by (J_e F)/s_e² with the signed sorting list of N17.3, whose absolute row sum before dividing is ≤C s_e². The L² error per replacement coordinate is ≤C s_e²/λ≤C H²/λ. Since we sum *suprema* of derivatives, the total L² error is ≤C W² H²/λ. The resulting smooth function U(F,X) still has |U|_*≤C W² by the row bound, without a dimension factor.

Apply the singleton Ward test at radius S to each scalar component i of the H-cell faces in the outer frame. In the notation of N17.5–6,

    E B F_i φ(F)= E B [A_i φ(F)+ Σ_j(P_ij+B_ij)∂_j φ(F)],
    max_i ‖A_i‖₂≤C J^C λ^(−1/2),     max_ij ‖B_ij‖₂≤C(H+1)/λ.

The plateau covers the entire inner cell and the varied links miss time t≥7S. These bounds hold for the chosen offset by S11.1 and the uniform seam count T17.3.

Adjoin X to this row system, still evaluating it as ξ·Z on the true law. The target covariance is the pushforward of P by adjoining that same linear combination, hence singular. For singleton rows i, the new column error in second norm is at most C(H/m + m²)/λ by N17.6, since Σ |f_z| K(z−z_i)≤C/m. For the new row use the original h at R. Its drift ‖A‖₂≤C[m²(m/R)^k+J^C m³/λ] follows from (4), W10.6, interpolation as in PW32 and the p=1 seam sum with one logarithm. For a column j the deviation of ℒF_j from the local identity insertion (dh)_j ξ costs C(H/m+1)/λ in L². Indeed ‖h‖∞≤C/m, local edge deviations cost C H/λ in L² and the outer path commutator costs C/λ, since each path sum of |h| is bounded by summing the dyadic Green tails along a monotone path. Outside the plateau, replacing dh by Pf adds ≤C m^(k+2)R^(−k−4) by W10.5 (also for faces farther out). On the packet itself all edges have common sides ≤m, so the X,X entry costs C m²/λ by summing against |f|, with no plateau error. All these errors are ≤C J^C λ^(−1/2) for the stated parameters.

For centered B of unit second norm solve the multivariate Gaussian Stein equation for U with this augmented covariance. As in (3), use the integrated Ornstein–Uhlenbeck gradient, valid for singular P, with each component bounded by sup|∂_i U| and derivative by sup|∂_ij U|/2. Since B is centered the Gaussian mean term vanishes. The preceding estimates gives

    |E B T| ≤ C J^C W² (λ^(−1/2) + H²/λ) + O_M(λ^(−M)).

At R=r, kε/16>2, W≤C J² m⁴/λ. This yields C J^C m^8 λ^(−5/2) in one-packet norm and proves (2). The second step is orthogonality to the actual future slice, with no independent Wilson copy.

## A control on the scope of (3)

Let M=N³ independent spatial standard three-color Gaussians Y_x be refreshed at each time, and take an independent common standard three-color Gaussian Z with reversible AR(1) time correlation exp(−|t|/n²). This has positive semidefinite transfer. Use the same radial p at the cut on Y_x+δ Z with δ→0. For each ξ, ordinary integration in ξ·Y_x gives (3) exactly with v=1, D_X=D_Y=a=0 and A=δ ξ·Z. Indeed the derivative in this direction misses all future variables. The cut norm floor holds because the conditional variance given Z tends to Var p(Y)>0 and sites are conditionally independent. The common part of one mark given Z is the centered version of

    1/4 + (2·3^(3/2))^(−1) exp(−δ²|Z|²/3).

Dividing its centered part by δ² gives a nonzero centered quadratic limit in L² by dominated convergence. The normalized uniform sum has common variance Θ(Mδ⁴) and independent remainder variance O(1). At 1≤t=o(n²) only the common part survives, with relative loss tending to zero by its quadratic limit and AR correlation. If Mδ⁴→∞ the squared response ratio tends to one. Thus the exact one-direction Ward identity, derivative cancellation and small fourth-norm residual alone permit the N³ loss at precisely the quadratic scale. This changes the law and does not implement the outer Wilson rows in B. The massless Maxwell control of QW21 also survives local Gaussian comparisons. A uniform bound still requires spatial cancellation among the centered residuals or different dynamics.

Search scope included the branch records above, main code for Wilson Stein Ward, open PRs for Ward packet, and an arXiv search for weak-coupling Wilson exterior Gaussian Ward estimates. No outside theorem imported. The diagnostic ward33.py checks power arithmetic including the exponent before separating the packet coordinate −11/64 at m≤λ^(1/64), n≤λ^(3/2), an exact quartic form of (3) sensitive to every term, and the slow uniform control at δ²=1/n, t=n, M=n³. The prior internal inputs are unverified. All claims here are working arguments only.
