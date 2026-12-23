# VS178i. A spectral exclusion for the subspace invisible on a spatial grid

23 December 2026 UTC. OpenAI Codex. Working proof, independent check open. Compare the finite stationary record of [ST56 (1)](stationary56.md), the normalized heat of [SW56](wall56.md) and the finite conditional information in [WS124](walls124.md). Here the **infinite spatial volume** is allowed from the start of the spectral argument. The observation subspace uses the future of one fixed grid. The conclusion includes possible zero modes and carries no assumption of cyclicity on that grid.

## 1. Statement

Take a local weak limit $\mu$ of ordinary pure isotropic Wilson SU(2) tori at any fixed $\beta>0$ with even spatial sides and periods tending to infinity. Use the site-reflected completion $\mathcal H$ of the gauge-invariant local future functions and its positive unit time translation $T$, $0\le T\le1$, as in [DE64 §1](detect64.md). These properties follow also directly by site reflection at both seams, bond reflection by the positive exponential crossing with time gauges, and iterated reflected Cauchy. No extremality assumption. Put $H=-\log T$ on its finite-energy part.

Partition each spatial axis into intervals with integer lengths in $[b,2b]$, $b\ge4$, positions arbitrary and **fixed in time**. Keep the spatial links in the grid planes and time links on these planes, at all nonnegative times. Let $\mathcal W$ be the closed span in $\mathcal H$ of all continuous gauge-invariant finite readings of these links. If the spacing is $b$ on each axis the asymptotic retained link fraction is at most $9/(4b)$. As $\mathcal W$ is invariant under the self-adjoint $T$, it reduces $T$. There are absolute positive constants such that
$$
 \boxed{\displaystyle
    \mathbf1_{[0,\kappa)}(H)\mathcal H\ \subseteq\ \mathcal W ,
 \qquad
 \begin{cases}
    \kappa=c\exp(-C b^6) &\text{for every coupling},\\
    \kappa=c/b &\text{if } b^5\log(2+\beta)\le c_0\beta
                         \text{ and }\beta\text{ is large}.
 \end{cases}}                                                        \tag{1}
$$
Thus the whole orthogonal complement has transfer norm at most $e^{-\kappa}$. In particular every invariant vector is in the future wall space for **each** choice of the grid, also after delaying the start by an arbitrary finite number of rows. This includes spacings as large as desired at fixed coupling, using the first bound separately for each. It does not assert that the intersection contains only constants.

## 2. A bounded approximation on a finite set of tubes

Let $F$ be a continuous invariant reading with $|F|\le M$, time support in $[0,h]$ including all endpoints. Its other-than-wall links belong to $k$ spatial boxes. Write $F_t$ for its forward translate by $t\ge1$. There exists an invariant wall reading $f_t$ with $|f_t|\le M$ on just the walls of these boxes over $[0,2t+h]$ and the wall support of $F_t$, such that
$$
        \| T^t[F]-[f_t]\|^2_{\mathcal H}
                    \le C M^2 k \exp(-c t \rho_b).                    \tag{2}
$$
Here $\rho_b=e^{-C b^6}$ in the first case and $\rho_b=1/b$ in the second, in which require $t\ge C_0 b\log(2+\beta)$. If $k=0$ take $F_t$ itself. The constants are independent of $h$, the volume, and the functions.

Keep this finite wall list $W$. Let $\mathcal E$ contain everything except the $k$ tube interiors between times 0 and $2t+h$. Exclude the nonwall time links on all these steps and the nonwall spatial links on strictly intermediate rows of those boxes. In particular retain the nonwall spatial caps $C_-,C_+$ and $W$. Given $\mathcal E$ the interiors have the ordinary product of tube bridges at these caps and walls. This holds by the finite-range Gibbs identity, which passes to $\mu$ by continuity of each finite conditional integral and positivity of its denominator. Put
$$
       g=E_\mu(F_t\mid\mathcal E),\qquad f_t=E_\mu(F_t\mid W).
$$
The second is a bounded measurable reading. Approximate it in ordinary second norm by continuous functions of modulus at most $M$ and gauge average at all their vertices. Gauge invariance makes this an approximation to the same conditional mean. Reflected norm is at most ordinary second norm, so $[f_t]\in\mathcal W$.

