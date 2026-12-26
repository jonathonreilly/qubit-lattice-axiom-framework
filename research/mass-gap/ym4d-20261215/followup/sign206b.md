# SS206b. Slow signs on actual sparse Wilson walls

26 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261226-206b. Same-family working argument. Use exactly the isotropic four-dimensional Wilson SU(2) law, probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$, both spatial halves, all temporal links integrated with the stated restrictions, and actual Perron normalization of [SW205b](walls205b.md). The example concerns an individual conditional reading. Its probability under the prescribed square-root weighting is also estimated below.

## 1. A repeated record with a slow cap

Use the sparse walls and scales of SW205b §§1 and 5. Take a small open geodesic ball $D$ of radius $a$ about the identity with $2a\le h$ and $4a<\pi/2$. Use $D,-D$ as two leaves with common parent $D\cup(-D)$, completing the rest of the alphabet by intersecting small cubes with the complement. This costs at most two extra bits, and is fixed at each cutoff independently of $B,L$. It is a choice among allowed binary trees. The parent can be disconnected.

Choose a spatial vertex $x$ on the first layer of an interval in **each** spatial direction. Call the six unoriented spatial edges incident there the star, indexed by $j=\pm1,\pm2,\pm3$. Use them at every time. Every spatial plaquette containing a star edge contains exactly two, incident along different axes. Their bases and every other link base on this plaquette agree with $x$ in the unused spatial coordinate, including on wraps. Every temporal plaquette containing a star edge contains the corresponding star edge at the next or preceding time, and all bases agree with $x$ in both unused spatial coordinates. In particular **all links of all these faces are present on the sparse walls**.

Start with the complete temporal lines of [lines205b](lines205b.md). Require the temporal links in the indicated faces to have cell $D$ and do the same for the nonstar spatial links there. Read the star edges only to the common parent. Repeat each constraint at the two lifts. Earlier observations elsewhere can give any positive-measure single-link cells. This is a positive-probability prefix. The next bit splits $D$ from $-D$ at one star edge $j$ on times $0,B$. It is exactly the cap $\operatorname{Tr}u/2\ge1/2$ on that parent.

