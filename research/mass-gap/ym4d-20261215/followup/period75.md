# CP75. Cost of perturbing all the pins on the ordinary circles

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on the supplied Wilson action. No framework axiom, empirical input, independent check or standing claim.

Use exactly [FR62 §1](force62.md) and [CI62 §1](circle62.md), including the full symmetric positive Wilson transfer $T$ with temporal links integrated. Spatial side $s\ge8$ and period $B=2d\ge4$ are even, $N=3s^3$, $R=T/\|T\|$, $G_l=\log\operatorname{Tr} R^l$, $D_B=2G_B-G_{2B}$. Set
$$
  \xi=\frac{G_B+G_{3B}-2G_{2B}}N,\qquad
  0\le\xi\le (G_B-G_{2B})/N .
$$
The signs follow by log convexity and monotonicity. The following estimates concern the small-noise part of the two actual pressure integrals. With absolute constants, for $x=\beta t\le c$,
$$
 \boxed{ \max\left\{\int_0^t d_{\rm FR}(u)\,du,\
                4\int_0^t j_{\rm CI}(u)\,du\right\}
       \le C\,[x^2+x(\sqrt{\xi}+\xi)] .}                          \tag{1}
$$
An extra datum is available after any amount of smoothing, given in (4) below. The period difference in (1) need not detect a positive residual. For example
$$
 \limsup_{B\to\infty}\limsup_{s\to\infty}
 \max\left\{\int_0^t d_{\rm FR},4\int_0^t j_{\rm CI}\right\}
       \le C\beta^2 t^2 \quad(\beta t\le c).                       \tag{2}
$$
Indeed $G_l/N$ has a spatial limit at fixed even $l$ by the spatial boundary argument in [PL75 (2)](plane75.md), applied also to the period-$l$ partition function. The limits are nonnegative and decreasing in $l$, so their successive differences between $B$ and $2B$ vanish. No exchange of these limits is required.

## 1. A change of moment

Write $K=R^d$. The opposite pair law is $p(x,y)=K(x,y)^2 e^{-G_B}$ with pointwise square. Use four pins $(x,y,x',y')$ in cyclic order. Put $P=p(x,y)p(x',y')$ and let $P'$ switch $y,y'$. The law $U$ on the ordinary doubled circle has density the cyclic product of four $K$'s times $e^{-G_{2B}}$. Its common adjacent-pair marginal $m$ obeys
$$
 m(x,y)=K(x,y)R^{3d}(x,y)e^{-G_{2B}},\qquad
                 \log\int m^2/p=N\xi .                          \tag{3}
$$
In fact cancellation of the pointwise square leaves the Hilbert–Schmidt square of $R^{3d}$. In particular the divergence here involves three periods, whereas the initial cost of switching is $D_B$.

Apply independent heat to the two $y$ pins only, or to all four pins. Use a subscript $t$ for each resulting law and put $A_t=\int\sqrt{P_t P'_t}$, $W_t=\sqrt{P_t P'_t}/A_t$. The unperturbed $A_0=e^{-D_B}$ and $W_0=U$. By symmetry of $U_t$ under switching, the two divergences against the two wirings agree. Thus
$$
 D_{\rm KL}(U_t\Vert P_t)=-\log A_t+D_{\rm KL}(U_t\Vert W_t),\qquad
 0\le D_B-D_{\rm KL}(U_t\Vert P_t)\le\log(A_t/A_0).
$$
Data processing gives the first inequality. The FR62 integral times $N$ equals $\log(A_t/A_0)$ in the first experiment. The CI62 integral times $4N$ equals the middle difference in the second. These identities follow by differentiating the affinity and divergence respectively, as in those notes. They never require $U_t=W_t$ at positive $t$.

Let $h=p_t/p$ on one pair. The ratio $A_t/A_0$ is the $U$-expectation of the product of four square roots of $h$ on the adjacent pairs, each ordered with its $x$ pin first. Hölder with four equal exponents bounds this by $E_m h^2$. For any real $q\ge4$, another Hölder gives
$$
 \log E_m h^2\le (2/q)\,[N\xi+\log E_p h^q].
