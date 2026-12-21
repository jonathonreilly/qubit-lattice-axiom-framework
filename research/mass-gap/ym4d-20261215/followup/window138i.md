# CW138i. The clipped total in the critical window

21 December 2026 UTC. OpenAI Codex. Working proof for isotropic Wilson SU(2), sufficiently small **fixed** $\beta>0$. At a large spatial volume there is a window in the integer period of bounded width in which the actual stopped test changes from saturated to small. We calculate the cost, including its constant, for the ordinary circle and **both** orders of sign averaging in [NP137 §1](project137.md). This uses the full signed forecast, with every earlier pin. The small-$\beta$ restriction is essential in this proof.

Use [BC138i](band138i.md)'s notation, $n$ divisible by eight, $N$ even and at least 12, $V=N^3$, $g=\log\operatorname{Tr} R^n$. For two opposite rows let $F$ be the ordinary pair, $H$ the product of its own marginals, and $L=\log(F/H)$. Read all of $X$ and then the $3V$ raw spatial links of $Y$ in any fixed order. Use
$$
 f_i=F(Y_i\mid X,Y_{<i}),\qquad h_i=F(Y_i\mid Y_{<i}),\qquad
 v_i=\int (f_i-h_i)^2/[2(f_i+h_i)],\qquad S=\sum_i v_i .
$$
The integral is over the next link with probability Haar. For $P,A$ use their own marginals and forecasts throughout.

## 1. Ordinary estimates at all volumes

For absolute constants and $u$ sufficiently small, uniformly in the order,
$$
 \begin{split}
 |E_F S-g| &\le C n V(Cu^6)^n,\qquad
  \operatorname{Var}_F S\le C n V(Cu^8)^n,\\
 \sup_{i,\,\mathrm{pins}} v_i&\le C(Cu^4)^n,\\
 \log E_F e^{tL} &=2t(1+t)g+O(nV(Cu^6)^n) \qquad (|t|\le2).
 \end{split}                                                       \tag{1}
$$
In particular for $g$ of order one, the **predictable** cost concentrates even as the final log likelihood has order-one fluctuations. Comparing a single affinity with the clipped sum up to constants would miss this distinction.

**Orders at fixed side.** As $u\to0$ at fixed $N,n$, the normalized kernel is $\psi\otimes\psi+O_N(u^4)$ in sup norm. This follows from the representation sum of BC138i §3, also uniformly convergent in the kernel for fixed side by the polynomial dimensions and factorial tails, and the eigenvector equation. The top eigenvector tends uniformly to one. Thus the centered part of $R^{n/2}$ is $O_{N,n}(u^{2n})$ in sup norm, since the two parts annihilate each other. The common marginal $\mu$ is the normalized diagonal of $R^n$, so $\sqrt\mu=\psi+O_{N,n}(u^{4n})$. Both have unit norm. Hence
$$
 \delta=F/H-1=O_{N,n}(u^{2n}),\qquad
 E_H\sqrt{1+\delta}=e^{-g/2}\langle\sqrt\mu,R^{n/2}\sqrt\mu\rangle
                  =e^{-g/2}(1+O_{N,n}(u^{8n})).
$$
Here $g=O_{N,n}(u^{4n})$. Expand, using $E_H\delta=0$. Then $E_H\delta^2=4g+O_{N,n}(u^{6n})$. Expansion of $E_H(1+\delta)^{1+t}$ proves the last line of (1) with a fixed-volume error of order $6n$, also after differentiation at zero.

Each $f_i/h_i$ is a ratio of two successive conditional expectations of $1+\delta$ under $H$, hence differs from one by $O_{N,n}(u^{2n})$. Each $v_i$ starts at degree $4n$, and the conditional relative entropy differs from $2v_i$ by $O_{N,n}(u^{6n})$ by Taylor expansion and normalization. Sum the chain rule and use the derivative of the log moment above. This gives the first line's orders, the variance order following by squaring. The constants of these calculations may grow arbitrarily with volume.

