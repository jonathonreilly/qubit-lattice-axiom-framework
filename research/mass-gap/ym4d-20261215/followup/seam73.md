# TS73. Two ends of the infinite transfer and the cost of a spatial cut

19 December 2026 UTC. OpenAI Codex, owner-specified identifier GPT-6.3-Astra/max gap-20261215-mini63. Input 6b46a63e4. Working proof using ordinary reflection (708), its plane chain, and the single-end rule (742) of the [two-slab draft][two]. For limiting statements use also (721)–(722), (737), (747)–(748). All are inputs pending verification. Here and throughout this note the bare coupling is fixed and finite.

## 1. Statements

Use the notation of [EA73](amplitude73.md). In particular $P$ is normalized on the periodic spatial cube but the probabilities below are on the original infinite lattice. Write $A=L^2$, $V=L^3$, $f_b(x)=\sqrt{\pi_b(x)}$, $x=X_{0,D}$, $y=X_{j,D}$, and $q_j$ for the two-record Haar density. Write $\mathcal A_j^+$ for the whole closed future including the tangential plane at $j$. For $L\ge4$ and every positive integer $j$,
$$
 \boxed{\quad
    q_j(x,y)\le e^{c_\beta jA}\sqrt{\pi(x)\pi(y)}\,P^j(x,y).
 \quad}                                                         \tag{1}
$$
There is no exceptional event as in (741). For any finite orthonormal family of functions $F_i$ of the cube under $\pi$ and $n\ge2$,
$$
 \sum_i \mathbb E\Big|\mathbb E[F_i(x)\mid\mathcal A_j^+]\Big|^2
             \le e^{c_\beta j A+G_{2j}},\qquad
 \sum_i \mathbb E[\overline{F_i(x)}F_i(X_{n,D})]
             \le e^{c_\beta n A+G_n}.                            \tag{2}
$$
Constants denoted $c_\beta$ may increase between bounds. For uniformity in the entire initial exterior $b$ we obtain instead, for $1\le j\le L$,
$$
 \boxed{\quad
 \pi_b(x)\le \exp\{c_\beta jA[1+\log(L/j)]\}\,P^{2j}(x,x).
 \quad}                                                         \tag{3}
$$
This improves the $V\sqrt{j/L}$ in (751) and EA73 for $j=o(L)$. It includes an estimate on the unequal endpoint vector in (755). Finally for **each** fixed $0<q<1$,
$$
 \boxed{\quad S_q(\rho_D)\le G_{2j}+c_{\beta,q} jA .\quad}       \tag{4}
$$
This uses the original exterior law. The constant need not be bounded as $q\downarrow0$. With an arbitrary absolutely continuous exterior reweighting we prove (4) with the extra factor $1+\log(L/j)$ on the error for $1\le j\le L$. For example $q=1/2$ estimates twice the logarithm of the trace norm in EA73 (1).

## 2. Remove the two endpoint amplitudes

The common full-plane law is $f_b(x)^2 dx\,\mu(db)$. Conjugate the stationary one-step conditional expectation operator by multiplication by $f_b(x)$, a unitary identification with $L^2(dx\,\mu(db))$. Denote the new contraction by $T$. It preserves nonnegativity and fixes $f(x,b)=f_b(x)$. Its bilinear form uses the joint law of two successive full planes **divided** by $f_b(x)f_c(y)$, where $c$ is the exterior on the second plane. The reciprocal factors are bounded for this fixed $D,\beta$ by the finite Gibbs rule. The pair of exterior records need not have a density against $\mu\otimes\mu$.

Retain also the time links of this step, with $u$ the ones based in $D$. Denote all the other data of this step by $\theta$ apart from $x,y,u$, so $\theta$ includes $b,c$ and the exterior time links. **In the divided measure**, condition on $\theta$. Given $y,u$, the $x$ rule is (742) because the other divisor is fixed. This rule depends on the upper field only through the retained step, so projection to the step is legitimate. By reversing time the $y$ rule given $x,u$ is the same at the other end. The rule for $u$ given $x,y$ is the ordinary Gibbs rule. All three are strictly positive with bounds at fixed sizes. They determine the conditional joint law by taking the ratio with the proposed density, which must be independent of each group separately and hence constant almost everywhere. Existence of a positive joint density follows also by successively averaging each of the bounded positive conditionals.

The divided step measure therefore has the exact form
$$
       e^{U(x,u,y,\theta)}\,dW_1^D(x,u,y)\,dM_*(\theta).          \tag{5}
$$
Here $dW_1^D$ is the periodic step with half weights at both ends, divided by its Perron value, with all three Haar measures. Its $(x,y)$ projection has kernel $P$. The log correction $U$ contains just the differences of plaquettes touching the seams and satisfies $|U|\le B=c_\beta A$. Absorb all terms independent of $x,u,y$ into the measure on $\theta$. As in EA73 (2), one divides the exterior marginal of the **divided** measure by the integral of the retained weight, positive and uniformly bounded away from zero at fixed sizes. Thus $M_*$ is a finite positive measure.