Put $J=\beta\cos(4a)$, $p=\tanh J$. With absolute constants for large $J$,
$$
   \rho\ \ge\ p^{24}(1-C(1-p)^6)^B
          \ \ge\ c\exp(-C' B e^{-12J}).                            \tag{1}
$$
In particular for any logarithmic running with $\liminf \beta/\log m>1/12$, choosing $a\le h/2$ on SW205b's physical scales makes $m e^{-12J}\to0$. No single positive physical exponential upper on **every prefix** can hold there. First fix large $m$, then send $L$ to infinity with $B\sim C_*m\log L$. No event of probability zero is used.

**Proof.** Write each of the $12B$ star variables uniquely as $\sigma_{jt} U_{jt}$ with $\sigma_{jt}=\pm1$ and $U_{jt}\in D$, using the positive link orientation. Reversing a link does not change its sign. Given the $U$'s and all nonstar variables the signs have a zero-field Ising law. Every face involving them gives exactly the product of its two signs, with coupling $\beta$ times the real quaternion part of the sign-stripped product. This is at least $J$ by the triangle inequality on the group. The graph is a cycle of $2B$ layers with the twelve edges of the complete tripartite graph $K_{2,2,2}$ within each layer, and six parallel temporal columns between successive layers including the wrap. The two lifted signs are **not** tied. Global sign reversal gives marginal $1/2$ for the bit, so $\rho$ is the mean product of its two signs.

Use the Edwards–Sokal construction as in Geoffrey Grimmett, [The Random-Cluster Model, pp. 7–9](https://arxiv.org/pdf/math/0205237#page=7). For clarity, factor each Ising weight, apart from a constant, as $(1-p_e)+p_e1_{\sigma_i=\sigma_j}$, $p_e=1-e^{-2J_e}$. Select the equality terms as open bonds. Given the bonds each component has an independent fair sign, so the product mean is the connection probability. The bond weight includes two per component. Conditional opening probabilities are either $p_e$ or $p_e/(2-p_e)\ge p$, according as the endpoints are already joined without the bond or not. Revealing successively by uniform coins thus dominates independent bonds of probability $p$. This argument allows every $J_e$ to depend on the fixed sign-stripped field.

In independent percolation use just layers $0$ to $B$. Require all horizontal edges at the endpoints open. On every six consecutive layers among $0,\ldots,B-1$, together with their six sets of outgoing temporal edges, require at most five closed bonds. Each window has 108 bonds and fails with probability at most $\binom{108}6(1-p)^6$. Increasing events are positively associated for independent coins, by induction conditioning on the last coin and taking the covariance of the two increasing conditional probabilities. Thus the intersection has probability at least the first bound of (1) for $B\ge6$. Every six consecutive layers in the tested range contain one with all its horizontal edges open. Gaps between successive such layers including endpoints are at most six. Across each gap at least one of the six columns is intact since the gap lies in a window with at most five failures. Connectivity within the intact layers gives the required path, and averaging the sign-stripped variables proves (1).

## 2. A wall with bounded loss of correlation at all long periods

The following extension uses the transverse plane suggested by the lead. Take **all** direction-one links starting at the last layer $x_1=a_0$ of one spatial interval, at every time. Every face containing one has exactly two, parallel across one step in direction two, three or time. Every base in those faces has first coordinate $a_0$ or $a_0+1$, both wall layers. Use the same parent $D\cup(-D)$ on all chosen links, and $D$ on every other link of those faces after the temporal stage. The sign graph is now the nearest-neighbor torus of lengths $(s,s,2B)$ with no field and the same lower coupling $J$. The covariance of a sign with its opposite-time sign again equals the averaged connection probability. It suffices to use independent bonds of probability $p$ on the two-dimensional subtorus of lengths $(s,2B)$ at fixed third coordinate.

Already the window argument in §1 on any $k$ consecutive transverse positions, retaining a path of $k-1$ horizontal edges per layer, gives
$$
    \rho\ge p^{2(k-1)}
      \left(1-\binom{k(2k-1)}k(1-p)^k\right)^B                      \tag{2}
$$
for $s,B\ge k\ge2$ and positive bracket. Use windows of $k$ layers with at most $k-1$ failures. Taking a sufficiently large **fixed** $k$ covers every $\beta\asymp\log m$.

In fact there are absolute $J_0$ and $c_0>0$ such that for $J\ge J_0$ and $s\ge B\ge 8$,
$$
                           \rho\ge c_0.                              \tag{3}
$$
Here is a finite contour proof. If the two vertices are disconnected, the edge boundary of the open cluster of the first consists of closed bonds. Its dual is an even graph since there are evenly many changes around every square. Split it into edge-disjoint simple cycles. A fixed straight path of length $B$ between the two vertices crosses the boundary an odd number of times, so it crosses one such dual cycle oddly. For length $l<B/2$ the cycle lifts to a closed polygon in a box with widths at most $l$, whose projection is injective. Its disk contains one of the two vertices by crossing parity. There are at most $C(l+1)^2 3^l$ candidates by choosing a starting dual vertex within that distance of an endpoint and counting nonbacktracking paths. For $l\ge B/2$ start at a crossing of the fixed path, giving at most $CB3^l$ candidates irrespective of the transverse side. Every specified simple cycle costs $(1-p)^l$ by independence. The union bound is smaller than $1/2$ for all $B\ge8$ once $3(1-p)$ is sufficiently small, since $B\le 2l$ in the second sum. This proves (3). In particular the obstruction to a uniform estimate occurs even at a **fixed** sufficiently large coupling. This is not an assertion of long range order under unconditioned Wilson weights.

## 3. Why the bad parent does not decide the mean

Flip by independent center gauges $\epsilon_t$ at $x$ repeated with period $B$. Only the signs of the temporal cells there change, by $\epsilon_t\epsilon_{t+1}$, because every star cell is still $D\cup(-D)$. There are $2^{B-1}$ distinct equiprobable images under the actual prefix weighting $q\propto\sqrt W$. Consequently the initial event, even allowing arbitrary earlier outcomes off those faces, has $q$ mass at most $2^{1-B}$. If instead earlier observations are only plaquette classes, or only adjoint link values, separate center gauges at each observed vertex keep them invariant. The raw cap reduces to a fair sign on the indicated star parent, and those signs are then independent at the lifts. This last statement does not address a gauge-invariant cap on a completed loop.

A stronger bound also pays for a union over **all** center choices. Given every other prefix label, suppose one link has been completely recorded by a common partition with cell diameters $\le h$. For any union $E$ of its cells,
$$
       q(\text{label lies in }E\mid\text{other labels})
           \le C(1+\beta)^{3/2}e^{6\beta h}\,\mu_{\rm Haar}(E).     \tag{4}
$$
Indeed freeze all remaining links under the posterior imposing the other labels only. The two target links share no plaquette and their conditional densities $f,f'$ are normalized exponentials of linear forms on $S^3$ of lengths at most $6\beta$. For each cell $C_i$ put $r_i=(\int_{C_i}f\int_{C_i}f')^{1/2}$. The conditional $q$ masses are proportional to $\|r_i\|_2$ under this single posterior. Pointwise
$$
 r_i\le e^{6\beta h}\int_{C_i}\sqrt{ff'}
 \le e^{6\beta h}C(1+\beta)^{3/2}\mu_{\rm Haar}(C_i)\sum_j r_j .
$$
For the first inequality use the maximal variation of each log density on the cell. For the second, normalized $\sqrt{ff'}$ is another such exponential, bounded above by $C(1+\beta)^{3/2}$ by integrating over a ball of radius $(1+\beta)^{-1/2}$ around its maximum. Also $\int\sqrt{ff'}\le\sum r_j$. Taking second norms and using the triangle inequality proves (4). The identical argument works for a specified union of small cells even if other cells are larger.

Iterate (4) on the $B$ completely displayed temporal links at $x$. Even allowing either $D$ or $-D$ at every time, the mass is at most $[C(1+\beta)^{3/2}e^{6\beta h} a^3]^B$. At logarithmic running this is negligible for the physical test. For the plane one may apply (4) to any complete temporal line at either endpoint of a chosen edge. Both estimates concern the prescribed square-root parents. They do not replace those parents by ordinary unconstrained samples.

**Exact cancellation on a symmetric schedule.** Choose all final temporal cells paired under multiplication by $-1$ and every currently displayed star parent invariant under it, for example antipodal pairs of small cells. Make a gauge change at $x$ equal to one on the first half and $-1$ on the second. Both temporal seam labels at $x$ change to their opposite cells together. No other earlier labels change. The two parent weights are equal, but only the second queried sign changes. Thus the full $q$ mean of $\rho$ at the first sign split is zero when each paired parent splits into a cell and its opposite. The actual doubled log cost is nonpositive by [SW205b (2)](walls205b.md). The same argument works for any cut of spatial vertices across which all earlier spatial labels are center invariant, with all temporal seam cells paired. Apply the gauge in the second half at the entire vertex set on one side. Two parallel layers of the plane example can form such a cut, with two disjoint sign graphs since a plaquette's direction-one edges always have identical first base coordinate. One nonseparating plane alone need not be such a cut. This distinguishes signed averages from claims on every individual raw prefix.

**Decision.** A uniform bound on all sparse prefixes fails already in the supplied model. Keep the weighted aggregate, or use the [one-row test](cap206b.md) whose pins do not include these temporal records. Neither the sparse weighted upper nor the physical gap follows. [Finite checks](sign206b.py) address the face list, the sign law, the window geometry and the repeated center transformations.
