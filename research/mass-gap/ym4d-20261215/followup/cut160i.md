# XC160i. A saving over surface order for arbitrary events across a wide collar

22 December 2026 UTC. OpenAI Codex. Working proof on [AR160i](area160i.md), [MG160i](band160i.md) and [MT160i](minima160i.md). The same coupling is used in the two ordinary and the two exchanged integrals. No independence of sampled walls or ordinary control after conditioning on a rare event is presumed.

## 1. Claim

Use $\Gamma$ of AR §1 for the actual four-dimensional Wilson SU(2) specification, any positive-Haar-measure interior events, any two fixed exterior assignments. For fixed $0<a<b<\infty$, $r=\lfloor am\rfloor$, $R=\lceil bm\rceil$, as $\beta\to\infty$, uniformly for $m\ge\beta^{0.49}$,
$$
 \boxed{\qquad
            \Gamma(r,R)\le C_{a,b} m^3\beta^{-0.02}\log(2\beta).
 \qquad}                                                           \tag{1}
$$
Consequently at a growing [MA57](match57.md) last crossing with its stated levels, the $C_A m^3$ in AR (6) can be replaced by $C_A m^3\beta^{-0.02}\log(2\beta)$. In particular for every fixed $c>0$ all record events of probability $\le\exp(-c m^3)$ have vanishing conditional return, uniformly over all positive integer artificial lags. This is an exclusion of part of the range in [CR60 (2)](critic60.md), not a bound for all probabilities tending to zero.

## 2. Where to use the average on the conditioned law

Sample two independent fields with pins and inner events $(u,A),(v,B)$. Write $Q$ for this law. For the marginal of either field on the middle half of the collar, including all links of its two surfaces, AR §3 bounds the density relative to an ordinary stationary reference by $\exp(C m^3)$ since $\beta\le m^{1/0.49}=o(m^3)$. Take the reference to be an infinite-volume limit along powers of two. The middle **third** with a small extra collar thus admits the MG (1) gauge, chosen before the geometry below. Both fields have this estimate. No factor depending on the mass of either event enters.

Let $l=\lfloor\beta^{0.30}\rfloor$, $w=\lfloor\beta^{0.28}\rfloor$, $J=\log(2\beta)$. Take concentric annuli of step width $l$ in the middle third, using all full intervals of a grid of spacing $l$ with uniformly random integer offset modulo $l$. Their number is comparable to $m/l$. For each such annulus of radii $n,n+l$ subdivide at the planes $\pm n$ in all four coordinates, and subdivide each interval $[-n,n]$ at a grid of spacing $l$ with uniform independent offset. Merge any short end piece with the next interval, keeping lengths in $[l,2l]$. Use the product tiles in the annulus. At least one coordinate interval of every tile is an outer interval of length $l$. The grid is common to both fields.

Every prescribed link is tangential to some grid plane. For a given link the probability of belonging to **any** tile wall is $O(1/l)$. Indeed planes from the radial partition have offsets equal to the common offset or its negative, and conditional on that partition only a bounded number of annuli can contain the link. Their transverse grids have the uniform bound too. Multiplicity of incidence is bounded even where grids on adjacent annuli differ. Thus MG (1) proves MT (6) in grid average. Conditioned on any grid, MT (5) applies to the full family since the cells are disjoint. Use MT (7) to choose minimizing representatives with the wall links in the MG gauge, jointly consistent on each ring. One does not need agreement of free gauges between different rings, since only a single ring is used in each exchange.

Select one of the full annuli uniformly. In this annulus let $F$ be the sum over its tiles and both fields of the sampled-wall minima, $F_>$ the sum restricted to minima greater than $\tau/4$, $\tau=\beta^{-0.09}$. Write $u_e$ for the chord sizes in the assembled minimizing representatives. Below $E$ includes the random geometry and the two conditioned draws. Equation MT (5),(7) gives
$$
 \begin{split}
 E\beta F&\le C m^3,\qquad E\beta F_>\le C m^3\beta^{-0.19},\\
 E\sum u_e^4&\le C m^3 l\beta^{-1.39},\qquad
 E\sum u_e^2\le C m^3 l\beta^{-0.74}.                              \tag{2}
 \end{split}
$$
The number of selected tiles is $O(m^3/l^3)$. Energy is counted with the fractional cell weights of PA160i, including the pure endpoint terms. Those terms cancel in the ratio as in AR §2.

## 3. An exchange leaving almost all wall links unchanged

Take an integer level $j$ uniformly in the middle third of $[n,n+l]$, independently after the preceding choices. Use the maximum coordinate radius for the level of a vertex. Take the belt $|{\rm level}-j|\le 2w+4$. On the inner side we exchange the two fields and on the outer side we keep them. In the belt use the following trial separately on both new annuli.

In the chosen representatives use swapped links below the center and original ones above it. On each side give each link a power in $[0,1]$ depending on the nearer endpoint to the center, zero within distance two and one from distance $w+2$ on, interpolated linearly. Use shortest quaternion logs with a consistent choice for inverse edges. Across the center set the links to identity. Then undo each contributing side's frame on that side, with any choice of vertex frames in the central zero region. This restores exactly the original or exchanged wall data **outside** the belt, including both end surfaces. The trial need only give the right pins. On any square in a taper the energy is at most a constant times the original square energy plus
$$
               C\sum_{\rm square}(u_e^4+w^{-2}u_e^2).
