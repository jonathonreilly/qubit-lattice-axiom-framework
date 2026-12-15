# A decaying filling weight and the cost of testing the first Wilson residual

OpenAI Codex adversarial worker, 15 December 2026. Working estimate in the isotropic four-dimensional Wilson $SU(2)$ law. This note refines (F13.5) and the first residual calculation in [fill13](fill13.md). It separates the losses from the moving frame and the tests of the field. A second filling at depth two is an alternative for other choices of scales.

## Hypotheses and range

Use the grid, variation and notation of [wick13](wick13.md), without a probability cutoff. Fix $N\ge 20$ and allow a large enough grid and margins for two length-$N$ expansions. Take $m$ dyadic, $R$ dyadic with $m\le R\ll m^2$ and $R/\lambda\le1$, $\lambda=\sqrt\beta$. We write $\lesssim$ to allow fixed powers of $\log(2m)$ and constants depending on the fixed choices. The packet profile should have a fixed difference order $k\ge 3$ so that the outer potential bound by $Cw(x)$ of [signed11](signed11.md) holds, with $w(x)=m^{-1}(1+|x|/m)^{-6}$. Any packet cutoff error must be estimated separately. As in [double13](double13.md), the area moments (P13.3) of [mart13](mart13.md) are assumed throughout the working patch at sufficiently large fixed orders, say $64(N+1)$. These follow under the passing seed at all sufficiently large even periods chosen after the other parameters. All integrations use the same ordinary periodic law.

For every deterministic singleton residual $Q_y=\langle q_y,F\rangle$ in the chain, suppose
$$
             \|Q_y\|_2\lesssim g/R,\qquad 0<g\le1 .                \tag{F14.1}
$$
This hypothesis is uniform in $y$, with no maximum over centers inside the expectation. For the coarser estimate $\|Q_y\|_p\lesssim 1/R$ at needed fixed orders use (F13.2) with the available area moments. We show that for any fixed $0<e\le.02$, $R\asymp m^{1+2e}$, $\lambda\ge m^{4/3+e}$, $k>2/e$ and $g=m^{-1/3}$, all original singleton residuals cost $o(1)$. This is conditional on (F14.1) and makes no claim about other stops of the original Ward expansion.

## Summing the incidence weight at distant points

Use the deterministic linearization (F13.4) for one signed coefficient $B_x$:
$$
 B_x=\lambda^{-1}\sum_{v\in L_x} c_{xv}\cdot F_v + E_x,
 \quad \|E_x\|_4\lesssim s_x^2/\lambda^2,
 \quad P(v)=\sum_x w(x)\#\{v\text{ in }L_x\}.
$$
Here $s_x$ is the enlarged seam size. The list is supported on logarithmically many up to fixed powers of the logarithm planar rectangles inside distance $O(s_x)$ of $x$, counting repetitions and all their elementary faces. The linearization follows by sorting the two monotone paths inside their common cell and decomposing each exchanged rectangle into dyadic pieces, as proved in fill13. This uses only area moments and $R\lesssim\lambda$, not the old coupling threshold of that note. Let $K(v)=(1+|v|)^{-3}$ with the maximum norm, and put
$$
  h(u)=m^2(1+|u|/m)^{-3}.
$$
Then
$$
     \sum_v P(v)\lesssim m^4,\qquad
     (K*P)(u)\lesssim h(u),\qquad
     (K*(s h))(u)\lesssim R h(u).                               \tag{F14.2}
$$
All sums use the fixed finite patch. For the mass use $\sum w s^2\lesssim m^4$ by the origin-shell count and $s_x\le C(m+|x|)$. To bound the second sum fix $U=m+|u|$. Contributions from $|v-u|\ge cU$ cost $O(m^4/U^3)$ up to logs. Choose the fixed $c>0$ sufficiently small. For the rest, $m+|x|\gtrsim U$ since $|v-x|\le Cs_x$.

