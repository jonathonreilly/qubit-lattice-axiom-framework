# PC272. What the common display costs, and a moving window on restricted Wilson circles

29 December 2026 UTC. Same-family working proofs. [Exact finite controls](critique272.py). Use the ordinary transfer and two crossings of [DC271](critic271.md) with $d=M/2$, $8\mid M,s$, $V=s^3$, $n=3V$, $\beta>0$, $R=T/\lambda$, $\lambda=\|T\|$, $Z_j=\operatorname{Tr}R^j$. Sections 1–3 concern the actual unrestricted transfer. Section 4 imposes an event at **every** row and uses the resulting operator's own normalization. No empirical input. The checks caught a provisional coefficient error in (2). The centered third moment is $1/16$ as used below.

## 1. Removing a shared posterior at a heat cost

Write $x=(X,U)$ for the full first crossing after carrying the second row into the first frame. Let $\nu$ be its ordinary circle law, $w=E_\beta$ the opposite display with marginal $p$, and $\nu_w$ the posterior of $x$. For any common positive reference $q_0$ on first displays, let $P_x$ be their law at precision $t$ after first applying an independent simultaneous Haar vertex gauge to $x$. Put $k(x,y)=\int (dP_x/dq_0)(dP_y/dq_0)\,dq_0$. For $0\le t\le\beta$ and every real $h\ge2$,
$$
 I(D_t;E_\beta)\le
 \frac1h\left[\log\frac{Z_d Z_{d-1}}{Z_M}
  +\int\nu(dx)\log\int k(x,y)^h\nu(dy)\right].                 \tag{1}
$$
The inner and outer laws on the right are ordinary. Simply taking independent ordinary circles in the conditional second moment would miss the common posterior.

Indeed let $L,Q$ be the Gaussian half kernel and dual from DC271 §2 and put $l=R^{d-1}L/\sqrt\lambda$. Set $a(x)=\exp[-(S(X)+S(U))/2-\beta|X-U|^2/2]/\lambda$. Against product Haar and Gaussian probability the joint density, its first marginal, and an auxiliary opposite marginal are
$$
 p(x,w)=a(x)l(X,w)l(U,w)/Z_M,\qquad
 \nu(x)=a(x)R^{M-1}(X,U)/Z_M,\qquad q(w)=Q^d(w,w)/Z_d .
$$
This uses $ll^*=R^{M-1}$. Splitting $R^{d-1}$ in half and applying Cauchy gives
$l(X,w)^2\le R^{d-1}(X,X)Q^d(w,w)$. Apply this to one of the two products in $p(x,w)^2$ and integrate the other. With $f(X)=\sqrt{R^{d-1}(X,X)}$ this gives
$$
 \int\frac{p(x,w)^2}{\nu(x)q(w)}\,dx\,d\gamma(w)
 \le \frac{Z_d}{Z_M}\langle f,Rf\rangle\le\frac{Z_d Z_{d-1}}{Z_M}.
$$
Here $f$ is gauge invariant so integrating $a$ is equivalent to applying $R$. Jensen bounds $D(p\Vert q)+\mathbb E_p\log\int(d\nu_w/d\nu)^2d\nu$ by the logarithm of the left side.

The conditional first output is $\int P_x\nu_w(dx)$ by free first gauges. In its divergence to $q_0$, condition on $x$ and use Jensen **inside** the $x$ average, obtaining $\int \nu_w(dx)\log\int k(x,y)\nu_w(dy)$. Hölder in $y$, then interpolation between $L^1$ and $L^2$ on $d\nu_w/d\nu$, charge at most $h^{-1}\log\int(d\nu_w/d\nu)^2d\nu$.
Average over $w$ and use the preceding estimate. Divergence to a common output reference also charges the marginal divergence, proving (1). The proof works for integrable finite terms, in particular the Gaussian mixture reference below.

For $q_0$ with independent radial factors $l_b$ of DC271 §4 at $b=b_*:=\mathbb E|X_e+U_e|^2$, cubic symmetry and circle translation make the reference common to all edges. Put $H_e=\beta|X_e-U_e|^2/2$, $\bar H=\mathbb E H_e$. For sufficiently small $t\ge0$ the integrand satisfies uniformly
$$
 \log k(x,y)\le
 \frac{t^2(1-b_*t/2)}{2\beta^2}
 \sum_e(H_e(x)-\bar H)(H_e(y)-\bar H)+CVt^4.                \tag{2}