$$
Indeed $\log E_p(m/p)^a\le (a-1)N\xi$ by convexity for $1\le a=q/(q-2)\le2$. Apply [NS75 (1)](noise75.md) before projecting the short Wilson path onto its two pins, with at most $2N$ affected links. After division by $N$ the result is at most $2\xi/q+C q x^2$ when $q x\le c_0$. For $0<x\le c_0/4$ take $q=\min(c_0/x,\max(4,\sqrt{\xi}/x))$. This gives (1). At $x=0$ it is immediate.

For hidden independent Haar replacement on the selected pins the same two **finite losses** divided by $N$ have upper bound $C[x^2+x\sqrt{\xi}]$ at $x=(e^{12\beta}-1)t$, without a restriction. Use the same proof with no cap on $q$. This also bounds each corresponding loss with independent disclosed erasures of probability $1-e^{-t}$. Filling the holes by independent Haar is further processing, which increases the affinity and decreases the divergence. This statement uses the original circles as inputs.

## 2. What is needed to repeat the estimate

Write $H_u(x,y)=\sqrt{p_u(x,y)}$ pointwise, $\rho_u=H_u H_u^*$ by operator multiplication, and $Z_k(u)=\operatorname{Tr}\rho_u^k$ for integers $k\ge1$. Then $Z_1=1$, $Z_2=A_u$. Put
$$
 \xi_k(u)=N^{-1}\log[Z_{2k-1}(u)/Z_k(u)^2].
$$
For $k\ge2$, with the same heat restriction $k\beta t\le c_1$ for an absolute $c_1$,
$$
 \begin{split}
 0\le \frac{\log Z_k(u+t)-\log Z_k(u)}{kN}
     &\le C[kx^2+x(\sqrt{\xi_k(u)}+\xi_k(u))],\\
 0\le \frac{\partial_u\log Z_k(u)}{kN}
     &\le C\beta(\sqrt{\xi_k(u)}+\xi_k(u)),\\
 0\le \xi_k(u)&\le -\frac{\log Z_k(u)}{kN}.
 \end{split}                                                        \tag{4}
$$
The first two estimates also hold for hidden replacement with $b=e^{12\beta}-1$ in place of $\beta$, $x=bt$, no restriction on $t$, and no term linear in $\xi_k$. These are bounds for the cyclic moment itself. After initial noise the ordinary divergence loss need not be bounded by the **increment** of $\log Z_2$.

Indeed the positive integral for $Z_k$ is a cycle of $2k$ alternating kernels $H_u,H_u^*$. Its normalized edge marginal, with the $x$ argument first, is $m_k=H_u(x,y)(\rho_u^{k-1}H_u)(x,y)/Z_k$. Integrating $m_k^2/p_u$ gives $Z_{2k-1}/Z_k^2$, by the same cancellation as (3). For the last upper bound in (4) use the sequence norm comparison on the eigenvalues of $\rho_u$. For monotonicity under noise on $y$, first integrate each $y$ pin against the two incident factors. The resulting nonnegative kernel increases pointwise by Cauchy–Schwarz for the common channel. Interchange the roles of the pins to treat noise on $x$ separately.

Apply Hölder to the $2k$ factors in the ratio of cycles. This gives $E_{m_k}(p_{u+t}/p_u)^k$ as upper bound. With $q\ge2k$ the next Hölder step now has coefficient $k/q$ and cost $N\xi_k(u)$. By the semigroup property the pair $(p_u,p_{u+t})$ is the result of applying the **same** noise of duration $u$ to $(p,p_t)$. Hence NS75 (1) still holds with the original $M,b$ by projection, without any finite-range assumption on $p_u$. Choose $q$ as above with $2k$ replacing 4. Division by $kN$ gives (4) and taking $t\downarrow0$ gives its derivative. For $u=0$ the powers are exactly $Z_k(0)=\exp(G_{kB}-kG_B)$ and $\xi_2(0)=\xi$.

In a subdivision of a fixed interval the quadratic term can now be summed at arbitrarily small cost. The remaining term uses the **noisy** spectrum every time. Its bound by $-\log Z_k/(kN)$ retains an unknown contribution of residual size even if the initial period differences vanish. No rate for this term or for the full integral in FR62 (7) follows here.