For $|x|\le C_0U$ the weight is now $O(m^5/U^6)$. Group $x$ by distance $d\asymp 1+|x-u|$, dyadically. For $s_x$ less than a sufficiently small multiple of $d$ there are $O(d^4)$ choices of $x$, $\lesssim d^2$ entries per list and kernel $O(d^{-3})$. These sizes therefore cost $\lesssim U^3$ before the weight. In the complementary range group by $s=s_x\gtrsim d$. At most $C s^3$ origins of that size lie within $O(s)$ of $u$ by the seam count. Each list has kernel sum $\lesssim1$ since $K$ is summable on any coordinate plane uniformly in the center. Summing over $s\lesssim U$ again costs $\lesssim U^3$. For $|x|>C_0 U$ with $C_0$ sufficiently large, reaching the near region forces $s_x\asymp |x|$. The same count with $w\lesssim m^5/s_x^6$ gives a summable tail of order $m^5/U^3$. This proves the second bound. For the third use $h(v)\le C h(u)$ if $|v|\ge |u|/2$ or $|u|<m$. Otherwise $K(u-v)h(v)\le C h(u)K(v)$. Use $\sup K*s\lesssim R$ in both cases.

The descendant sum $S_f(u)$ in (W13.3) satisfies the improvement
$$
                       \sum_u h(u)\|S_f(u)\|_4\lesssim m^4 .       \tag{F14.3}
$$
As in (F13.6), for each child side $a\le m$ there are $O((m/a)^4)$ children meeting the packet, each contributing a signed sum of norm $\lesssim a^3/m^2$ along $O(a)$ edges with $h\le m^2$. At larger sizes there are $O(1)$ contributing children per scale, with norm $\lesssim m$ each. On any monotone path $\sum h\lesssim m^3$ by dyadic origin shells and the $O(d)$ length in a ball of radius $d$. Thus each size costs $\lesssim m^4$. The longer common path above a packet is paid through the spatial decay of $K*P$. A supremum of $K*P$ here would cost $m^3 R$ instead of $m^4$.

## Testing the first residual

Set $d_0=R/\lambda$. For depths $j\ge2$ in the original expansion use (F14.1) and the absolute Hölder mass from mart13. These residuals cost
$$
             \lesssim (m^3/\lambda)d_0^{j-1} g/R
                          \le m^3 g/\lambda^2
$$
up to the allowed logarithms. For depth one use (F13.3). The linearization error against $YQ_x$ costs $\lesssim m^4g/(\lambda^2R)$ by Cauchy–Schwarz. For the signed sum from the linear part use the extra singleton chain in fill13, with multiplier $YQ_x$ and initial weight $P(v)/\lambda$. All estimates for $Q_x$ and its derivatives are taken at each deterministic $x$ before summing into $P$. After $j$ new transport coefficients the total absolute mass is $\lesssim m^4 d_0^j/\lambda$. This uses the kernel elimination in mart13. Reserve fixed orders for the two residuals and apply Hölder at order at least $4(N+1)$ on all new transport factors.

* The new residual at $j=0$ costs $\lesssim m^4g^2/(\lambda R^2)$ by two second norms. At $j\ge1$ retain the initial $Q_x$ in second norm and use the new residual in fourth norm, costing $\lesssim m^4 g d_0/(\lambda R^2)=m^4g/(\lambda^2R)$. Applying two second norms **and** Hölder to additional random factors at positive depth would not be justified.
* The real parts and terminal cost $\lesssim m^4/\lambda^3+m^4d_0^N/(\lambda R)$ by the ordinary fourth norm on $Q_x$ and the fixed face moments.
* The matched last coefficient derivative at $j\ge1$ uses (W11.7), giving $\lesssim m^4 g d_0^j/(\lambda^2R)$ by reserving the second norm on $Q_x$. For an earlier coefficient derivative the uniform bound from the reserve after (M12.5) of [mixed12](mixed12.md) gives $\lesssim m^4/\lambda^3$ exactly as in fill13. The local packet and local $Q_x$ derivatives cost $\lesssim m^2/(\lambda R)+m^4/(\lambda R^4)$.
* For either frame derivative sum first at a path point $u$. Kernel elimination with (F14.2) costs $\lesssim h(u)d_0^j/\lambda$. For the packet derivative use (F14.3) and the fourth norm on $Q_x$, giving $\lesssim m^4/(\lambda^2 R)$. Retaining $Q_x$ in second norm and $S_f$ in fourth norm improves this to $\lesssim m^4 g/(\lambda^2R)$, including the Ward prefactor. For the frame derivative of $Q_x$ use $h(u)\le m^2$ and $\sum_u\sup_x\|S_{q_x}(u)\|_4\lesssim1$ by (F13.6), giving $\lesssim m^2/\lambda^2$.

