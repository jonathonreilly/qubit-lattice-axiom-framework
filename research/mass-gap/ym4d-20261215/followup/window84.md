# NW84. A polynomial degree bound on a shrinking interval including zero

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Independent review open. Stay on the actual ordinary four-dimensional Wilson tori at any fixed $\beta>0$. Use the notation, heat coupling and projections in [DP84](display84.md). Constants in this note may depend on $\beta$.

## 1. The estimate

Set $M=\lfloor(c_\beta\sqrt L/\log(2+L))^{1/3}\rfloor$ for a sufficiently small fixed $c_\beta>0$ and large $L$. For $0<h\le1$ we obtain
$$
 \boxed{\quad
 \frac1h\int_0^h N^{-1}\|(1-\Pi_{L,t})F_t\|_2^2\,dt
          \le C_\beta\big[h+(Mh)^{-1/3}\big].\quad}                 \tag{1}
$$
In particular at $h_L=M^{-1/4}$ the **average** is $O_\beta(L^{-1/24}\log^{1/12}(2+L))$, uniformly over all sides and periods. This concerns the prediction of the original one-arm change given exactly $X(t),Y,Z$. DP84 (1) alone would give a diverging upper after division by this window length.

There is also a clean estimate for what can be missed by such averaging. Put $\rho_t=H_t\rho$ with $\rho$ the law of $X$ given $Y,Z$, as in DP84. Let $\nabla^2$ denote the covariant Hessian in the unscaled unit sphere product metric. Define
$$
 K(h)=\frac{2}{N\beta^2}\int_0^h E\|\nabla^2\log\rho_t(X(t))\|_{\rm HS}^2\,dt .
$$
For $e_L=N^{-1}\|(1-\Pi_{L,0})p\|_2^2$ and any $0<u\le 1$,
$$
 \boxed{\quad
 \sqrt{K(u)}-C_\beta\sqrt{Lu}
        \ \le\ \sqrt{e_L}\ \le\ \sqrt{K(h_L)}+C_\beta\sqrt{h_L}.
 \quad}                                                            \tag{2}
$$
The Hessian here is for a **single** conditional density with the actual middle pin, with no difference of two potentially large integrated terms. For the law with only $Z$ in place of $Y,Z$ the analogous integral is at most $C_\beta h$ by [RF84 §4](refresh84.md) and the identity below. No such uniform estimate for the displayed $K$ is claimed. At strong coupling with the comparison of [AP84](approx84.md) the clean tail is already bounded by that note.

## 2. Cut and refresh on the same experiment

Use outer tiles of side between $M$ and $2M$ with the convention of [TL84](tiles84.md) for small tori. Let $Q$ be the full original law and $Q^0$ the law with every spatially crossing plaquette deleted on the entire circle. Here “crossing” means based in multiple tiles in the convention of TL84, including temporal plaquettes. Put $b=D\log T_0^B$ at fixed $Z$. The improved approximation is
$$
           N^{-1}E|m(X,Z)-b(U,Z)|^2\le C_\beta(t+\sqrt{d/M}),
                       \qquad U=X(t),\quad 0\le t\le1 .           \tag{3}
$$
Indeed $D_{\rm KL}(Q_t\Vert Q^0)\le C_\beta N(t^2+d/M)$ by RF84 (2) on averaging over $Z$, then the sup bound on $\log(dQ/dQ^0)$ by counting deleted terms. Refresh the two arcs of $Q_t$ as in RF84 §3, using the **cut** conditional laws. These operations preserve $Q^0$. The exponential moment there holds for the cut divergence at fixed coupling by the same local flow, since deletion can only reduce the number of incident terms. Use entropy duality at argument of order $\sqrt{t^2+d/M}$ when the latter is small. The alternating sum bounds the squared error of $b(U,Z)$ from the mean cut first-step score at $U$ given $X,U,Z$ in the original experiment, by $C_\beta N(t+\sqrt{d/M})$. The original arcs are still conditionally independent and identical, which is all that this square requires. Undo the change of the evaluation point at cost $C_\beta Nt$ in squared error. The cut score differs from the uncut one at $X$ only on at most $C N/M$ links, with bounded components. This proves (3) by the squared triangle inequality, using boundedness directly when $t^2+d/M$ is large.

## 3. Removing the large inverse heat cost at short times

In DP84 (3) replace the posterior mean of $m$ by the direct evaluation $b(U,Z)$. The error in squared norm per link is bounded by (3) above, by conditional contraction **after averaging over $Y$**. Replace $D\log\rho_t$ by the list of outer marginal scores. The average cost over $[0,h]$ is at most $C_\beta d/(Mh)$ by DP84 (4). Approximate both sets of local functions using AP84 (4), choosing $c_\beta$ small enough to make the squared errors $O_\beta(M^{-1})$. Thus the left side of (1) is bounded by
$$
       C_\beta\left[h+\sqrt{d/M}+d/(Mh)+M^{-1}\right].
$$
If $d\le(Mh)^{2/3}$ each term fits (1). Otherwise use zero and the bound $J_*(0)\le C_\beta d^{-1/2}$ of [FL64](flow64.md). This proves (1). In particular the estimate on the shrinking interval does not charge a separate time deconvolution on each inner tile.

## 4. The remaining curvature

For a smooth positive initial density on this compact product, let $\phi=\log\rho_t$. The clean joint score $S=D\log\rho(X)$ has prediction $D\phi(U)$ at time $t$. With $\mathcal E_t=N^{-1}E|D\phi(U)|^2$, including the label average,
$$
       N^{-1}E|S-D\phi(U)|^2
       =\mathcal E_0-\mathcal E_t
       =K(t)+(4/\beta)\int_0^t\mathcal E_s\,ds .                   \tag{4}
$$
For detail, $\partial_t\phi=(\Delta\phi+|\nabla\phi|^2)/\beta$. Use
$\Delta|\nabla\phi|^2=2\langle\nabla\phi,\nabla\Delta\phi\rangle+2\|\nabla^2\phi\|^2+4|\nabla\phi|^2$ by commuting the two covariant derivatives (Ricci tensor twice the metric on each unit three-sphere). Differentiating the weighted integral of $|\nabla\phi|^2$ and integrating $\Delta|\nabla\phi|^2$ against the density gives $-\int \rho_t\langle\nabla\phi,\nabla|\nabla\phi|^2\rangle$. Substitution gives (4) with both factors of $\beta$ included. Projection gives the first equality and bounded initial scores give $\mathcal E_s\le C_\beta$.

Now $p=S-2m(X,Z)$. The norm per square root link of the prediction error of $m$ is at most $C_\beta\sqrt t$ by RF84 (1). Hence
$$
      \left|\sqrt{J_*(0)-J_*(t)}-\sqrt{K(t)}\right|
                       \le C_\beta\sqrt t .                        \tag{5}
$$
Use the inverse lift as in DP84 (2) to bound $J_*(0)-J_*(u)\le e_L+C_\beta L u$. In the other direction use (1) at $h_L$ and pull each test back through heat to obtain $e_L\le J_*(0)-J_*(h_L)+C_\beta h_L$. Taking square roots gives (2). Thus a nonvanishing clean tail at increasing thresholds requires nonvanishing integrated squared curvature concentrating at zero. For every fixed finite volume the integral goes to zero. Passing to a supremum over sizes remains a distinct step.
