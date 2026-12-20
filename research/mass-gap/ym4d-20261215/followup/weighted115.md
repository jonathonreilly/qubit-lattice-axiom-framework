# WT115. A positive weighted sum at both lags

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working extension of [QT115 (1)–(5)](quantile115.md), [PF115 (1),(6)](prefix115.md) and [TC114 (3)–(8)](tensor114.md). Independent and formal checks open. No empirical or framework input.

## 1. Keep one actual sequence of observations

Use precisely the ordinary four-dimensional isotropic pure SU(2) Wilson circle in QT115, at the indicated coupling, with probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$, both magnetic halves, all temporal integrations and true Perron division. No different sampling period enters this section. Code the two rows at lag $u$ as in TC114 (8) without erasures, using mesh parameter $\epsilon\le1$ and private noise. Denote the joint observed law by $P$ and the product of its marginals by $R_0$. Interleave the two lists in a fixed order keeping the order within each. Let $M$ be the **total** length. At the $j$th reveal write $p_j$ for its plus probability given the actual prefix, $q_j$ given its own earlier list only. Put
$$
 L_j=\log(dP_{\le j}/dR_{0,\le j}),\quad L_0=0,\qquad
 G(t)=E_P e^{-t L_M},\qquad 0<t\le 1/2 .
$$
Both predictions lie in $[1/4,3/4]$. Let $a_t(p,q)=p^{1-t}q^t+(1-p)^{1-t}(1-q)^t$. Then for $n=1/t$,
$$
 \boxed{\quad
 W_n:=n(1-G(1/n))=\sum_{j=1}^M E_P e^{-tL_{j-1}}
                      \frac{1-a_t(p_j,q_j)}{t}
 \asymp\sum_j E_P e^{-t L_{j-1}}(p_j-q_j)^2.\quad}                \tag{1}
$$
For the **raw** capped cost at the same lag,
$$
             c A_n(u)-C\le W_n\le A_n(u)+C .                      \tag{2}
$$
The constants are absolute. In particular (1) suffices at the two growing budgets of QT115. There is no logarithmic factor on the remaining responses.

To prove (1) telescope the expectations of $e^{-tL_j}$. The second derivative of $1-a_t(p,q)$ in $p$ is
$t(1-t)[q^tp^{-1-t}+(1-q)^t(1-p)^{-1-t}]$, comparable to $t$ here. For (2) use
$$
 (1-e^{-1})\min(n,x)\le n(1-e^{-x/n})\le\min(n,x),\quad x\ge0.
$$
The part with negative log likelihood costs at most one in expectation after the transform, because $n(e^{y/n}-1)\le e^y$ for $y\ge0$ and $E_P e^{-L_M}=1$. The raw to coded absolute log error is $O(1)$ by QT115 §4.

The change $p_j-q_j$ is exactly the **signed sum** over earlier opposite bits $C_k$ of the quantities
$$
      c_{ik}(C_k-b_{ik})/[b_{ik}(1-b_{ik})],
$$
when this step reveals $A_i$, and conversely for the other steps. Here $b_{ik}$ predicts $C_k$ at the prefix of $A_{<i}$ and $C_{<k}$, and $c_{ik}$ is the conditional covariance of the two next bits there. This follows by adding those earlier opposite bits successively, as in PF115. It requires the two posterior normalizers and joint exterior of TC114 (5). The outside weight uses the **whole** prefix at this step. Moving that weight inside the signed sum before squaring is in general invalid.

Put the two PF115 initial lists first. Their contribution to (1) costs $O(1+B_0)$ by applying (2)'s elementary estimates to the observed initial lists alone, since $E(L_{\rm initial})_+\le1+I(J_A;J_C)\le1+B_0$ with $B_0$ the right side of PF115 (1). These observations remain conditioned on as data in the subsequent steps. For a **vanishing** information budget use the exact deficit, not this additive constant. Nothing above bounds the late contributions of all the short loop closures.

