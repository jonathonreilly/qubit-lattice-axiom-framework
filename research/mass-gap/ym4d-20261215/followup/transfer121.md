# TM121. Two bridge samples and the likelihood of the initial Wilson row

20–21 December 2026 UTC. OpenAI, same-lineage working argument. The physical decrease, interacting match and independent verification remain open. The sources in §5 suggest comparisons of methods. No number theory or empirical premise is used.

## 1. A single shift on the original measure

Use [round 120 §1](sources120-slow.md)'s four-dimensional isotropic pure SU(2) Wilson circle. Probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$, both magnetic halves, all time links, division by the actual Perron value. Write $K_j$ for the kernel, $Z_j$ for the trace and $G_j=\log Z_j$. Use either ordinary or neutral kernels and path laws throughout. In the latter case retain the independent center flips in the reference at each crossing and include them in the transport before weighting. Keep $s\ge4$, $V=s^3$, even $d\ge2$, $4d\mid L$, $L\ge32d$.

For comparison with [IR121](initial121.md), the initial skeleton here has index **one** instead of zero, $J_i$ below is its geometric cost $B_{i-1}$ and $D_i$ here is its Rényi divergence $D_{q,i-1}$. Use IR121 (1) at $u\le1/3$ for a tighter initial charge.

Observe $Y=X_0$ of the initial path, with marginal $\mu(y)=K_L(y,y)/Z_L$. Let $R_1$ be its skeleton at odd multiples of $d$. Draw $R_2$ at even multiples given $R_1$, then $R_3$ at odd multiples given $R_2$, and continue. Each draw uses independent bridges between retained rows. No observations of $Y$ are fixed during these updates. Write $\pi_i$ for the actual marginal of $R_i$ and
$$
 r_i(y,R_i)=\frac{dP(Y,R_i)}{d(\mu\otimes\pi_i)},\qquad
 q=1+u,\quad 0<u\le1/2,\qquad M_i=E_{\mu\otimes\pi_i}r_i^q,\quad D_i=u^{-1}\log M_i.
$$
All adjoints and expectations in a step use the stationary two-skeleton law with $y$ sampled **independently** from $\mu$, unless a tilt is specified. Thus $r_{i+1}=E[r_i\mid y,R_{i+1}]$.

For the **first pair**, put
$$
 Q_{ab}(v)=\frac{K_d(a,v)K_d(v,b)}{K_{2d}(a,b)},\qquad
 W_y(v,w)=Q_{vw}(y)/\mu(y).
$$
In $R_2$ denote the rows at $-2d,0,2d$ by $a,z,b$. They have density
$$
 \lambda(a,z,b)=K_{2d}(a,z)K_{2d}(z,b)K_{L-4d}(b,a)/Z_L.
$$
Given them, take $(v,w),(v',w')$ independently from $Q_{az}\otimes Q_{zb}$. Then $Z=W_y(v,w)$ has law $r_1(y,R_1)$ under the product reference and $Z'=W_y(v',w')$ is its conditional copy. In particular
$$
 r_2(y,R_2)=\iint Q_{az}(v)Q_{zb}(w)W_y(v,w)\,dv\,dw.             \tag{1}
$$
The initial row $y$ and new central row $z$ are distinct integration variables. In a later step take $Z,Z'$ by evaluating $r_i$ on two conditionally independent old skeletons given $y,R_{i+1}$. Using the same old skeleton twice instead would return $M_i$ in both tests below.

For every positive even $n$ with $nd<L/2$,
$$
                 G_L\le D_n\le D_1\le 2G_d-G_L.                   \tag{2}
$$
For the first inequality take the row at $L/2$ in $R_n$. Its joint law with $Y$ is unchanged. Indeed in propagating any bounded test of the final row back through the draws, only bridges touching its current support need be updated. Each adds at most $d$ to the support on the skeleton. Each partial conditional average preserves the original circle integral against any bounded function of $Y$ since it leaves $Y$ fixed. Thus their joint law is the original antipodal law. Its affinity with the product of marginals is $Z_L^{-1/2}\langle\sqrt\mu,K_{L/2}\sqrt\mu\rangle\le Z_L^{-1/2}$. Apply Jensen to the negative half-power of its likelihood under the joint law, then use information monotonicity under projection and Jensen at power $u$. Conditional averaging decreases $M_i$.