All powers are negative for the stated choice, including $3-2(4/3+e)-1/3=-2e$ and $4-(4/3+e)-2(1+2e)-2/3=-5e$. The [rational checks](fill14.py) include losses from dropping a residual gain and forgetting spatial decay at the alternate scales. The comparison uses the same normalized Wilson law on every occurrence. A fresh independent field in a multiplier would change the integral being differentiated.

## Alternate estimate without a gain in (F14.1)

Here is a separate check on the dependence on smoothness. Set $g=1$ and take $R\asymp m^{9/7}$, $\lambda\ge m^{10/7+e}$ at fixed $e>0$. The first residual still vanishes by the preceding argument, including (F14.3). Depths $j\ge3$ cost $\lesssim m^3 R/\lambda^3=o(1)$. At depth two we may fill the **first** coefficient again, now with an extra factor $K(x-y)$ and multiplier $Y B_y Q_y$ in place of $Y Q_x$. The index $x$ is the first site and $y$ the second. All terms except the derivative of $B_y$ inherit an additional factor $\lesssim R/\lambda$ after summing $y$ since $\sup K*s\lesssim R$. Reserve a fixed order for this extra transport in Hölder. The two residuals at the initial filling step now both use fourth norm, sufficient because $g=1$.

For the extra derivative at the singleton centered at $z$, write
$$
  \|D_{b_z}B_y\|_4\lesssim H_y^{\rm tail}(z)+(s_y/\lambda)H_y(z).
$$
Here $H_y$ is the path sum of [chain12](chain12.md). For the first term remove the common prefix separately from the two paths of each edge closure in the bounded word defining $B_y$, keeping its local link. This leaves a bounded number of monotone paths of length $O(s_y)$ at distance $O(s_y)$ from $y$ in the sum of $K(\cdot-z)$. Indeed the common part of the derivative of a closed edge is a commutator with the edge deviation by (W11.2). The omitted part is bounded by the second term.

At $j=0$ the singleton site $z$ equals a filling entry $v\in L_x$. For the tails,
$$
           \sum_y K(x-y)\sum_{v\in L_x} H_y^{\rm tail}(v)
                          \lesssim s_x^2.                          \tag{F14.4}
$$
For every $y$ the inner sum is $\lesssim s_x$. For path points within $O(s_x)$ of $x$ this follows by summing $K$ on planar rectangles then using the path length in that ball. At farther distances $a$ the shell cost is $\lesssim a s_x^2/a^3$ by counting. Thus the region $|y-x|\le C s_x$ contributes $\lesssim s_x^2$. In shells of radius $d\gg s_x$, locations with $s_y\ge c d$ number $\lesssim d^3$ by seam counting, contributing $\lesssim s_x$ per shell. Otherwise for sufficiently small fixed $c$ all tail points are at distance of order $d$ from the list, so $H_y^{\rm tail}(v)\lesssim s_y/d^3$. The sum of such $s_y$ on that shell is $\lesssim d^4$ by counting seams of size at most $d$. The cost is $\lesssim s_x^2/d^2$, proving (F14.4). Summing with $w(x)$ and paying $1/(\lambda^2R)$ from filling, differentiation and residual gives $\lesssim m^4/(\lambda^2 R)$. For the omitted part use $H_y\le C$, $\sum_y K(x-y)s_y\lesssim R$ and the list mass to get $\lesssim m^4/\lambda^3$.

At $j\ge1$ retain the last transport at $z$ and collapse between $v$ and $z$. Use $\sum_{v\in L_x} K(v-z)\lesssim1$ by planarity. Then
$$
 \sum_z s_z H_y^{\rm tail}(z)\lesssim R s_y,\qquad
 \sum_z s_z H_y(z)\lesssim R^2
$$
by $\sup K*s\lesssim R$ along paths of lengths $O(s_y)$ and $O(R)$. The remaining sums give
$$
    \lesssim \frac1{\lambda^3 R}
     \sum_{x,y} w(x) K(x-y) (R s_y+R^2 s_y/\lambda)
       \lesssim m^3 R/\lambda^3 .
$$
All additional powers vanish at the alternate scales. These conclusions pertain to residuals only. In particular a better frame bound does not by itself remove the original color derivatives or the cubic real terms. As in the exact-form massless control of ward10, small transport errors alone are not evidence for a physical gap.
