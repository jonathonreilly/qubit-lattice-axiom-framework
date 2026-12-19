# DS93. Comparing nearby precisions without paying for the box volume

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof using [QP93](quaternion93.md) fe9d84f7a. Independent verification open.

Use QP93 on its ordinary Wilson torus with both ends, fixed $\beta>0$ and $D$ the component derivatives in invariant frames of the pins. Keep its normalized norms, including division by $n$ for every tensor. At a scale $0<x\le1/4$ use the deterministic exterior $G$ in [IT89 §3](iterate89.md), or any pin-independent arc record satisfying $\delta\le C_\beta x^2$ and $b_0\le C_\beta x^2$ there in **QP93 notation**. Let $Y=\sqrt r\,a+\xi$, $x\le r\le 2x$ with standard real Gaussian noise. Define
$$
 \widehat a=E[a\mid J,G,Y],\qquad
 g=E_\xi\widehat a(J,G,\sqrt r\,a+\xi).
$$
Here and below $E_\xi$ holds the actual pins and arc fixed. Use a precision with
$$
                 \|\operatorname{Cov}(a,q\mid J,G,Y)\|^2\le C_\beta . \tag{1}
$$
Such precisions are available in the mean by QP93 (2), without an auxiliary observation. In particular
$$
 E[g\mid J]=m,\qquad
 \|\widehat a-m\|^2\le C_\beta x,\qquad
 \Gamma=\operatorname{Cov}(g,a\mid J)=\operatorname{Cov}(\widehat a\mid J).
$$
The last equality uses both orders of conditioning and implies $0\preceq\Gamma\preceq\Sigma$.

Here is the derivative estimate needed for comparing scales. There is a matrix $M$ on this same first arc such that
$$
 \boxed{\qquad
    \|Dg-M\|\le C_\beta\sqrt x,\qquad
    \|M\|\le C_\beta,\qquad
    \|DM\|\le C_\beta/\sqrt x .\qquad}                            \tag{2}
$$
This controls the sum over **two** derivative indices with no factor for how many pin coordinates a component reads.

## 1. Differentiate the first Gaussian coefficient

Use scalar frame indices $i,j,k,b$ and put $p_{bk}=D_k a_b$. A star means the actual arc, angular brackets denote the posterior at the generated reading, and $C_{i,h}=\operatorname{Cov}(a_i,h\mid J,G,Y)$. For a component index $b$ write $C_{ib}=C_{i,a_b}$. Put
$$
 W_{ik}=\langle p_{ik}\rangle+C_{ik}
  +r\sum_b\{C_{ib}(p_{bk}^*-\langle p_{bk}\rangle)
                        + C_{i,p_{bk}}(a_b^*-\langle a_b\rangle)\}.
$$
Use the prior in this notation **given the record**. At fixed generated noise differentiating the posterior mean gives $\langle p_{ik}\rangle+C_{ik}$ from the test and prior. The likelihood contributes
$$
 \sum_b\{ r C_{ib}p^*_{bk}+
    (r a_b^*+\sqrt r\,\xi_b)C_{i,p_{bk}}-r C_{i,a_b p_{bk}}\}.
$$
Integrate the term with $\xi_b$ by parts, using
$$
 \partial_{\xi_b} C_{i,p_{bk}}
   =\sqrt r\,( C_{i,a_b p_{bk}}-C_{ib}\langle p_{bk}\rangle
                                      -C_{i,p_{bk}}\langle a_b\rangle).
$$
This gives $D_k g_i=E_\xi W_{ik}$, the one-channel version of [GP88 (7)](gaussian88.md). The record can be held fixed in the prior derivative since at fixed raw arc it has no pin dependence. All differentiations at finite size are allowed by bounded smooth Gibbs factors and Gaussian integrability, also for the deterministic exteriors by disintegration at fixed exterior.

Write $S_{ij}=E_\xi C_{ij}$. A second use of Gaussian integration by parts gives the **first coefficient** and its derivative
$$
 S_{ij}=r^{-1/2}E_\xi[\xi_j\widehat a_i],\qquad
 D_k S_{ij}=r^{-1/2}E_\xi[\xi_j W_{ik}]+E_\xi C_{i,p_{jk}} .       \tag{3}
$$
Indeed repeat the preceding likelihood calculation with $\xi_j$ in the integrand. The last term comes from the derivative hitting that extra factor when $b=j$. It survives averaging. Dropping it or squaring the separate product insertion $C_{i,a_b p_{bk}}$ would lose the calculation.

The matrix $p$ is uniformly bounded with bounded incidence in each row and column. Its random part at fixed pins is on-link and linear in that link's four transport coordinates. Therefore (1) bounds the squared norm of the three-index array $C_{i,p_{jk}}$ by $C_\beta$. It also bounds $\|C_{aa}\|^2$ since $a=b(J)+L(J)q$. Thus $\|W\|\le C_\beta$ and the last sum in $W$, with $r$, has norm at most $C_\beta x$, by bounded incidence and bounded entries of $a,p$. Conditional Bessel in the orthonormal list $\xi_j$ gives
$$
    \sum_j |E_\xi(\xi_j W_{ik})|^2\le E_\xi |W_{ik}|^2.