For the last inequality the initial likelihood only uses $v,w=X_{-d},X_d$. As in round 120 set $J(y)=K_d(y,y)$ and $h=\sqrt J$. The joint density $p(y,v,w)$ is at most $J(y)h(v)h(w)K_{L-2d}(v,w)/Z_L$ by Cauchy on the half-length kernels. This product has mass $B\le Z_d^2/Z_L$. Write the majorant $B\nu_1\nu_2$ with probability factors and let $p_1,p_2$ be the actual marginals. At the endpoint $u=1/2$,
$$
 \int p\sqrt{p/(p_1p_2)}\le \sqrt B\ E_p\sqrt{(\nu_1/p_1)(\nu_2/p_2)}\le\sqrt B
$$
by Cauchy. Jensen gives the smaller $u$ as well. The comparison uses no lower bound on $\mu$ uniform in the cutoff.

## 2. One integrated collision

Take
$$
 H_i=E\min(Z,Z')^q,\qquad J_i=E(ZZ')^{q/2}.
$$
Then
$$
 \boxed{\quad D_{i+1}\le (1-u)D_i+
 \min\left\{\log J_i,\ \log H_i-\log 2-u^{-1}\log(1-u)\right\}.\quad}    \tag{3}
$$
In the geometric term, condition on $y,R_{i+1}$. Hölder between powers $q/2$ and $q$ gives
$(EZ)^q\le(EZ^q)^{1-u}((EZ^{q/2})^2)^u$ in this conditional law. Integrate and apply Hölder again.