$$
For clarity use $r=|z|^2$ in four real dimensions. Spherical moments or expansion of the paired exponential give
$$
 l_b=1+t b F+t^2 b^2 G+O_{L^p(\gamma)}(t^3),\qquad
 F=(r-4)/8,\qquad G=(r^2-12r+24)/192.
$$
This is uniform for $0\le b\le4$ and each fixed $1\le p<\infty$, by the exponential Taylor bound. Since $l_{b_*}\ge e^{-2t}$, expand its reciprocal as $1-t b_* F+O_{L^p}(t^2)$. The chi-square moments give $\mathbb E F^2=1/8$, $\mathbb E F^3=1/16$, $\mathbb E FG=0$. Hence the radial edge factor is
$1+(b-b_*)(c-b_*)t^2(1-b_*t/2)/8+O(t^4)$, where $b,c$ are the two squared signal lengths. It is at least $1/2$ for small $t$ even if the centered product is negative. The remaining angular edge terms are $O(t)$, with zero integral at each free endpoint. Factoring out the radial factors, the connected-set count from DC271 §4 costs at most $CVt^4$ in the logarithm. Use $\log(1+v)\le v$ and $b=4-2H_e/\beta$ to finish. Keeping the cubic coefficient avoids a $Vt^3$ remainder.

For example, replacing $\nu_w$ by $\nu$ at zero cost in the logarithmic argument fails already for one fair bit $X=w$ through an independent binary flip with probability $1/4$. Its output is itself fair so $\int k(x,y)\nu(dy)=1$ for the fair reference, yet its information is positive. The heat loss in (1) is divided by $h$ but the tilt inside the logarithm is multiplied by $h$. No smallness of the latter is inferred.

## 2. Conditional temporal action on any prescribed set

For every $0\le t<\beta$, $0\le u\le\beta$, every pair of display values $z,w$ in their Gaussian likelihood version, every set $F$ of links on the first crossing and $0\le\alpha<1$,
$$
 \mathbb E\left[\exp\left(\frac{\alpha(\beta-t)}2
        \sum_{e\in F}|X_e-U_e|^2\right)\mid D_t=z,E_u=w\right]
                    \le (1-\alpha)^{-2|F|}.                  \tag{3}
$$
Indeed multiplying the first crossing by its likelihood gives up to a constant the kernel
$$
 m_z(X)m_z(U)e^{-(\beta-t)|X-U|^2/2},\qquad
 m_z(X)=e^{-S(X)/2+\sqrt t\,z\cdot X}.
$$
The opposite insertion has precisely this form with $u,w$, hence is positive semidefinite also at $u=\beta$. Joining it on both sides to $T^{d-1}$ gives a positive semidefinite test for the first kernel. Gauge projections can be included on both sides of each insertion since the intervening steps already project. For an ambient Gaussian kernel $e^{-b|X-U|^2/2}$ the Fourier measure is a centered Gaussian with covariance $bI$. Decreasing $b$ by the factor $1-\alpha$ on $4|F|$ real components multiplies this measure by a density bounded by $(1-\alpha)^{-2|F|}$. This gives the same quadratic-form bound on the compact rows, after the two endpoint multipliers and against the positive test. Division by the exact display density proves (3). The same argument applies with a common gauge-invariant row restriction at every time.

At $t=0$ this gives conditional face moments even after the opposite display, without the replication estimate of [CP110 §2](period110.md) or any $\log\beta$ restriction. At $t=\beta,z=0$ the two first endpoints have independent gauge actions since the first kernel factorizes and the complementary arc projects separately. Thus $\mathbb E[|X_e-U_e|^2\mid z,w]=2$. A bound at the original $\beta$ uniform through the endpoint fails. This also precludes an essential supremum version by continuity.

### A conditional-mean version for a common record

Here is a second use of the same heat comparison. Let $\mathcal H=(H_e)_e$, $\rho=(|D_{t,e}|)_e$, $Y=(E_\beta,\rho)$ and $m_e=\mathbb E[H_e\mid Y]$. For $0\le t\le\min(t_0,\beta/2)$ with $t_0>0$ an absolute constant,
$$
 \begin{aligned}
  0\le m_e&\le4,\qquad
  I(\mathcal H;Y)\le \log(Z_d Z_{d-1}/Z_M)+CVt^2/\beta^2,\\
  I(D_t;E_\beta)&\le CVt^4+
        C\frac{t^2}{\beta^2}\sum_e\mathbb E(m_e-\bar H)^2 .
 \end{aligned}                                                       \tag{3a}