**Common analytic disk.** Here are details justifying the passage to extensive errors. Let $Z_D$ be the raw partition function with a subset $D$ of row links held fixed, using the normalized face weights of BC138i and integrating the other links. For any such pins, the same face expansion as BC138i §2 works, keeping even adjacencies through fixed links. Activities have the same sup bounds. They depend only on the pinned links in the indicated faces. Write $|U|$ for the number of faces counting repetitions in a log cluster $U$. For every fixed $a$ we may decrease the disk so that the sum of the sup norms of the terms touching any given link, weighted by $e^{a|U|}$, is arbitrarily small. Indeed the rooted bounds there apply after paying the extra weight per face. For uniform bounds take the **same majorants** before fixing $D$ and its values.

The log of $f_i$ is $\log Z_{D+i}-\log Z_D$. All terms missing link $i$ cancel. The same holds with the other pin set for $\log h_i$. Substitute these expansions into
$$
             (e^b-e^c)^2/[2(e^b+e^c)]
$$
and integrate the current link. The function has an absolutely convergent Taylor series near zero, with no constant. Every product in the result is supported on the union of clusters touching $i$, with size charged by the sum of their sizes. Its dependence is only on remaining pinned links in that union. The resulting expansion of $S$ still has arbitrarily small weighted sup sum touching each fixed link $e$, including the sum over $i$. To check this, distinguish a factor touching $e$ among $k$ factors. Sum first over that cluster and allow at most $4|U|$ choices for $i$ in it. Pay $4|U|$ from one extra exponential in its bound. The other $k-1$ factors have the original small bound at $i$. The factor $k$ is absorbed by convergence on a smaller Taylor disk. The log likelihood $L=\sum_i(\log f_i-\log h_i)$ has this property directly.

In particular $\log E_F e^{tL+wS}$ is analytic and bounded by $CnV$ for $|t|,|w|\le3$ on a common smaller disk in $u$. For explicit justification insert these terms in the **original** partition integral. Treat each additional term $U'$ in the exponent as a labeled interaction with factor $1+(\exp U'-1)$. Include the original faces as well. Charge an interaction its size $l$ as above, with support enlarged to all its at most $4l$ links even for constant terms. Write $a_j$ for the sup norm of the nonconstant-in-the-expansion factor, i.e. the factor minus one. We have $\sup_e\sum_{j\ni e} a_j e^{8l_j}\le\epsilon$ for sufficiently small fixed $\epsilon$. For a connected subset of distinct interactions use any spanning tree of overlaps, overcounting by all such trees. With weights $a_j e^{4l_j}$, the sum rooted at $j$ is at most $a_j e^{5l_j}$ by height induction, since children cost at most $\exp(4l_j\epsilon)$. Thus the resulting polymers also have weighted sum at most $\epsilon$ touching a given link with weight $e^{4\sum l_j}$. The alternating connected log and rooted tree bound of BC138i apply again, with incompatibility by link overlap, paying at most $\exp(4\epsilon\sum l_j)$ for children. Summing roots over the links gives the claimed bound. The argument first applies to finite lists and passes by absolute convergence with spare exponential weight, or by the convergent Taylor sums above. Subtract the ordinary log partition function for the normalization.

Cauchy in $w$ gives $O(nV)$ for the mean and variance on the common disk. Each $v_i$ itself is bounded there uniformly. Apply the maximum principle in $u$ after dividing the respective differences by the powers obtained at fixed volume. BC138i (2) bounds $g$ on this disk. This proves (1). In particular the disconnected square of the mean cannot be charged as an extensive variance by itself.

## 2. Projections and space first

In the next estimates $c>0$ may be decreased. Uniformly at these small couplings,
$$
 |g-Va_\beta(n)|\le C n V e^{-cN},\qquad
 |\log\operatorname{Tr}P_0 R^n-g|\le C n V e^{-cN}.                \tag{2}