## 2. A constant-margin late test with the same code

Let $G_{\rm raw}$ be the affinity at $t=1/2$ before observing, and let $\Delta$ be the loss of mutual information under the code. The mesh and Gram estimates of TC114 (8) give $\Delta\le C\epsilon$. Then
$$
             G(1/2)-\sqrt{\Delta/2}\ \le G_{\rm raw}
                          \le Z_T^{-1/2}.                        \tag{3}
$$
Indeed give the raw joint and product laws the identical channels. Conditional on the output, denote the affinity of their posterior laws by $h$. The loss $G(1/2)-G_{\rm raw}$ equals $E_P[e^{-L_M/2}(1-h)]$. Use Cauchy and $(1-h)^2\le1-h\le D_{\rm KL}/2$ on each posterior by Jensen. Their mean divergence is exactly $\Delta$ by the chain rule. The last bound is the normalized pair-kernel Cauchy argument of QT115 (5), valid at any lag.

Consequently with $u=T/2$, $T=o(s)$ and $\epsilon=o(1)$, it suffices that
$$
               \limsup W_2<2-\sqrt 2 .                            \tag{4}
$$
This gives $\limsup Z_T<2$ and $Z_{s/4}\to1$. At half circumference one also has $G_{\rm raw}\ge Z_T^{-3/2}$, since $\eta\ge\psi^2/Z_T$ and the kernel $K_{T/2}$ is pointwise positive. For a symmetric two-symbol sign of energy $S^{-2}$ the half-circle law tends to the uniform equal pair, with affinity $1/\sqrt2$. Thus even replacing the strict margin by a non-strict one is unsafe. A massive Bose comparison as in QT115 with $T\sim s/\log S$ has $Z_T\to1$ and passes the raw test. The massless comparison fails already at the growing early cap there.

**Removing a transverse hypothesis.** In QT115 take the transverse gap $v=\lfloor maD/2\rfloor$. If $4d\le T\le2v$ and the two trace inputs hold, drop $A_{mS}(v)=o(mS)$ entirely. In fact the true stationary density at that gap is $k_v$ with respect to $\pi^2$, so its information is at most
$$
        \log\int k_v^2\,d\pi^2=\log Z_{2v}\le\log Z_T=O(1)
$$
by Jensen and symmetry. Separate stationary continuation and binary Pinsker now give vanishing averaged predictor changes in both transverse splits directly. The early capped proof in time is unchanged, with $u=d$. One may thus test only (4) and $W_{S^3}(d)\le S^{\rho+o(1)}$, $\rho<3$, for the full QT115 conclusion on its phase and calibration inputs when $T$ is in this range. The shorter circumference makes (4) more demanding.

There is also a version without the selected phase inputs, using the [CR113 §5](critic113.md) and [TR114 §§3–4](transfer114.md) premises. Suppose $T/m=S^{\tau+o(1)}$, $0\le\tau<1$, with the two trace conditions and $4d\le T$. Use the transverse difference of TR114, with fixed physical stride $w$ chosen as in CR113. Use pitch $4T$ in the first two transverse directions and $4\lceil m\log S\rceil$ on the last, on a grid fitting inside a quarter-cell. The stationary gaps $T/2$ cost at most $\log Z_T$ per plane and per line as just proved. The line length tends to infinity. Use the stationary to ordinary cube comparison of QT115 §3 in each axis, then the line reflection of TR114 §3, costing $O_w(1/\log^2 S)$ for the mean square inside a line. Return to stationary time by the same comparison. The number of signs is $S^{3-2\tau+o(1)}$. QT115 (3) with the same cap $S^3$ therefore excludes the stationary band for the difference at $CE<3-2\tau-\rho$. CR113 §5 then removes the small raw label strip under $Z_{s/4}\to1$ exactly as in TR114. This gives edge $(3-2\tau-\rho)/C$ on those bounded buffered inputs when positive. It still requires the full late comparison and a separate moving reading for nontriviality.

