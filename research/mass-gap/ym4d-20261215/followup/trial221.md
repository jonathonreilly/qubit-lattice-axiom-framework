# NP221a. One prescribed positive trial attains the limiting cost

27 December 2026 UTC. Working continuation of [NP221](pressure221.md). Use its ordinary isotropic pure Wilson SU(2) model. Unlike a trial picked separately in each phase, the same positive input below attains the minimum in (3) there, even when the relevant component is absent from the periodic limit. This uses qualitative heat-density decay, as in [QL221a](likelihood221_heat.md). It gives a single integral for the unresolved estimate.

## 1. The trial and its cost

At side $R$, $V=R^3$, write $T_0$ for the **unnormalized** symmetric one-step transfer. Fix $u\ge1$ before taking $R\to\infty$. Put
$$
 n=\lfloor\sqrt R\rfloor,\quad Z_j=\operatorname{Tr}T_0^j,\quad
 H=\log(Z_{2n}^2/Z_{4n}),\qquad
 \theta=\min\{1/2,\sqrt{R^{-1/2}+H/V}\}.
$$
Let $d(x)=T_0^{2n}(x,x)$, $h(x)=\sqrt{d(x)/Z_{2n}}$, and
$$
 W(x,y)=T_0^u(x,y)/ Z_{2n}^{u/(2n)},\quad
 A=\int W(x,y)^{1-\theta}\,[h(x)h(y)]^{1+\theta}\,dx\,dy .
$$
Then
$$
       \boxed{\quad\lim_{R\to\infty}\frac{-\log A}{\theta V}
                         = B(u)=\min_\nu q_u(\nu).\quad}             \tag{1}
$$
No Perron value, Perron vector, minimizer or optimized endpoint is needed in the input. In particular one cannot just normalize by a single time step. The trial ties both ends to diagonal readings at the **same** length.

Write $K=K_R$ for the Perron-divided transfer, $G_j=\log\operatorname{Tr}K^j$. Then $G_{2n}\le H=2G_{2n}-G_{4n}\le2G_{2n}$ by positivity, top eigenvalue one and monotonicity. Thus $H/V\to0$ by taking a fixed shorter period first and using qualitative heat decay. In particular $\theta\to0$, $1/(R\theta)\to0$ and
$$
            (G_{2n}/V+n/R)/\theta\to0 .
$$
Moreover $W=e^{-uG_{2n}/(2n)} K^u$. The cost in (1) is at least $B_R(u,\theta)$, tending to $B(u)$ by NP221 (2).

For the other direction take any stationary translation-invariant Gibbs law $\nu$, with symmetric restricted row pair $\gamma$ and marginal $a$ as in NP221 §3. With $D,I$ of NP221 (4), the fixed-endpoint entropy inequality gives
$$
 -\log A\le\theta I+(1-\theta) D+
    (1+\theta)D_{\rm KL}(a\Vert h^2)+(1-\theta)\frac{uG_{2n}}{2n}.
$$
Here $D\le C_\beta uR^2$ and
$$
 D_{\rm KL}(a\Vert h^2)=G_{2n}-H(a)-E\log K^{2n}(X,X)
                                  \le G_{2n}+C_\beta nR^2 ,
$$
where $H(a)$ is the differential entropy. This is [QL221 (5)–(7)](likelihood221.md), using nonnegative information at $2n$ and kernel Cauchy. After division only $I/V$ survives. Take the infimum and use NP221 (3). The same proof works with any $\theta\to0$ satisfying the two displayed small-error conditions. Costs are taken before refinement. The argument supplies no exponential decay in $u$.

### Finite arrays

All entries, traces, integrals and the tilt may instead use the inversion-paired weighted grid of NP221 §1, with chord diameter $\le1/R$. In the lift of the grid to cell-constant kernels, a length-$j$ path integral or trace changes by at most $C\beta j V/R$ in log, also for diagonal pins. The change of $H/V$ is thus $O_\beta(n/R)$. The discrete $H$ is nonnegative since the transfer is symmetric and the two traces are even powers. The resulting discrete tilt still tends to zero and dominates $R^{-1/2}$ and $G_{2n}/V$ by diverging factors, since it is at least $R^{-1/4}$ eventually and $G_{2n}/V\le H_{\rm grid}/V+C_\beta n/R$. Use this **same discrete tilt** in the continuous expression before comparing. The remaining log error is $O_\beta((u+n)V/R)=o(\theta V)$. This proves (1) on the grid without needing quantitative heat decay.

## 2. Independent read and controls

For an exact draw of the two rows with law proportional to $h(x)W(x,y)h(y)$ write $M=\langle h,W h\rangle$ and $w=W(x,y)/(h(x)h(y))$. The scalar read $w^{-\theta}$ has mean $A/M$ and second moment at most $M^{-1}$, since $E[w^{-1}]=1/M$, $2\theta\le1$ and $M\le1$. In fact
$$
         1\ge M\ge\exp[-(1+u/(2n))G_{2n}]
$$
by $h\ge e^{-G_{2n}/2}\Omega_R$ and the Perron contribution to the positive quadratic form. This also holds on the symmetric finite grid by using positivity of entries for the lower comparison with the positive top vector. Consequently the unknown $\log M$ is $o(\theta V)$, even on the grid by the same even-trace comparison. With $N$ independent pairs, Chebyshev gives relative-error probability at most $M/(N\varepsilon^2 A^2)$ at tolerance $\varepsilon$. Thus $N=\lceil\exp[100(1+\beta)\theta V]\rceil$ suffices for a vanishing failure probability at fixed tolerance, since NP221 (4) with the true pair gives $B(u)\le36\beta$ by the kernel bounds in [the earlier likelihood test](tensor220x.md). This is subexponential in volume, potentially enormous, and excludes the costs of exact draws, traces and conditional integrals. Replaying one pair gives no variance reduction. Conditioning on a chosen row set would require a new normalization.

The massless test still fails for this trial whenever $\theta\to0$ with spatial size. Indeed (8) of NP221 bounds even the optimized norm for all $0<\theta\le1/2$, and replacing Perron normalization by the larger trace root cannot increase $A$. A single static sector can be missed in the density. The positive endpoint test is for a selectable component, with the separate vacuum argument in NP221 §3. It does not certify the entire raw torus complement.

**Decision.** The diagonal endpoint trial pays no excess in the limit. Stop optimizing these inputs and estimate the one fractional integral above on logarithmic running. The next missing inequality is
$$
   \lim_{R\to\infty}-(\theta R^3)^{-1}\log A
                 \le e^{-2 M_* u/m+o(u)}
$$
along unbounded lags at each sufficiently large $m$ with one $M_*>0$. Use the joined log ratio $w$ under the open law before applying absolute bounds. This would still require a nonzero total match of the resulting phases. [Finite controls](trial221.py) test the normalization and tilt only. No independent or formal standing.