$$
The first bound follows by the right derivative at $\alpha=0$ in (3) for a singleton, then conditioning down to $Y$. The common record therefore permits a uniform bound on each predicted action even if the a priori action bound grows with $\beta$. The joint second moment of §1 gives $I(x;E_\beta)\le\log(Z_d Z_{d-1}/Z_M)$ by Jensen and dropping the marginal divergence. Given $x,E_\beta$, the radii have product law depending only on $\mathcal H$. For each edge the radial divergence to the $l_4$ law is at most $Ct^2 H_e^2/\beta^2$ by DC271 §4. Sum, use (3) for the unconditional second moments, and apply the information chain rule.

For the last line, the angular cost given the radii is at most $CVt^4$. Indeed for fixed $x$ the orbit mixture $P_x$ has the same radial law as the independent product with factors $l_{b_e}$, $b_e=4-2H_e/\beta$. The second-moment expansion of DC271 §4 with these edge-specific references gives the bound with **all radial factors one**. This divergence is the mean conditional divergence of the angles to independent uniform directions. The bound passes to the posterior mixture by convexity conditional on the radii, then averaging over those radii and the opposite display.

For the radial information reveal the radii in any fixed order, with the opposite display given. At edge $e$ the predictive radial density relative to the Gaussian radius is $\mathbb E[l_{b_e}\mid E_\beta,\rho_{<e}]$ by conditional independence. Its squared $L^2$ distance to $l_{b_*}$ is bounded using the expansion in §1 by
$$
 Ct^4+C(t/\beta)^2
        |\mathbb E[H_e\mid E_\beta,\rho_{<e}]-\bar H|^2.
$$
The reference is bounded below, so the divergence satisfies the same estimate with a changed constant. Sum and average, then enlarge each conditioning field to $Y$ by conditional Jensen on the squared means. This proves (3a). Replacing $\bar H$ on the right by any common deterministic center only increases the bound. The predicted actions need an estimate in addition to their pointwise bounds.

## 3. Separation of row sets for the full operator

Define the root mean square chord of the spatial $12$ plaquettes
$$
 L_{12}(X)^2=V^{-1}\sum_p(1-\operatorname{Re}X_p),\qquad
 |L_{12}(X)-L_{12}(Y)|\le 2|X-Y|/\sqrt V .
$$
The inequality follows by telescoping four factors and counting an edge at most twice. For gauge-invariant measurable row sets $A,B$ whose images under $L_{12}$ are separated by at least $100/\sqrt\beta$,
$$
 \|1_A T1_B\|\le 2e^{-cV}
     \sqrt{\|1_A T1_A\|\,\|1_B T1_B\|}                        \tag{4}
$$
for an absolute $c>0$. This also holds with $R$. No division by a stationary mass occurs.

More generally let $D\ge0$ be any lower bound for $|(X-U)_F|$ over $X\in A$, $U\in B$, on a fixed subset $F$ of edges. For $0\le\alpha<1$ the factor $2e^{-cV}$ in (4) can be replaced by
$$
 (1-\alpha)^{-2|F|}\exp(-\alpha\beta D^2/2).
$$
To see this, lower the temporal precision on $F$ by a factor $1-\alpha$ to get $T'$, with both spatial halves unchanged. On $A\times B$ kernel positivity and the chord lower bound give $T\le e^{-\alpha\beta D^2/2}T'$ pointwise, including after the temporal gauge integral by invariance of the sets. On the other hand the Fourier comparison in §2 gives $0\preceq T'\preceq(1-\alpha)^{-2|F|}T$ in quadratic-form order on the entire space. For a matrix element between two units first take absolute values pointwise, then use Cauchy in the $T'$ form and apply the quadratic-form comparison to both diagonal terms. This proves the formula. For (4), use all $3V$ edges, $D=50\sqrt{V/\beta}$, and $\alpha=1/2$. The resulting coefficient $\exp[(6\log 2-625)V]$ even permits dropping the factor two.