## 3. Sampling the exact positive criterion

There is an unbiased estimator of $W_n$ at an expected cost of order $M^2$ divided by the detection threshold, for $2\le n\le M$. This counts exact conditional draws, with no assertion of efficient access. For a given actual history let $p,q$ now refer to probabilities of the **observed outcome** at a step under its two predictions. Generate independent counts $K_p,K_q$ of trials through the first success with those probabilities. These use fresh Wilson samples conditioned on the actual earlier values with the relevant likelihoods, and fresh private bit noise. Set
$$
 U=1+\sum_{j=1}^{K_p-1}\frac{t(t+1)\cdots(t+j-1)}{j!},\qquad
 V=1-\sum_{j=1}^{K_q-1}\frac{t(1-t)\cdots(j-1-t)}{j!},
$$
where the subtracted first numerator is $t$. The binomial series and $P(K_p>j)=(1-p)^j$ give $EU=p^{-t}$ and $EV=q^t$. Both coefficient lists have magnitude at most $t$, so $|U-1|\le tK_p$, $|V-1|\le tK_q$. The counts have bounded second moments. Hence $UV$ is unbiased for $(q/p)^t$ with relative variance at most $C t^2$, since its mean is bounded below. The full computation has positive factors. The partial sums for $V$ decrease to zero as the count grows.

Average $k=\lceil M/n\rceil$ such products at each step with independent batches. Multiply the averages along the observed history to get $Y$. Conditional on that history,
$$
 EY=e^{-tL_M},\qquad E Y^2\le e^{CMt^2/k}e^{-2tL_M}.
$$
Under the ordinary observed law $E e^{-2tL_M}\le1$ by concavity or Hölder. Therefore $n(1-Y)$ has mean $W_n$ and variance at most $C n(1+W_n)$, using $e^{C/n}-1\le C'/n$ and $1-G^2\le2(1-G)$. An individual estimate may have either sign. For $1\le B\le n$, $0<\delta,\eta<1$, average $\lceil C n/(\eta\delta^2 B)\rceil$ independent runs. By Chebyshev the error is at most $\delta\max(B,W_n)$ except with probability $\eta$. The expected count is $O(M^2/(\eta\delta^2 B))$, since each run uses one history and $O(kM)$ draws in mean. The crude rejection price of PF115 §6 remains. At fixed $n=2$ an arbitrarily small **fixed** additive margin uses the same calculation with $B=1$.

For $b$ independent copies the raw likelihood moments multiply. $G_b(t)=G(t)^b$, with $W_{n,b}=n[1-(1-W_n/n)^b]$. If estimating the product, the conditional-noise exponent becomes $C b M t^2/k$ and the true second moment of the conditional expectation is $G(2t)^b$. Thus even exact conditional means can cost $(G(2t)/G(t)^2)^b$ in relative second moment. Merely repeating the same field does not give these laws. For example at $t=1/2$ reusing the same trajectory twice has expectation one instead of squared affinity.

**Order control.** For $m_0$ independent fair correlated bit pairs with fixed nonzero correlation after independent flips, reveal the two rows in opposite index orders. At each matched two-prefix cell the earlier lists have no complete pair and their likelihood ratio is one. The sum of cell squares times these individual prefix weights is order $m_0$, even when $n\ll m_0$. In the same order the expected weights at matched cells instead form a geometric sum of order at most $C n$. Formula (1) gives exactly $n(1-G_{\rm pair}^{m_0})$ in both orders. Absolute cell counting with a local prefix weight has no such equivalence. All these controls concern the estimator and transfer test. The Wilson deficit estimates remain open.

[Finite controls](weighted115.py) use two disclosure orders and a truncated series at four probabilities. Output on Python 3 was `WT115 orders, geometric series and reused draw control pass`. This is a floating-point algebra check only.
