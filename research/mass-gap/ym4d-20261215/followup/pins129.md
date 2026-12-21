# PI129. A smaller range of rare Wilson events can carry a signal

21 December 2026. Working derivation on the pure isotropic four-dimensional Wilson SU(2) specification with probability Haar and cost $\beta(1-\operatorname{ReTr} U_p/2)$ per plaquette. Use [HW114i §§2–3](window114i.md), [MF114i](minimum114i.md), [PX114i](pins114i.md) and their cited inputs. Their tree estimates and stationary cell bounds remain premises. No empirical premise or independent verification.

## 1. Bounds

Set $J=\log(2\beta)$, $\beta\ge2$. In [PX114i (1)](pins114i.md), take arbitrary outer pins and all inner events of positive Haar mass in concentric cubes of integer radii $r<R$, $d=R-r$. The four-probability ratio there satisfies
$$
 \Gamma(r,R)\le C R^3\big[\beta/d^3+\beta^{5/32}J^{15/16}\big].       \tag{1}
$$
For the stationary cube versus remote exterior comparisons $P,Q$ of [LR114i (1)](likelihood114i.md), at each fixed $1<p<\infty$ and sufficiently large fixed separation factor for that $p$,
$$
 \log\|dP/dQ\|_{L^p(Q)}\le C_p W_m,\qquad
 W_m=\min\{\beta+m^3\beta^{5/32}J^{15/16},\quad
                  m^{32/9}\log^{10/9}(2m)\}.                       \tag{2}
$$
For a gauge-invariant event of mass $a$ in a box of widths $\le A m$ and a reflected pairing over at least $h m$ empty steps, fixed $A,h>0$, the normalized return satisfies
$$
      \mu(E\cap\theta E)/a\le C_{A,h}\exp(C_{A,h}W_m) a^{\sigma_{A,h}},
             \qquad \sigma_{A,h}>0.                               \tag{3}
$$
This decreases [VR127 (3)](visible127.md)'s uniform power $80/21$ to $32/9$. In particular **all** gauge-invariant raw second-norm units in that same future box at the stated clearance supported on events of probability $a\le\exp(-K_{A,h}W_m)$ have vanishing squared reflected norm, for a sufficiently large fixed $K_{A,h}$ as $m\to\infty$. Neither a fixed conditional mean bound on the remaining probabilities nor a mass gap follows.

## 2. The larger tile

Take
$$
 b_0=\lfloor c\beta^{1/8}J^{-1/4}\rfloor,\qquad 2\le b\le b_0,
$$
with an absolute sufficiently small $c$ and $\beta$ sufficiently large. In the tile of $b^4$ cells of [MF114i §2](minimum114i.md) keep **all** the prescribed tangential boundary links $\omega$, all the cell weights $w_f\in[1/4,1]$, minimum $m_\omega$ of the unscaled action $H$, and let $Z_t$ be the integral of $e^{-tH}$ at $t=\beta,\beta/2$. We prove the same estimate
$$
 -5t m_\omega/4-Cb^3\le \log(Z_t/G_t)\le -3t m_\omega/4+Cb^3,
 \qquad G_{\beta/2}/G_\beta=2^{d_b/2},\quad
 d_b=3[4b(b-1)^3-(b-1)^4].                                      \tag{4}
$$
Here $G_t$ is pin independent. A worst-case bound on every edge by the total action throughout the integral would cost too much.

Choose the nested tree of HW114i §2 with the pure boundary connected first (singleton endpoints and one interior interval on each axis). The cube can have any integer side since that construction uses truncated rectangles. All its cone fillings stay inside the whole cube. Gauge the boundary into this tree by a fixed frame change and integrate out the interior tree variables as in [TL114i §3](tilt114i.md). The other free links retain product Haar as reference. Let $\lambda=\sqrt t$. Write $X_e$ for the scaled principal logs, including the fixed boundary in that frame, $Z_f=\lambda(U_f-1)$ in quaternion coordinates and $F_f$ for the additive curl of $X$. Set $W=\|Z\|_w=\sqrt{2tH}$, with the weighted second norm on faces. Write $h_e$ for the HW step scale and $B=\max_e |X_e|/\sqrt{h_e}$. The additive variables can also be unrestricted real coordinates with the fixed scaled boundary logs.

For either $U=W$ on the group side or $U=\|F\|_w$ on the additive side, HW114i (2)–(4) give, when $U\le K b^2$,
$$
 B\le C U,\qquad
 \|Z-F\|_w\le C\lambda^{-1}(\sqrt b B U + b^2\log(2b) B^2).          \tag{5}
