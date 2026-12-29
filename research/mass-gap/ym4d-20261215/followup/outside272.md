# WC272. Pressure curvature and two weak Wilson displays

29 December 2026. Same-family exploratory argument, OpenAI GPT-6.3 Astra max. No independent standing. Use [DC271](critic271.md) notation at 8|M, s=2M, V=s³, M/m in a fixed compact subinterval of (0,∞), β comparable with log m. Import [FP272 (4)](fold272.md), [PC272 (3),(3a)](critique272.md) and [SH170i §4](heat170i.md). [Finite controls](outside272.py). Compare [CW272 (4)](window272.md). No UT34H input in the exceptional-set estimates.

Let p be the thermodynamic isotropic pressure per site, μ=p'' as a positive measure, and

    K(β) = 1 + sup_{0<r≤β/2} (β²/r) μ([β-r,β+r]).

For finite K, p is differentiable at β. Integrating its slope from β to β(1-z) gives FP272 (5) with L=K, c=-β p'(β)/6 and ε=0, |z|≤1/2. Moreover 0≤c≤2. Indeed on cubic tori PC272 (3) at zero displays bounds the mean of every scaled face by 2, by axis exchange. Integrate the resulting bounds on the derivatives of the pressures before the thermodynamic limit. In particular μ([B/2,3B])≤C/B for B≥4. Consequently

    |{β in [B,2B] : K(β)>D}| ≤ CB/D,    D≥2.                 (A)

Each bad center has a witnessing interval, of length ≤ C B² μ(interval)/D. On a compact subset select a finite open cover by the interiors, take a disjoint subfamily of closed witnesses in decreasing length and triple the selected intervals to cover. Sum and use inner regularity. The supremum is measurable by taking rational relative radii from above and the endpoint.

Write $X_*=(X,U)$, W=E_β, and R_t the entire vector of first radii. The following inequality holds for Y=W, or any record obtained by processing W with independent randomness. It also holds for Y equal to the opposite full crossing, or its action vector, if the conditional bound on predicted actions is verified for that Y. Only the processed W case is needed.

    I(D_t;Y) ≤ C V t⁴ + C K t²/β² [ I(X*;Y)+V(t²/β²+β/M) ].     (B)

Use the last proof of PC272 (3a) with Y in place of W. It only requires independent first noises, free simultaneous first gauges given Y and the radial product likelihood. The common information cost is at most I(X*;Y)+CVt²/β². For Y processed from W the predicted actions remain bounded by 4 by conditioning down. For Y the opposite action vector, conditioning on its values need not preserve positivity of the opposite insertion. Avoid this issue entirely by using the following weaker version for arbitrary gauge-preserving Y. Apply FP272 (6) with B there equal to 2β+2. This replaces K on the right by K+β. For the sum over the three orientations use the same information bound three times. The sum about the actual mean is at most that about c. All occurrences of K below may therefore be replaced by K+β, and no conditional positivity for non-Gaussian records is assumed.

First use (B) with W and PC272 §1. SH170i bounds I(X*;W)/V by C log(1+β) m^{-p₀}, p₀>0.215, shortening d-1 to the preceding even period. For K≤m^δ,

    J(0)-J(β m^r/√V) = o(1)   if  2r+δ<p₀,  0<δ<p₀,  r≥0.       (C)

Indeed the lost strips are at most twice (B). For any β_m comparable to log m, all except a fraction O(m^{q-δ}) of the interval β_m(1±m^{-q}) satisfy this condition for 0<q<δ, by (A), using two dyadic intervals if necessary. The comparison is uniform over M in the indicated range. It gives no claim that the prescribed UV235 β_m avoids the exceptional set.

For the square with both precisions weak take Y=E_t by independent Gaussian degradation from W. The original DC271 §4 orbit comparison yields directly

    I(X*;E_t) ≤ C V (t²/β² + t⁴).

Indeed the opposite vertex gauges are still free given X*. Use the same product reference and the actual second moments from PC272 (3) averaged under the ordinary circle. No conditional action bound given the raw crossing is necessary. Inserting in (B) gives the sharper square estimate

    I(D_t;E_t) ≤ C V [ t⁴ + K (t²/β²)(t⁴ + t²/β² + β/M) ].      (D)

This holds for 0≤t≤min(t₀,1). For every δ>0 and K≤m^δ, t=m^{-1-δ/2}, (D) vanishes as β→∞. The left side equals half the integral of the mixed covariance square over [0,t]². Thus a strictly larger two-weak square can be removed along with the thinner full strips. No decrease for the remaining off-axis square is shown.