Write $M$ for the $(b,c)$ image of $M_*$, viewed as a positive kernel relative to $\mu$ at the starting argument. Both marginals are absolutely continuous relative to $\mu$. The following bound is independent of any lower bound for exterior probabilities:
$$
            \|M\|_{2\to2}\le e^B,\qquad
     e^{-B}P\otimes M\ \le T\le\ e^B P\otimes M .               \tag{6}
$$
The comparisons are on nonnegative functions, with no quadratic-form order intended. Indeed apply (5) first to products of the unit positive Perron vector of $P$ with nonnegative functions of $b,c$. The lower bound gives $e^{-B}$ times their $M$ pairing. The upper bound by the product of their norms follows from the contraction $T$. This proves boundedness for arbitrary functions by absolute values. The two kernel comparisons follow from (5). Disintegrating $M$ in its first variable with the marginal density included now defines its action almost everywhere. A useful check is that $1=\|T\|\le e^B\|M\|$, since $Tf=f$.

## 3. The ordinary marginal and the full future

Iterate (6) on nonnegative functions. The two-plane form at separation $j$ uses $T^j$ by (708). Multiplying the endpoints back by $f$ gives the density upper
$$
      q_j(x,y)\le e^{jB} P^j(x,y)
                    \langle f_\cdot(x), M^j f_\cdot(y)\rangle_{L^2(\mu)} .
$$
The two norms are $\sqrt{\pi(x)}$ and $\sqrt{\pi(y)}$. This proves (1) with $2jB$ in the exponent, first almost everywhere and then everywhere by continuity of the finite densities from the Gibbs rule. Compress the full-plane operator at $n$ to functions on the cube. The compressed operator is positive semidefinite by the positivity in (710). It has continuous kernel $q_n(x,y)/[\pi(x)\pi(y)]$ for $\pi\,dx$. Its trace is the integral of $q_n(x,x)/\pi(x)$, using increasing finite partitions of vanishing diameter as in (741). Apply (1) and $\int P^n(x,x)\,dx=\operatorname{Tr}P^n$ for $n\ge2$. This gives the second inequality in (2). The first is its $n=2j$ case by conditional independence at $j$, stationarity and self-adjointness on the full plane.

In particular, for the joint law $Q$ of $x$ and the **entire** future $\mathcal A_j^+$, with $R$ the product of its marginals, one has
$$
 V J_\eta(j)+V e_L-c_\beta jA
   \le I(x;X_{j,D})\le D(Q\|R)
   \le \log\int(dQ/dR)^2\,dR\le G_{2j}+c_\beta jA               \tag{7}
$$
for $j\ge2$. Here $e_L=H(X_{0,D})/V-h_3(X)\ge0$ and the lower bound is exactly (747). The finite Gibbs rule gives a bounded conditional density at fixed $L$. Parseval on a complete orthonormal basis in (2) yields the squared-density integral, and Jensen under $Q$ proves the preceding comparison. For $j\to\infty$, $j=o(L)$ all the information and divergence terms divided by $V$ tend to $a_\infty$ in a maximizing state by (722), (747)–(748). Even $\log(dQ/dR)/V$ converges to $a_\infty$ in $L^1(Q)$ in that case. Apply the positive-tail estimate of EA73 to this log with upper center $\log\int(dQ/dR)^2dR$.

## 4. Keep a specified exterior

For integers $r\ge0$ use
$$
        h_r(x,b)=(I\otimes M^r)f(x,b),\qquad
        H_r(b)=\|h_r(\cdot,b)\|_{L^2(dx)} .
$$
Thus $H_0=1$. All comparisons below hold on common full-measure sets. From $T^j f=f$ and (6), applying $M^r$ also to the exterior,
$$
        e^{-jB}P^j h_{r+j}\le h_r\le e^{jB}P^j h_{r+j}.         \tag{8}
$$
Also $e^{-c_\beta V}\le f_b(x)\le e^{c_\beta V}$ by the finite Gibbs rule. Pair the lower bound at $r=0$ with the unit positive Perron vector $\phi$ of $P$. Since $\langle\phi,f_c\rangle\ge e^{-c_\beta V}$ by the one-step bounds, this gives $M^j1(b)\le e^{jB+c_\beta V}$. Consequently $H_j(b)\le e^{jB+c_\beta V}$ by the triangle inequality and $H_0=1$.

The gain is to **double the distance** before using that last rough bound. By (8) and ordinary Cauchy–Schwarz for the self-adjoint spatial-cube transfer,
$$
 H_j^2\le e^{2jB}\|P^j h_{2j}\|_2^2
    \le e^{2jB} H_{2j}\|P^{2j}h_{2j}\|_2
    \le e^{4jB}H_{2j}.
$$
After $m$ doublings this gives
$$
            \log H_j\le 2mjB+2^{-m}\log H_{2^m j}
                       \le (2m+1)jB+c_\beta 2^{-m} V .