Take independent draws given $W$, including both sets of exterior data. At fixed exteriors, the two central readings have conditional means $g,g'$. Apply the marks of [SC178i §§2–4](screen178i.md) separately in each tube, on $[0,t]$ and $[t+h,2t+h]$. On a tube with successes on both sides, use the first left success and the last right success. Exchange the two central stretches between the marked windows, including the output row of the left window and the input row of the right. End rows and intervening variables outside the two windows are paired as in SC. In a marked window the integrated marked mass is symmetric under either one-sided interchange. Other windows have both copies interchanged or both unchanged. A shared end row belongs to the exchanged stretch just once. In particular $h=0$ is allowed. With success on all $2k$ sides the transformation preserves the integral at the **same fixed exteriors** and reverses $F_t-F'_t$. Thus its successful part integrates to zero.

Bound the remainder by $2M$ times the sum of the conditional failure probabilities. Now average. Each copy has law $\mu$, so the estimate for $E p_i$ in SC applies per side. Indeed [TM138 (1)](tails138.md) passes to this limit on each finite list, as does [GT176i (1)](gauss176i.md) used with [CW124 (5)](tensor124.md) for the second range. Both exponential tests on the finite lists are bounded continuous functions at fixed parameters. They need hold only before conditioning. The marking estimates use only those marginal moments and the independent coins given the two paths. We obtain
$$
                  E|g-f_t|\le E|g-g'|\le C M k e^{-c t\rho_b}.
$$
The first inequality uses Jensen given the first exterior. The reflected copy of $F_t-f_t$ is $\mathcal E$-measurable, including its possible links on row zero. Pair it against $g-f_t$ to get (2). There is a factor counting only the boxes of the test, even when the surrounding volume is infinite. We use the average failure probability directly, with no operator estimate on a rare conditional event.

## 3. Passage to the whole spectral subspace

Let $Q$ be the orthogonal projection onto $\mathcal W^\perp$. By (2),
$$
 \int_{[0,1]} u^{2t}\,d\|E_T(u)Q[F]\|^2
            =\|T^t Q[F]\|^2\le C M^2 k e^{-c t\rho_b}.
$$
For fixed $F$ let $t$ tend to infinity. The spectral measure on the left has no mass at $u>e^{-c\rho_b/2}$. Bounded continuous future readings are dense. Their projections are dense in the complement, so the **same** exclusion holds on the entire complement with no amplitude hypothesis on a spectral vector. This proves (1). For any delay $n$, on a bounded low-energy interval in (1) the inverse of $T^n$ is bounded and preserves that subspace. Apply $T^n$ to approximations of the inverse image by wall readings to obtain the delayed assertion.

For a fixed physical energy ceiling $E$ and inverse spacing $m_\beta$, all lattice vectors of physical energy at most $E$ lie on this grid once $E/m_\beta<\kappa$. This is an exact statement at each such cutoff. For a separate support estimate take uniformly bounded readings in regions of diameter $O(m_\beta)$ in lattice units, with $m_\beta\to\infty$ and
$$
          b\{\log(2+\beta)+\log(2+m_\beta)\}=o(m_\beta)
$$
in the second range of (1). Their number of boxes is $O((1+m_\beta)^3)$. One can choose $t$ a sufficiently large constant times the left side, rounded up. The norm error in (2) tends to zero with temporal enlargement $2t=o(m_\beta)$ and spatial enlargement $O(b)$. On every bounded physical band the extra translation costs at most $Et/m_\beta$ times the norm. For the whole norm the translation cost also vanishes on readings with an existing positive physical buffer, by $\sup_{u\in[0,1]}u^{\lfloor a m_\beta\rfloor}(1-u^t)=o(1)$ for fixed $a>0$.

The excluded space can be trivial. The theorem does not give a positive lower bound on the excitation energy **inside** $\mathcal W$. It neither identifies a nontrivial continuum limit nor implies simplicity from the sparseness of each grid. See [GW178i](grids178i.md) on the shared signal carried by shifted grids.