A fixed-sequence variant of (D) uses the value of K in CW272 (1) in place of the curvature bound and adds CV t² ε²/β² by FP272 (5). The linear pressure error then obstructs power gains. A countermodel has one common fair sign S, H_i=1+ε S and conditionally independent uniform four-dimensional directions at radii √(4−2H_i/β), at each crossing independently given S. Equivalently, use two stationary signs on the period-M circle with transfer eigenratios 1 and exp(−m^{-2}), which agree at the two cuts with probability 1−o(1). This array is gauge invariant, bounded, and satisfies the centered linear pressure envelope log E exp Σ a_i(H_i−1)≤εΣ|a_i|. The sum of squared output lengths has conditional mean 3V(4+t(4−2H_i/β)) and variance 3V(8+4t(4−2H_i/β)). Hence both displays recover the same sign with probability tending to one if Vt²ε²/β²→∞, yielding information tending to log 2 by data processing. This tests the error term and free gauges only. It is not an unrestricted Wilson example.

Method comparison. Bo'az Klartag and Or Ordentlich, [Strong data processing for Gaussian channels](https://arxiv.org/pdf/2406.03427), Theorem 1.6 (34), proof via Theorem 1.11 (40) and the final implication to Theorem 1.6. The upper is C_LS/(C_LS+1/t) at precision t with no log-concavity requirement. Two applications would yield a product for the two displays. No adequate Wilson log-Sobolev constant for the full signal has been supplied. (B) instead uses the scalar action pressure and pays the two angular errors. Main and open PR searches for strong data processing Gaussian channel, posterior covariance Wilson, oriented pressure MMSE yielded no code hits and one PR query hit #10114 whose relevance was not established. No priority claim. Finite controls in outside272.py test the atomic convex pressure envelope and the Gaussian squared-length moments. The first trial with weight 7/800 did not detect omission of K, so the first kink weight was increased to 7/160 to challenge that omission. No independent verification yet.

## A scalar Gaussian comparison even at exceptional couplings

Here is a supplementary reduction for the prescribed sequence. Keep the full opposite display $W$. Let $G_{t,e}=t b_e/\sqrt8+N_e$, $b_e=4-2H_e/\beta$, with fresh independent standard real normals. For absolute $C_0$ large and $t\ge0$ sufficiently small,
$$
 I(G_{t(1-C_0 t)};W)-CVt^4
 \le I(D_t;W)\le I(G_{t(1+C_0 t)};W)+CVt^4.                          \tag{E}
$$
Thus up to $t=o(V^{-1/4})$ a scalar Gaussian observation of the temporal action vector at precision $t^2/(2\beta^2)$, with the displayed small change in amplitude, suffices. This is a comparison, not itself a small information bound.

Replace the first radii one edge at a time, conditioning on all other hybrid outputs. For any resulting prior of $b\in[0,4]$ and $W$, let $f_w,f$ be the conditional and unconditional densities of that single output relative to its zero-signal law. Set $\Delta=f_w-f$, $d=E[b\mid w]-Eb$. For the radial law use $F,G$ of PC272 (2). For the scalar Gaussian use $F=z/\sqrt8,\ G=(z^2-1)/16$. In both cases $E_0 F^2=1/8,\ E_0 FG=0$ and
$$
 \Delta=t d F+t^2(E[b^2\mid w]-Eb^2)G+O_{L^4}(t^3).
$$
The bounds are uniform by bounded $b$ and Gaussian exponential moments. For $0\le v\le1$, $\|(f+v\Delta)^{-1}-1\|_2\le Ct$ by the radial lower bound or Gaussian lower $e^{-Ct|z|-Ct^2}$ and Hölder. Integrate the second derivative of relative entropy along this segment to get
$$
 D(f_w\Vert f)=\int_0^1(1-v)E_0[\Delta^2/(f+v\Delta)]\,dv
       =t^2d^2/16+O(t^3d^2+t^4).
$$
Indeed the denominator correction costs at most $Ct\|\Delta\|_4^2$ and the cubic term in $E_0\Delta^2$ vanishes. Changing the Gaussian amplitude by the stated factor absorbs $O(t^3d^2)$ in either direction. The other outputs have the same joint law on both sides of each replacement because noises are independent given the field. Sum the conditional information differences and apply PC272 (3a)'s angular cost. This proves (E), including arbitrarily correlated temporal action arrays.

Compare Krzakala, Xu and Zdeborová, [Theorem I.1 and Appendix A](https://arxiv.org/pdf/1603.08447#page=6), on channel universality in a rank-one setting. Here the required error is absolute and uniform in the remaining record. The argument above supplies its own comparison. Uniform log concavity for the localized tensor estimate in Klartag and Lehec, [§5, Proposition 5.1 and Lemma 5.2](https://arxiv.org/pdf/2507.15495#page=23), is unavailable even for a single first signal link given the opposite display. Its quaternion law is rotationally invariant and has $E|A_e|^2\ge4-4/\beta$ by PC272 (3) at $t=0$. A radial log-concave density on the ball of radius two has second moment at most $8/3$ by comparing its decreasing radial density to the uniform ball. This excludes that hypothesis for $\beta>3$.

**Decision.** Use (E) to test the remaining scalar information up to $o(V^{-1/4})$ at the exact tuning. At order $V^{-1/4}$ the independent angular error can be essential by [ZC272](center272.md). The ordinary full heat upper and the physical conclusions remain open.