$$
Take $m=\lceil\log_2(L/j)\rceil$ when $1\le j\le L$. This is the asserted uniform log cost. Given $b$, the two-end density is bounded by $e^{jB} f_b(x)P^j(x,y) h_j(y,b)$ by the same comparison as in §3. This supplies the bound on the second vector in (755). Taking the $x$ marginal or using (8) at zero gives $f_b(x)\le e^{jB} P^{2j}(x,x)^{1/2} H_j(b)$, proving (3). No bound on all column norms was deduced from a bound on their mean.

## 5. Every positive order below one

Split $e^U$ in (5) into products of a function of $(x,u,y)$ and a function of $\theta$ as in EA73 (3). In fact for every fixed $\delta>0$ the expansion has both factors bounded by one in modulus and coefficient list satisfying $\sum |d_i|^\delta\le e^{c_{\beta,\delta} A}$. To check this, first separate $U$ into $O(A)$ products using matrix entries, each coefficient of modulus at most $c_\beta$. Expand the exponential of **each** product separately. Each list of absolute powers sums to at most $\sum_{n\ge0}(c_\beta^n/n!)^\delta$. Multiply the bounds. This avoids a factorial loss from counting ordered versions of the same terms.

Multiply the expansions for $j$ steps. Thus
$$
      T^j=\sum_i d_i A_i\otimes B_i,\qquad
      |A_i|\le P^j,\qquad |B_i g|\le M^j|g|,\qquad
      \sum |d_i|^\delta\le e^{c_{\beta,\delta}jA}.                \tag{9}
$$
Here $A_i$ is bounded in absolute kernel value. $B_i$ is obtained by inserting the exterior multipliers in (5) before projecting and composing. Absolute operator norm convergence follows from (6) and the $\delta=1$ bound. In particular $\|A_i\|_2\le e^{G_{2j}/2}$ in Hilbert–Schmidt norm.

Fix a positive integer $k$. Apply (9) $k$ times to $f$, still obtaining $f$. Regard $f$ as the kernel $C$ of EA73. Each term, apart from its coefficient $d$, is a product of $k$ of the operators $A_i$ and one last kernel obtained by applying the $k$ exterior operators to $f$ in its exterior argument. The absolute value of that kernel is bounded by $h_{kj}$. Its Hilbert–Schmidt norm is at most $e^{kjB}$ by (6). This norm uses the true exterior law. For an arbitrary exterior reweighting use $\mathop{\rm ess\,sup}_b H_{kj}(b)$ instead, bounded by $\exp\{c_{\beta,k}jA[1+\log(L/j)]\}$ by §4, using the rough bound if $kj>L$. Equality of the kernel expansion persists on reweighting because (9) applied to $f$ is absolutely dominated pointwise by the coefficient sum times $(P^{kj}\otimes M^{kj})f$.

For completeness consider singular values in decreasing order, with zeros appended, and put $p=2/(k+1)$. If $D_1,\ldots,D_{k+1}$ are the displayed factors, the singular value of the product at index $(k+1)(l-1)+1$ is at most $\prod_a s_l(D_a)$. Restrict the input to the subspace where the vector entering each factor is orthogonal to its first $l-1$ right singular vectors. This costs at most $(k+1)(l-1)$ dimensions. Grouping indices in blocks of $k+1$ and using ordinary Hölder gives
$$
        \sum_l s_l(D_1\cdots D_{k+1})^p
                  \le (k+1)\prod_a\|D_a\|_2^p .
$$
To sum over terms including their coefficients, let $Z=\sum_d |d|^{1/2}$ over the nonzero multi-indices with multiplicity and $w_d=|d|^{1/2}/Z$. At threshold $t>0$ the number of singular values of the sum strictly exceeding $t$ is at most the sum of the counts for the terms at thresholds $t w_d$. Approximate each term by that rank with operator error at most $t w_d$ and add, using absolute convergence. Integrate the counts against $p t^{p-1}dt$. This costs the factor $Z^p\sum_d |d|^{p/2}$ in the bound, at most $\exp(c_{\beta,k}jA)$ by (9).

Consequently with the original law
$$
   \log\operatorname{Tr}\rho_D^{1/(k+1)}
       =\log\sum_l s_l(C)^p
       \le \frac{k}{k+1}G_{2j}+c_{\beta,k}jA .
$$
Divide by $k/(k+1)$, choose $1/(k+1)\le q$ and use entropy monotonicity. The identical argument with the changed last norm gives the stated reweighting version. This proves (4). By EA73 (6) and (737), every fixed $0<q\le1$ now has entropy per site tending to $a_\infty$ in every maximizing state. For each fixed $q<1$, (4) also gives an exponentially small spectral tail above any fixed larger self-information density in these limits, by Markov's inequality for $\lambda^{q-1}$ under sampling with weights $\lambda$.

## 6. Limitation

Neither the exterior kernel norm nor the spatial seam estimate replaces $G_{2j}$ by its decrease. In particular (7) allows a positive value for all its limiting terms. Sending $q$ to zero with $L$ would also require control of the constants in (9). These estimates provide no positive lower bound on the decay exponent in (750) or the physical mass.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/6fb75b7de63015f03d20abf38f9ea84b0e1c0829/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