The same change on all $j$ steps gives
$$
 \|1_A R^j1_B\|\le (1-\alpha)^{-2j|F|}
                 \exp(-\alpha\beta D^2/(2j))\qquad(j\ge1).
$$
Indeed carry the entire path into a common temporal frame, where the sum of the squared step chords is at least $D^2/j$. Bound the remaining kernel by $(T')^j$ and use the operator norm comparison before dividing by $\lambda^j$. This loses effectiveness once $\beta D^2$ is small compared with $j^2|F|$. In particular it does not reach physical times on the logarithmic trajectory.

## 4. A moving precision window with no extra bit in the output

Take $M/m\to A_0\in(0,\infty)$, $s=2M$, $8\mid M$, $m\to\infty$ and $\beta\asymp\log m$ as in the order of [UV235 §1](outside235.md). There exist gauge-invariant, spatially translation-invariant row restrictions $C_m$ of strictly positive Haar measure such that, writing $T_C=1_{C_m}T1_{C_m}$, $R_C=T_C/\|T_C\|$ and using its actual period-$M$ circle and displays,
$$
 \operatorname{Tr}R_C^M\to2,\qquad
 \frac12\int_a^b\int_a^b
 \mathbb E_C\|\operatorname{Cov}_C(X+U,Y+W\mid D_t,E_u)\|_{\rm HS}^2\,dt\,du
          \longrightarrow\log 2,\qquad
 a=\sqrt{\beta/V},\quad b=m^{-1/2}.                            \tag{5}
$$
The integral on the remainder of $[0,\beta]^2$ tends to zero. Every fixed window bounded away from either zero axis therefore misses the contribution. No independent label is appended to either display. This is a control against localization from the comparison and moment estimates alone. The restriction is nonlocal on each slice and repeated at all times.

Choose a flat constant row $x_0$ and another constant row $x_1$ with links $\mathbf i,\exp(\theta\mathbf j),1$ in the three directions. Set $K=2^{14}$ and $2\sin^2\theta=K/\beta$, possible eventually. All its $12$ commutators have real part $1-K/\beta$ and other positive spatial faces are flat. Their two orbits have $L_{12}$ values $0,128/\sqrt\beta$. Take sufficiently small invariant open tubes around each to ensure the separation in (4), $|L_{12}^2-iK/\beta|\le1/\beta$ in tube $i=0,1$, and
$$
 \left|\frac{T(X,U)}{T(x_i,x_j)}-1\right|\le e^{-V}
 \quad(X,U\text{ in tubes }i,j).
$$
This is possible at each cutoff by continuity, strict positivity and separate gauge invariance. Choose measurable invariant subsets $C_i$ in the tubes with Haar volumes $v_i>0$ satisfying $v_0 T(x_0,x_0)=v_1 T(x_1,x_1)=:\kappa$. Indeed Euclidean distance tubes about the orbits are translation invariant. Within each tube the variable $L_{12}^2$ has atomless distribution as a nonconstant real analytic function under product Haar. Alternatively, conditioning on all links but one direction-one link, its dependence is affine on the quaternion with nonzero linear part almost surely. The two staples cannot cancel except on a null set by varying one link exclusive to a single staple. Thus cuts of this variable give any smaller volume. Set $C_m=C_0\cup C_1$.

On division by $\kappa$, the constant rectangular kernel approximation to $T_C$ acts on the normalized indicators as
$$
 \begin{pmatrix}1&\eta\\ \eta&1\end{pmatrix},\qquad
 \eta=\frac{T(x_0,x_1)}{\sqrt{T(x_0,x_0)T(x_1,x_1)}}\in[0,1].
$$
It vanishes on their orthogonal complement. The ratio bound follows from the pointwise positive Gram kernel. The Hilbert–Schmidt error is at most $2e^{-V}$. Equation (4) evaluated on the two indicators gives $\eta\le C e^{-cV}$. Hence the first two normalized eigenvalues are $1$ and $1-O(e^{-c'V})$, and the sum of squares of the rest is $O(e^{-2V})$ by the rank-two approximation. Both $\operatorname{Tr}R_C^M$ and $\operatorname{Tr}R_C^d$ tend to two. For a specified label sequence around the circle, integration gives its constant-kernel weight within factors $(1\pm e^{-V})^M$. In the constant-kernel model the constant sequences have equal weights, and the changing sequences have total relative weight tending to zero since $(1+\eta)^M+(1-\eta)^M\to2$. Thus the circle lies with probability $1-o(1)$ in one common asymptotically fair class. Correlations among links within each class remain unrestricted.

To read the class at $b$, form $V^{-1}\sum_p(1-\operatorname{Re}\prod_{e\in p}(D_{b,e}/(2\sqrt b)))$, with **each** of the four factors scaled by $1/(2\sqrt b)$ and quaternion conjugates on reversed edges. Given $X,U$, its expectation uses the componentwise midpoint $(X+U)/2$ by independence of noise on distinct links. Its conditional variance is $O(1/(V b^4))$ since the second moment per face is $O(b^{-4})$ for $b\le1$ and only boundedly many faces share an edge. The conditional mean differs from $[L_{12}(X)^2+L_{12}(U)^2]/2$ by at most $V^{-1}\sum_e|X_e-U_e|^2$. Indeed on each face interpolate the four links linearly. The absolute second derivative of the real product is bounded by $(\sum_{e\in p}|X_e-U_e|)^2$. The midpoint error is at most one eighth of this bound, and each edge enters at most twice. By (3) at $t=u=0$ the discrepancy is at most $128/\beta$ except with exponentially small probability. The threshold $K/(2\beta)$ now decodes correctly in both displays with probability $1-o(1)$ since $\beta^2/(Vb^4)\to0$. The binary decoded outputs converge to the common fair pair. Data processing gives $I_C(D_b;E_b)\ge\log2-o(1)$.

For the restriction use $1_{C_m}L$ in DC271 §2. Its square still gives the restricted transfer, so $I_C(D_\beta;E_\beta)\le 2\log\operatorname{Tr}R_C^d-\log\operatorname{Tr}R_C^M\to\log2$. The first strips cost $O(Va^2/\beta^2+Va^4)=o(1)$ by the free gauges, DC271 §4 and (3), which supplies the required second action moment. The nonnegative mixed derivative of DC271 §3 proves (5). In particular even $m[-\log r_1(R_C)]\to0$. The transfer restricted to **one** tube gives instead both traces tending to one by the rank-one estimate, and the entire mixed integral tends to zero. No estimate here compares $\|T_C\|$ from below to $\|T\|$.

## 5. Inputs and decision

The [saved OpenAI](reading-openai.md) and [separate Alpöge](reading-alpoge.md) records and [source locations](sources266.md#2-what-transferred-from-the-two-source-lines) distinguish a common label from separately refreshed labels. In particular the OpenAI Euclidean introduction 51–108 compares these costs, and Arithmetic 2030–2148 charges all repeated probes to the same budget. In (1) the replicas share the **same** opposite display until the change of measure is paid. In (5) all spatial probes see the same class, while the independent noises enter only the conditional variance. Levent Alpöge’s [November outline p. 4](https://alpo.ge/remark.pdf#page=4), items 8–10, 12, 14–16, motivates testing the cost of the common period. In the separate December record the integrated taper M40988 and displaced test M29208 charge the selected range. The nonnegative measure here is the Gaussian mixed derivative, compared with Miquel Payaró and Daniel Palomar, [Theorem 5 (69), proof (70)–(86)](https://arxiv.org/pdf/0903.1945#page=11), and proved for these displays in DC271 §3. No arithmetic result, archive replay or analogy supplies an inequality in this proof.

Compared [CC241 §2](critic241.md), [HL268](hell268.md), [KL269](stationary269.md), DC271 and [AB271](band271.md). Targeted default-branch searches for Gaussian display, posterior precision, Gaussian crossing, residual precision, Gaussian Loewner and Wilson heat posterior found no corresponding result. An open-PR search for Wilson posterior returned [#10114](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10114) on inherited-history return. Its scoped check concerns a chart at a terminal identity. No matching heat bound was identified there or in the targeted Gaussian Hessian and gauge-observation literature search.

**Decision.** Test (2) under the ordinary two-circle laws in (1) with the actual $h$-fold tilt and its heat loss. Alternatively estimate the conditional means of (3a) with that single information budget. The gauge and moment estimates alone cannot move the lower precision endpoint to a fixed value. Equation (4) bounds off-diagonal amplitudes and provides no upper on the number of coherent diagonal blocks near the unrestricted Perron value. Neither the unrestricted heat bound, the interacting total match, vacuum uniqueness nor a physical edge is proved.