$$
The bound on $B$ puts all links in the chart since $\sqrt b B/\lambda=o(1)$ uniformly there. On the additive side exponentiate first to form $Z$. The derivative estimate in HW114i (3) uses the shorter pair of opposite links on each face. This is why the second term has a logarithm instead of another power of $b$. The bounded face weights alter only absolute constants. In this range $\lambda\ge c^{-4}b^4J/\sqrt2$.

Fix $K$ large before choosing $c$. Given any small $\eta>0$, take $c$ sufficiently small. Then (5) gives
$$
 |W^2/2-\|F\|_w^2/2|+|\log \mathcal J|\le \eta(B^2+b),   \tag{6}
$$
where $\mathcal J$ is the product of squared sine-over-argument Jacobians on the free coordinates. Indeed the right side of the second inequality of (5) is $O_K(c^4)U$ since $B\le CU$. Multiply it by $C U$. The resulting first term is at most $C_K c^4\sqrt b\, B$, the second at most $C_K c^4 B^2$. Use Young's inequality and decrease $c$ once more. The Jacobian log costs at most $C b^5 B^2/\lambda^2$, absorbed by decreasing $c$.

In the affine Gaussian write $F=D X_{\rm free}+v$, with the other logs fixed. The map $D$ is injective by (5)'s linear chord bound (homogeneous, so valid without a size restriction). Let $q$ be the minimum of $\|F\|_w^2/2$. The unconstrained Gaussian integral in these coordinates, including $(2\pi^2 t^{3/2})^{-d_b/3}$, is $G_t e^{-q}$ with the same $G_t$ as for zero pins. It has the ratio in (4). In fact
$$
          \log G_t=-\tfrac12 d_b\log t+O(b^4).
$$
The weighted Gram determinant of $D$ is at most $C^{d_b}$ by bounded incidence and at least $4^{-d_b}$ by Cauchy–Binet on one nonzero integer minor before weighting.

**Crude upper with the same power.** For every pin and $u\ge1$, $Z_u\le(Cu^{-3/2})^{d_b/3}$. To see this bound only, use the vertical tree from the bottom through the interior vertices. This is a change of variables in the integral, with the same pins and normalized interior gauge volumes. Leave the final vertical link into the top free in each interior column. Keep one top vertical plaquette per such link pointing towards its neighbor with first horizontal coordinate one less. Integrate these links in decreasing order of that coordinate. At the step of integration a link belongs to only its own remaining selected face, with the link at coordinate zero fixed by the side wall. Next, for each free horizontal link keep its vertical plaquette down to the preceding slice. Integrate in descending height. These faces do not use the top vertical chords. Every selected face gives at most $Cu^{-3/2}$ by Haar invariance and the $SU(2)$ angle density proportional to $\sin^2\theta$ with $1-\cos\theta\ge2\theta^2/\pi^2$. All omitted weights are at most one. The count is $(b-1)^3+3b(b-1)^3=d_b/3$. In particular for any fixed $0<\alpha<1$, $Z_{\alpha t}/G_t\le e^{C_\alpha b^4}$ for large $\beta$.

