# Extension to a specified interval of marked couplings

**Claim.** Fix $0<a_*\le1$ with $Q=6T(a_*)<1$, where $T$ is the single-link total-variation function in the strong-coupling note. In particular $a_*=1/3$ works, since the variance speed bound $T(u)\le u/2$ is strict for $u>0$ by strict Cauchy–Schwarz in the spherical law. For every $0\le a\le a_*$ and $0\le b\le\beta$,
$$
 |L_i(a,b)|\le C_* n^3 a^4 \bigl(\eta^2+e^{-c_*n}\bigr),
 \qquad i=H,R.                                                \tag{S5}
$$
The constants may depend on $a_*$. All other hypotheses and notation are those of (S1). No assumption on the size of $6T(\beta)$ is made.

**Proof.** It suffices to keep the estimates of §§1–2 of the open-layer note and show that in either word law
$\mathbb E|R_a|\le C_* n^3(\eta^2+e^{-c_* n})$ throughout the interval. For $a\le c_0$ use the earlier proof to recover the factor $a^4$, and for $a>c_0$ increase the constant by $c_0^{-4}$. Take the smaller exponential rate when joining the bounds.

Hold $X,Y$ fixed in the seam integral $G_t$, $0\le t\le a_*$. The auxiliary spin at a vertex has a conditional spherical density with six neighbors, since each edge contributes the dot product with an orthogonal transform of the other spin. Altering one neighbor changes the parameter by at most $2t$. The influence is at most $T(t)$ by the two-vector argument in the strong-coupling note. This applies equally to free subgraphs.

For each spatial edge $e$, write $f_r$ for the expectation of its half-trace in this spin system restricted to the induced graph on vertices at distance at most $r$ from the endpoints of $e$, with free exterior. Put $g_0=f_0$, $g_r=f_r-f_{r-1}$ for $r\ge1$. The pinned comparison of the strong-coupling note gives
$$
 \sup_{X,Y}|g_r|\le4 Q^{r-1},\qquad r\ge1.                   \tag{S6}
$$
Indeed, after pinning the vertices of distance $r-1$ in both graphs the interiors have identical specifications. The two conditional means differ by at most twice the sum of the disagreement probabilities at the endpoints. One then integrates over the two boundary laws. For $r=1$ the trivial estimate suffices. Once the graph covers the torus the sequence stabilizes. Therefore $\partial_t\log G_t=\sum_e\sum_r g_r$.

Each $g_r$ is invariant under independent site gauges on the two fields, including at the free edge of the ball. For $r\le n/8$ choose a tree rooted at one endpoint with depth at most $r+1$. The fundamental cycles have lengths at most $2r+3<n$. As in §3 of the open-layer note, the largest residual angles $d_X,d_Y$ in the two tree gauges obey
$$
 d_X^2\le C(1+r)^4\sum_{p\in B_r}\delta(X_p)
$$
and likewise for $Y$, with at most $C(1+r)^3$ plaquettes in the enlarged neighborhood $B_r$. Use the same tree for both fields. Interpolate all links of each field from identity along shortest rotations, with speeds divided by $d_X$ or $d_Y$, respectively. A zero maximum makes the mixed difference zero. Otherwise call the resulting two-variable function $g_r(s,v)$, reaching the two fields at $s=d_X,v=d_Y$. It is defined for all real $s,v$.

Every partial derivative of total order at most five is bounded by $C(1+r)^{15}$. Indeed the derivatives of each individual bond along these paths are bounded at fixed order, since both speeds are at most one. Differentiating the numerator and denominator of a spin expectation $j$ times produces at most $C_j(1+r)^{3j}$ times the unmodified positive denominator in absolute value, by the product rule and the number of edges. The same bound for the quotient follows by differentiating the product of denominator and expectation.

Take a centered second difference of step $h$ in each parameter. After division by $h^4$ the result averages $\partial_s^2\partial_v^2g_r$ over a square of radius $h$ against the product of two triangular probability densities. It differs from the derivative at the center by at most $Ch(1+r)^{15}$. Conversely its magnitude is at most $16h^{-4}\|g_r\|_\infty$. By (S6), using $h=Q^{(r-1)/5}$ for $r\ge1$ gives
$$
 \|\partial_s^2\partial_v^2 g_r\|_\infty
 \le C_*(1+r)^{15}Q^{r/5}.