For the minimum, still condition and put $m=EZ$, $h=E\min(Z,Z')^q$, $M=EZ^q$, $s(t)=P(Z>t)$. Thus $M=q\int_0^\infty t^u s(t)dt$ and $h=q\int_0^\infty t^u s(t)^2dt$. For any $T>0$,
$$
 m\le \frac{M}{q T^u}+\int_0^T s(t)(1-(t/T)^u)dt
 \le \frac{M}{qT^u}+\left(\frac{2u^2 h T^{1-u}}{q^2(1-u)}\right)^{1/2}.
$$
The second step is weighted Cauchy with weight $t^u$. Take $T^q=2M^2/((1-u)h)$. This gives $m^q\le 2^{-u}(1-u)^{-1}M^{1-u}h^u$. Integrate by Hölder. The argument after (2) works for all $0<u<1$ for which the indicated moments exist.

For $t\ge0$ let $p_t=P(Z>t)$ and $\chi_t=P(Z>t,Z'>t)$ in the product reference. A sufficient test at the matching exponent, imposed only for $t\ge1$, is
$$
               \chi_t\le e^{A_i}t^{-u}p_t,\qquad A_i\ge0.
$$
Indeed $H_i=q\int t^u\chi_tdt\le q e^{A_i}$, using $t^u\chi_t\le p_t$ below one and $\int p_tdt=1$. It suffices to bound this one integral. Even a bound with $p_t$ replaced on the right by the conditional probability $p_t(y)$ and $t^{-u}$ replaced by $p_t(y)^u$, averaged together over $y$, implies this test since $p_t(y)\le1/t$. Convexity in $y$ alone goes in the wrong direction for a $p_t^{1+u}$ conclusion.

For $d=m$, $s=m^{12}$, $S=s/m$, $L/m\sim C\log S$, take $n$ the largest even integer strictly below $L/(2d)$. Then $(1-u)^{n-1}D_1=o(1)$ for large enough fixed $C$ at polynomial coupling by (2) and [RC113](robust113.md). For any $0<\delta<3$, a bound $\sum_{i<n}(1-u)^{n-1-i}A_i\le S^{\delta+o(1)}$ would give $G_L\le S^{\delta+o(1)}$. For the vanishing version use $\log J_i\le A_i$ with discounted sum $o(1)$. The fixed additive loss when using only $H_i\le q e^{A_i}$ with nonnegative $A_i$ is too large for the strict late margin. These are open inputs, with the matching and allowed exponents subject to [NZ119](neutral119.md) or [AP118](packing118.md).

## 3. What must differ in the first two bridges

For any one shift let $P^*$ be the probability tilted by $Z^q/M_i$ on $y,R_{i+1}$ and one old skeleton drawn backwards. Given $y,R_{i+1}$ let $p$ be the conditional law of the old variables under this tilt and $\nu$ their original conditional law. Then
$$
 \frac{J_i}{M_i}=E_{P^*(y,R_{i+1})}\operatorname{Aff}(p,\nu)^2.
$$
This follows by writing the conditional tilt $Z^q/E[Z^q\mid y,R_{i+1}]$. Complete $\nu$ by the actual bridge interiors if desired, with the same tilt function. At the first step (1) gives $\nu=Q_{az}\otimes Q_{zb}$ on the two old rows. In particular the two factors of the tilted conditional density, in order, are proportional to
$$
 Q_{az}(v)\int Q_{zb}(w) W_y(v,w)^q dw,\qquad
 Q_{zb}(w) W_y(v,w)^q
$$
with separate normalizations over $v$ and $w$ respectively. Factoring the tilted rows as independent loses the integral in the first factor.

Reveal the old variables in any finite order. Let $a_j$ be the affinity of the two next conditional laws at their same realized prefix. In particular a step can be one entire row, or a binary test followed later by further readings. With $B=-\sum_j\log a_j$, for every $b\ge0$,
$$
                \frac{J_i}{M_i}\le
                \big(e^{-b}+\sqrt{P^*(B<b)}\big)^2.                \tag{4}
$$
At fixed $y,R_{i+1}$ the product of the geometric means of the successive conditional densities divided by their respective $a_j$ is a probability density by iterated integration. On $B\ge b$ the affinity integral therefore costs at most $e^{-b}$. On the complement Cauchy bounds it by $\sqrt{p(B<b)}$. If observations are incomplete, marginalizing increases affinity by Cauchy. Take the second norm over the actual tilted outer variables. One can lower bound each $-\log a_j$ by half the squared difference of the probabilities of a chosen event, using total variation at most $\sqrt{1-a_j^2}$.

For example when $D_i$ is large, $b=cD_i$ and $P^*(B<b)\le e^{-2cD_i}$ would give $D_{i+1}\le (1-2c)D_i+\log4$. This asks for accumulated distinguishability along the realized tilt, with a lower tail estimate. A mean lower bound by itself does not give (4)'s needed tail. No such estimate on the calibrated Wilson sequence is proved here.

## 4. The price of repeated samples

For $k$ independent copies of the **whole** experiment let $H_{i,k}=E\min(\prod Z_j,\prod Z_j')^q$. At fixed cutoff,
$$
 J_i^k e^{-q\sqrt{k\sigma^2}/2}\le H_{i,k}\le J_i^k.             \tag{5}
$$
Tilt a pair by $(ZZ')^{q/2}/J_i$. Under this law $\log(Z/Z')$ is centered by symmetry and has variance $\sigma^2$. The ratio in (5) is the tilted expectation of the exponential of $-q/2$ times the absolute sum of these logarithms. Jensen and Cauchy give the claim. Thus applying the minimum test to independent tensor powers and passing to the limit recovers exactly the geometric price. The two powers of the entire product need their own conditional samples. Neither repetition of a stored row nor using $H_i^k$ in place of $H_{i,k}$ is justified.

Here is a crude finite cost. In the law conditional on the two bounding rows of $Y$, relative to its normalized one-row magnetic weight, the density lies in $[e^{-12\beta V},e^{12\beta V}]$. Remove the $6V$ mixed faces incident on the row. For fixed remaining fields their factor lies between $e^{-12\beta V}$ and one. Integrate and normalize. The same comparison holds for its marginal. Hence $e^{-24\beta V}\le Z\le e^{24\beta V}$ for every step by conditional averaging. In particular $\sigma\le48\beta V$ here. With exact likelihood evaluation, a copy of the pair uses a circle for $y$, a fresh circle for $R_{i+1}$ and two independent conditional draws of the old skeleton. One can retain one old skeleton from the second circle. The absolute-error $a$, failure-probability $z$ cost by Chebyshev for either single moment is at most $\lceil e^{48q\beta V}/(za^2)\rceil$ independent copies. Each exact path draw by direct rejection costs at most $e^{12\beta LV}$ proposals in expectation. These are deliberately conservative.

Exact likelihoods are additional work. For (1), both numerator and denominator of $Q_{vw}(y)/\mu(y)$ may be evaluated as products and ratios of four raw partition integrals, on the open $2d$ bridge with and without the center pin, and on the circle with and without the same pin. Include each face once with the prescribed end halves. Each integral under product reference is in $[e^{-12\beta LV},1]$. For $0<\eta\le1/2$, $N$ independent samples of each reference integrand give relative error at most $\eta$ on all four except with probability at most $4e^{24\beta LV}/(N\eta^2)$, by Chebyshev. The resulting log likelihood error is at most $8\eta$. For later steps $r_i$ is the mean of this first likelihood after $i-1$ backward shifts. With exact first likelihoods its empirical mean has squared relative error in expectation at most $e^{96\beta V}/N$ on $N$ independent histories. To combine errors, bound each first likelihood multiplicatively on the successful event and use the union bound over all evaluations. This gives a finite procedure without claiming efficiency.

For a zero-deleted massless gas [GA30](activation30.md) gives $G_L\gtrsim(S/\log S)^3$ with polynomial short log heat, precluding the stated subcubic discounted estimate at sufficiently large $C$. A binary reset with physical rate $S^{-2}$ gives $G_L\to\log2$ even at arbitrarily small stationary mass. It does not violate a positive-power early allowance by itself. It precludes vanishing geometric estimates at the long length in (2) when the initial contribution vanishes.

[Finite controls](transfer121.py) enumerate the two bridges of an asymmetric binary transfer. They compare the direct moments with (1), check the bounds (2)–(5) and distinguish a repeated sample from a conditional copy. They test no Wilson integral.

## 5. Source comparisons

I used [the saved OpenAI reading](reading-openai.md) and [HB120 §5](tensor120.md), then inspected the following passages of the original LaTeX on the same revision through GitHub. These are targeted readings, with no audit of the manuscripts.

* [Euclidean geometry, width.tex 215–247, 296–325](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L215-L325). A sum over routing choices keeps the tags exposed. The pruning estimate pays for all selectors before using a common installation of slots for the surviving terms. In (1) the shared variables must remain exposed until integrating the conditional product. An original and copied field still have two separate integration variables.
* [Arithmetic tensor geometry, main.tex 3449–3547](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3449-L3547). Centering makes the average cross term of two distinct row means nonpositive. The estimates for the diagonal and the residual are separate. Fields cut at exceptional locations are retained as arguments. In (3) even a very small set of exceptional shared rows can dominate the second moment. Its weight is included explicitly in (4).
* [Adelic comparison, main.tex 14611–14638 and 14662–14699](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14611-L14699). Two external copies remove the unknown comparison state. The second amplitude enters the first error quadratically, hence the asymmetric limit. Equal sectors average squared distances. The two conditional copies in (1) eliminate the unknown projection by averaging their product. Sharing their randomness beyond the conditioning variables would change that product.
* [Simultaneous comparison, main.tex 5278–5338](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L5278-L5338). A power sequence can be copied by the sum of two indices. Truncation is charged by sending powers of the higher monomial and decomposing the exponent with remainder. A deterministic copy of a scalar is different from independent posterior sampling. In (5) the power is on the full likelihood and the minimum is taken after multiplication.
* [Dedekind application, main.tex 7683–7711, 7753–7786](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7683-L7786). Bisecting the count of sectors limits the depth, while the minimum of two support functions is paid by integrating its overlapping angular window. Fresh labels at each cut suffice because the later computation uses only exact identities. In (3) the overlapping window is the layer integral of $\chi_t$ with weight $q t^u$. The probability of a common prefix cannot be charged twice.

Compare Maxim Raginsky, [Theorem 3.9, pp. 28–29](https://arxiv.org/pdf/1411.3575#page=28). The channel argument there separates a conditional entropy by independence of the two output coordinates. The tilted two-row law in §3 does not generally factor, even though its reference does. For (5) compare the symmetric case of the tilt in [MIT 6.441, spring 2016, Theorem 13.2, pp. 140–141](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/23be1265744c2e9e8962e79985cdda45_MIT6_441S16_chapter_13.pdf#page=3) in Yury Polyanskiy's course. In (5) the two densities proportional to $Z^q$ and $(Z')^q$ are interchanged by a swap. The finite estimate is proved above.

Default-branch code and open-PR searches in this repository for "paired slabs", "posterior replicas" and "heat-bath Gibbs alternating" returned no matches. The search for "slab redraw" also returned no code matches and did return the broad recovery PR #10172. No priority inference follows.