$$
For the first bound use rooted unmarked log terms of BC138i both at finite time and at infinite time for the Perron subtraction. Terms with total size below $c_0N$ lift without spatial identifications and agree per site. For the second, put a flat spatial flip at a transition by changing signs on its temporal plaquettes crossing the chosen spatial cuts. Even with any subset of $X,Y$ pinned, a connected log term of size below $c_0N$ is unchanged. Indeed on its footprint the flat signs are a vertex coboundary, by lifting to a spatial box. Change the temporal links on that transition by those vertex signs. No spatial pin changes and Haar is invariant. This works separately for each twist on the two arcs. The weighted tails give an absolute bound $C n V e^{-cN}$ for each raw log difference. The real positive sums over labels preserve the ratio bounds, including when both rows are fully pinned. For the projected trace the Perron divisor is unchanged. This proves (2).

In particular the ratio of either sign-averaged pair to the ordinary pair, or of their marginals on any subset, lies between $\exp(\pm C n V e^{-cN})$. For $A$ use the same flip on the two arcs incident to $X$. For $P$ use independent flips in the unnormalized integral. On $n=O(\log V)$ these errors beat any inverse power of $V$. Ratios of the conditional densities inherit the bounds with twice the exponent. The integrand of $v_i$ has bounded first partials on the positive quadrant. Hence $S$ for either averaging differs pointwise from the ordinary one by $O(nV^2e^{-cN})$ on this range. The log likelihood itself changes by $O(nV e^{-cN})$. The formulas for $S$ transfer in probability and for clipped expectations. For the real log moments in (1) the error of transfer is also $O(nV e^{-cN})$ for bounded $t$, by positivity. This comparison need not give a small error at fixed $N$ and unbounded $n$.

## 3. Location and profile

Take $N,n\to\infty$ and use $A_\beta,m_*$ from [DP138i (1)](dispersion138i.md). Put
$$
 \tau=n m_*-\log V+\tfrac32\log\log V,\qquad
 \Lambda= A_\beta m_*^{3/2}e^{-\tau_0}.
$$
Along any sequence with $\tau\to\tau_0\in\mathbb R$, in all three laws,
$$
 \begin{split}
 g&\longrightarrow\Lambda,\qquad S\longrightarrow\Lambda
                               \quad\text{in probability},\\
 E[1\wedge S]&\longrightarrow 1\wedge\Lambda,\qquad
 L\ \Longrightarrow\ {\cal N}(2\Lambda,4\Lambda).
 \end{split}                                                       \tag{3}
$$
Indeed $n\sim\log V/m_*$ and (2) and DP138i give the first limit. Take $\beta$ sufficiently small that the absolute error bases in (1) are below $e^{-m_*}$. The errors vanish. Use Chebyshev, bounded convergence in probability for the clipped cost, and the convergence of moment generating functions around zero (exponential tails give tightness and identify every subsequential limit by its analytic transform). This keeps the integer rounding in $\tau$. Rounding a real prescription to a multiple of eight can affect the answer.

If $\tau\to-\infty$, $g\to\infty$ and $S/g\to1$ in probability by the same estimates, so clipping tends to one. If $\tau\to+\infty$ the cost tends to zero. For the latter, (1)–(2) suffice on $n=O(\log V)$. For larger periods, $g$ is decreasing and the ordinary and projected costs obey [ST134 (1)](stopped134.md), since its proof applies directly to the nonnegative projected amplitude with the same positive top. For $A$ one can instead use the uniform estimate in [PF138i §1](pins138i.md) for all three laws when $n/\log V\to\infty$.

Thus the onset of small clipped cost has a negative $\tfrac32\log\log V$ correction to $\log V$ in $nm_*$. Equation (2) also gives the threshold $\Lambda<\log(5/4)$ for a strict asymptotic margin on the neutral excess test of a single cube. We have used the raw complete lists. A preselected suffix need not have this same constant. The expansion of the pinned log uses small face activities, which fails along the proposed physical refinement. No determination of the corresponding window or physical rate there, and no independent review.