$$
The bound also covers $g_0$ by increasing the constant. At zero in either parameter the first derivative in that parameter vanishes for every fixed value of the other, by conjugation invariance as in §3. The mixed difference between the fields and identity therefore costs at most one fourth of this bound times $d_X^2 d_Y^2$.

Take the expectation using (S2) on both sides of the seam. Cauchy–Schwarz gives a bound $C_*(1+r)^{29}Q^{r/5}\eta^2$ on the expected absolute mixed difference for $r\le n/8$. Larger radii cost at most $16Q^{r-1}$ by (S6) directly. The summed cost per edge is at most $C_*(\eta^2+e^{-c_*n})$. Integrate in $t$ from zero to $a$, holding the endpoint fields fixed and taking the outer expectation in the original or replaced word law at the final coupling $a$. There are $3n^3$ edges. This proves the assertion.

**Limit of the method.** The auxiliary three-dimensional system is estimated uniformly over its fixed endpoint fields. Once $6T(t)\ge1$, (S6) no longer supplies summable decay. The interval in (S5) is for the altered layer only, and the spatial-volume factor still prevents using a fixed positive width to establish the continuum test. The central square remains open.

## The fourth power cannot be improved at fixed volume

The finite Haar control in seed.py leads to an exact check on the marked dependence. Hold $n,\beta$ fixed and $0<b\le\beta$. Let $\Gamma_B$ be the open chain obtained from $AB$ by cutting the $A$ step at $a=0$. Denote its two endpoint slices by $X,Y$. Then
$$
 L_H(a,b)=\frac{a^4}{32}\sum_p
 \operatorname{Cov}_{\Gamma_B}\big(w(X_p),w(Y_p)\big)+O_{n,\beta,b}(a^6).
$$
The fourth-order coefficient is strictly positive.

Indeed the only supports giving mixed terms at degree four in $\log G_a$ are elementary cycles with each edge used once, by the tree argument and $n\ge16$. For an oriented cycle, reverse any wrongly oriented edge using $w(U)=w(U^{-1})$ and cyclicity. Every proper nonempty subset of the four distinct edges has a leaf and integrates to zero. Thus the mixed monomial coefficient in the log equals its coefficient in the integral. The four normalized half-traces give a factor $2^{-4}$. Each vertex integration contracts one fundamental matrix entry with one conjugate, contributing a factor $1/2$ and paired index equalities. The two remaining traces are those of $X_p$ and $Y_p^{-1}$. This gives $w(X_p)w(Y_p)/64$ per cycle. The checkerboard change $U_x\mapsto(-1)^{x_1+x_2+x_3}U_x$ makes the entire seam integral even in $a$. Its order-two term is independent of the fields by the forest argument. In the difference defining $L_H$, scalar and one-endpoint terms therefore cancel through order four. Each of the two $AB$ circles reads the paired endpoints of one chain. Each $A$ step in $ABAB$ instead reads endpoints on **different** independent chains at $a=0$. This proves the formula.

For strict positivity, let $T$ be the ordinary symmetric transfer, $T_b$ the transfer with its temporal plaquette coupling set to $b$, and $M$ the ordinary positive spatial half-weight vector. Up to normalization the open two-endpoint expectation of $f(X)g(Y)$ for real functions is
$\langle Mf,T^{m-1}T_b T^{m-1}Mg\rangle$.
The two end marginals coincide by reflection. Both transfers have strictly positive quadratic form on nonzero gauge-invariant vectors, since all single-link convolution multipliers are strictly positive and the spatial multipliers never vanish. Hence the displayed operator has strictly positive quadratic form on that space. For each $p$ take both functions to be the plaquette half-trace minus its endpoint mean. The resulting covariance is strictly positive. This argument supplies no lower bound uniform in the side or cutoff.