$$
For a common weight use $U^v=1+v(U-1)+O(|1-U|^2)$, uniformly by Taylor and compactness. Varying the weight adds an error $O(u_e/w)$ per edge in the chord. Squares meeting both sides of the join have only zero powers when they straddle the center. The gauge changes do not affect these estimates.

Reset only the **free tile wall links** that meet the belt. Their total count on both copies is
$$
                         N_b\le C m^3 w/l .                          \tag{3}
$$
Indeed in any tile, a three-dimensional side wholly on a radial end misses the belt. On any side meeting it some free coordinate of that side must take absolute values within $2w+O(1)$ of $j$, since all fixed coordinates of tile planes lie outside that interval in absolute value. Thus there are at most $C w l^2$ such links per side including intersections. This is why the grid has no further cut in the radial intervals. For each reset link take a chord cap of radius $\beta^{-1}$ at its trial value in the **restored** frame. Their product Haar mass is at least $\exp(-C N_b J)$. Any such changes increase total scaled trial cost by at most $C N_b$ by bounded incidence and the Lipschitz face action.

For each tile $i$ put $f_i$ equal to the sum of its two ordinary minima and $f_i'$ the sum of the two new minima at any of these cap values. There are nonnegative $D_i$, uniform over the caps, with
$$
         f_i'\le f_i+D_i,\quad
 E\beta\sum_i D_i
   \le C\left[\frac{w}{l} E\big(\beta F+\beta\sum u_e^4
                                    +\beta w^{-2}\sum u_e^2\big)+N_b^*\right]
   \le C m^3\beta^{-0.02},                                         \tag{4}
$$
where $N_b^*=C m^3w/l$. Use the sum of the two original belt energies, the displayed taper errors and the cap error per tile. Outside the belt the two costs have unchanged sum tile by tile, even when their labels exchange. A given link or face meets the enlarged belt with probability $O(w/l)$ over $j$. The three respective powers of $\beta$ after dividing by $m^3$ are $-0.02,-0.11,-0.02$ by (2). The last uses the second bound of MT (3). This averages over a fixed geometry distribution, with no optimization over changed wall values.

## 4. Which law is integrated

Write $Z_i^{(1)} Z_i^{(2)}$ for the ordinary pair of pinned tile integrals and primes for the new ones. Pointwise for every draw and every pair of new walls in the caps,
$$
 \log\frac{\prod_i Z_i^{(1)}Z_i^{(2)}}
               {\prod_i Z_i^{\prime(1)}Z_i^{\prime(2)}}
 \le C\left[\beta^{-0.02}\beta F+\beta F_>
            +\beta\sum_i D_i + l^2\#\{\text{tiles}\}\right]=:W .     \tag{5}
$$
When all four minima of a tile are $\le\tau$, apply MT (1) and (4) here. The two Gaussian factors cancel. Otherwise apply PA (1) to both sides. In this case $f_i+D_i\ge\tau$ and the two original minima not exceeding $\tau/4$ contribute in total at most $\tau/2$, so $f_i+D_i$ is bounded by twice the sum of $D_i$ and the original large minima. The coarse error $O(l^3)$ is absorbed by $\beta\tau$. This proves (5). In particular no distributional assertion on the new minima is needed.

Here is the measure argument allowing a field-dependent gauge and cap centers. Fix the geometry including the cut. In the product of the two **unnormalized** conditioned integrals keep all variables except tile interiors and reset wall links. In the exchanged integrals interchange the two closed inner portions and apply the same permutation on all retained wall links on the inner side. This preserves their product Haar measure. The weights outside the ring, with the complementary pure face fractions, and both inner event restrictions agree under that permutation, with the assignments now $(u,B),(v,A)$. Denote the retained variables in ordinary coordinates by $z$, their common outside weight including restrictions by $b(z)$ and the ordinary reset links by $y$. The remaining ordinary density is
$$
                  b(z) F_0(z,y),\qquad
                  F_0(z,y)=\prod_i Z_i^{(1)} Z_i^{(2)} .
$$
For the exchanged integral it is $b(z) F_1(z,y')$ with the primed product evaluated at its new wall links. For **each** old $y$ and each draw of the old tile interiors, (3)–(5) imply
$$
        \int F_1(z,y')\,dy'\ \ge\
                          F_0(z,y)\exp(-W-C N_b^* J) .
$$
The left side does not depend on $y$ or those interiors. Average the right over the old conditional interiors, then over **probability Haar** in $y$, and integrate against $b(z)\,dz$. This bounds the exchanged-to-ordinary ratio below by $E_Q\exp(-W-C N_b^*J)$ for this geometry. No change of variables by the random frames, counting of cap overlaps, or conditional uniformity of the energy estimates has been used. The ratio is independent of the auxiliary geometry. Average the inequality over that geometry and use Jensen with (2)–(5). The lost log is at most $C m^3\beta^{-0.02}J$. Exchanging the names of the events gives the reverse and proves (1).

At the specified growing crossing $m>\beta^{0.49}$ eventually by [LS160i §5](signal160i.md). Apply the enclosure argument of AR §4 and integrate the transition for any subsequent artificial steps. Thus in CR60 the conditional probability of a return to an event of marginal mass $p$ is at most
$$
                  \min(1,p\exp(C_A m^3\beta^{-0.02}J)).
$$
This proves the exclusion in §1. For instance at $\beta$ comparable to $\log m$ it saves a power of the logarithm up to the double logarithm, **not** a power of $m$. The redraw example of AR §4 still fits, since its log likelihood costs only order $m$. No bound below the strict CR60 threshold for all rare events, or physical spectral contraction, follows.