$$
Sum (3) to get $\|DS\|\le C_\beta/\sqrt x$.

Take $M=E[p\mid J]+S$. By QP93 (1) and its projection to the force reading, replacing $E_\xi\langle p\rangle$ by $E[p\mid J]$ costs $C_\beta\sqrt x$ in norm. The random part is linear in the transport with bounded incidence. Also
$$
       D_k E[p_{ij}\mid J]=E[D_k p_{ij}\mid J]
                                  +\operatorname{Cov}(p_{ij},a_k\mid J).
$$
The first term has bounded incidence and the second has bounded norm by QP93 (2) at the clean pins. This proves (2). Differentiating the posterior of $p$ directly would ask for the transport covariance against itself after the force reading, which (1) does not bound.

## 2. Smoothing the plane comparison

Let $O_w$ be independent heat on the pins with the unit-sphere Laplacian, $P_w$ its semigroup. As in IT89 §2, let $\widetilde m_w(O_w)$ concatenate predictions of each tile's components of $m$ from that tile's displays, with both ends included. Write $z_{\rm tile}(w)=\|m-\widetilde m_w(O_w)\|^2$. Suppose $x\le h\le 2x$ and
$$
      z_{\rm tile}(h)/(2h)\le \|Dm\|^2+C_\beta E,\qquad 0\le E\le C_\beta .
$$
For any $0<\tau\le 1/2$ there is $w\in[\tau h,h]$ for which $v=P_w\widetilde m_w$ satisfies
$$
 \begin{split}
       \|v-m\|^2&\le C_\beta x,\qquad
       \|Dv\|^2\le\|Dm\|^2+C_\beta(E+\tau),\\
       \|D(Dv)\|^2&\le C_\beta/(\tau x).
 \end{split}                                                       \tag{4}
$$
Indeed $z_{\rm tile}'(w)=2\|D\widetilde m_w(O_w)\|^2$ by the heat quotient calculation in [BX88 §3](boxes88.md). Average over just this shortened interval, using nonnegativity at the left end. Jensen gives the value bound by monotonicity and the derivative bound by commutation. For a scalar $b$,
$$
  P_w b^2-(P_w b)^2
    =2\int_0^w P_{w-u}|D P_u b|^2\,du\ \ge\ 2w|D P_w b|^2
$$
by commutation of the invariant derivatives and Jensen. Apply to every entry of $D\widetilde m_w$, sum and use the chosen time. This proves (4). The ingredient at the old, coarser scale in IT89 (5) is unchanged. In particular its derivative approximation error increases by at most $C_\beta\tau$ in the squared estimate, since the change in the new upper for $\|Dv\|^2$ is additive. More explicitly one expands the square against the old plane derivative, moves one derivative onto that fixed test and uses $\|v-m\|\le C_\beta\sqrt x$ as there.

## 3. A summable cross estimate

For different $x_i=2^{-i^2}$, $i\ge2$, take $\tau_i=2^{-i}$, the preceding $g_i,v_i$, $u_i=g_i-v_i$. We only need the crude upper $z_{\rm tile}(h)\le C_\beta h$ in this section. For $i<j$,
$$
       |(Du_i,Du_j)|\le C_\beta
               \left(\sqrt{x_i}+\sqrt{\frac{x_j}{\tau_i x_i}}\right)
                              \le C_\beta 2^{-i/2}.                 \tag{5}
$$
Indeed replace $Du_i$ by $M_i-Dv_i$ using (2) and the bounded norm of $Du_j$. For each scalar output, integrate by parts against $u_j$ under the **full** clean joint law of pins and arcs. For any row vector $b$ in that matrix, the divergence with weight the joint density has squared integral at most $C_\beta E(|Db|^2+|b|^2)$. To check this, hold the arcs fixed. The pin log density has Hessian bounded in operator norm by $C_\beta$ by plaquette incidence. Integrating the divergence twice gives the trace of the square of the covariant derivative, plus the Ricci form minus the log Hessian applied to $b,b$. Bound the trace by the Frobenius square and pass to frame derivatives using the bounded on-link connection. This argument works also for rows that are not gradients. Summing the squared bounds over outputs uses (2) and (4). Pair against $\|u_j\|\le C_\beta\sqrt{x_j}$ by Cauchy. The last inequality in (5) uses $j^2-i^2\ge2i+1$. The same upper holds for the value cross terms by Cauchy alone.

Consequently for the average $u$ of any $K$ consecutive such fields starting at $b\ge2$,
$$
 \|u\|^2+\|Du\|^2
 \le \frac{\max_{b\le i<b+K}(\|u_i\|^2+\|Du_i\|^2)}{K}
                                     +C_\beta 2^{-b/2}.           \tag{6}
$$
The denominator is the actual number of precisions. No count of sites in a spatial box appears. By contrast, the integration by parts with individual derivative bounds in IT89 §4 would require a fixed large factor between the logarithms of successive inverse precisions.