Return to the nested tree. Under the normalized affine Gaussian, $B\le C\sqrt q+B'$ where
$$
          \Pr(B'>z)\le C b^4 e^{-c_1 z^2}.
$$
Indeed the weighted face fluctuation is a standard Gaussian projected onto the weighted range of $D$. Each centered coordinate divided by $\sqrt{h_e}$ is a linear functional of that fluctuation of norm at most $C$ by the homogeneous additive chord bound. Use the three components and a union bound. Thus $E e^{\eta B^2}\le C b^4 e^{C_1\eta q}$ for sufficiently small $\eta$. No independence of the edge fluctuations is needed.

If $t m_\omega\le K_0 b^4$, take $K$ much larger than $\sqrt{K_0}+1$. Use (6) at the group minimum and then the additive minimum, in that order. The first puts $q\le (1+C\eta)t m_\omega+\eta b$, hence the second lies in range for sufficiently large $\beta$. It gives $t m_\omega\le(1+C\eta)q+\eta b$. For the upper integral use (6) on $W\le K b^2$ and the Gaussian exponential moment, extending the resulting upper integral to all free coordinates. The omitted integral is at most $e^{-K^2 b^4/4}Z_{t/2}$. For the lower integral restrict to the Gaussian event $\|F\|_w\le K b^2$, $B'\le C'\sqrt{\log(2b)}$ of probability at least $1/2$ by the projected Gaussian second moment and the tail above. This event is inside the principal chart, so (6) applies in the opposite direction. Choosing $\eta$ small gives (4) with room to spare. All constants used to absorb the omitted Haar integral can be fixed by first bounding $\log(Z_{t/2}/G_t)$, $\log(Z_{t/8}/G_t)$ and $|\log G_t+(d_b/2)\log t|$ by $C b^4$, then choosing $K_0$, then $K$.

If $t m_\omega>K_0 b^4$ use $Z_t\le e^{-(7/8)t m_\omega} Z_{t/8}$. For the lower, in tree gauge restrict the $d_b/3$ free chords to caps of radius $t^{-1/2}$ about a minimizing fill. Facewise chord triangle and $(x+y)^2\le(9/8)x^2+9y^2$ cost at most $9t m_\omega/8+C b^4$ in action. The log cap volume is $-(d_b/2)\log t+O(b^4)$. Take $K_0$ sufficiently large for both sides. This proves (4) for every pin including highly frustrated ones.

## 3. Propagation with the correct sizes

Use (4) in MF114i (4)–(7). For clarity, at the two couplings the pressure is $b^{-4}\log G_t+O(J/b)$ by conditioning on walls, restricting the lower walls to caps and extending by the identity. At fixed tile boundaries the conditional moment of half the scaled energy is at least $2^{d_b/2}\exp(\beta m_\omega/8-Cb^3)$ by (4). The stationary cell moment upper of TL114i (3) cancels this same factor for every complete tile. The log cost of the joint minimum estimate is $C b^3 J$ per tile. The remaining layers in a band of width $L\ge b^2$ cost $O(bR^3)$ cells, within $O(R^3 L/b)$.

For (1) take $b=b_0$, $\epsilon=J/b$. The short-strip part of [PX114i (4)–(5)](pins114i.md) still holds for $L<b^2$ because $b^8 J\le\beta$. The long-strip argument just proved uses the same tiling and [SG114i](surface114i.md)'s interpolation. Thus PX114i (6) and its induction hold unchanged, with
$$
              \epsilon(\beta/\epsilon)^{1/4}
                   \asymp \beta^{5/32}J^{15/16}.
$$
This proves (1). The stationary marginal lies between the extreme pins, giving the first price in (2).

For the second price set $\beta_*=m^{32/9}\log^{10/9}(2m)$. Through $\beta_*$ use (1) since $m^3\beta_*^{5/32}\log^{15/16}(2\beta_*)=O(\beta_*)$. From $\beta_*$ through $m^9$ take **instead** $b=\min(b_0,\lfloor\sqrt m\rfloor)$. Now $m\ge b^2$ as required by MF114i §4, including where $b_0^2$ would exceed $m$. Averaging its disjoint annuli and charging the common conditioned field once gives the log moment bound
$$
 C_p m^4 J/b\le C'_p(m^4\beta^{-1/8}J^{5/4}+m^{7/2}J)=O_p(\beta_*).
$$
Above $m^9$ use [HW114i (1)](window114i.md) and [RR114i (1)](rare114i.md) since $\sqrt\beta/(m^4\log^2(2m))\to\infty$. This gives (2). Bounded couplings follow from (1) by the elementary outer-face bound.

Apply (2) at order four and Hölder on the product law to two unit readings of support $a$, whose $4/3$ norms are at most $a^{1/4}$. At the larger separation the reflected pairing costs at most $e^{CW_m} a^{1/2}$. Interpolate to clearance $h$ by spectral log convexity with raw contraction at zero, using the actual positive time transfer with both spatial half weights, all temporal transports and the Perron normalization. This proves (3) and the raw-unit assertion.

**Decision.** In [BR128](bridge128.md) at fixed box and clearance omit masses below $\exp(-K_{A,h}W_m)$. Concentrate on the intervening masses through $w/S^2$ under OC128's heat premise. A rare binary mode with polynomially small probability and rate tending to zero passes the allowance (3) while surviving. The same allowance accepts a fixed positive rate. Improving only the power in (2) cannot separate them. A bias in the Gaussian tree estimate or failure of the stationary cell moment would invalidate this narrowing. [Diagnostics](pins129.py) test the balances and the cost of omitting the tile truncation. Compare Sourav Chatterjee, [Theorem 2.3, p. 5](https://arxiv.org/pdf/1602.01222#page=5), on a four-dimensional weak-coupling $U(N)$ free-energy asymptotic. No arbitrary-pin estimate is imported from that result.
