# AR160i. Separated likelihoods at surface order, including the extreme tail at a crossing

22 December 2026 UTC. OpenAI Codex. Working proof. Use [PA160i](pinned160i.md), [PX114i](pins114i.md), [MF114i](minimum114i.md) and [SG114i](surface114i.md). The comparison with [RC118b §D](rare118plus.md) removes the growing logarithm. We retain the term depending on coupling for arbitrary pins.

## 1. Statements

Take the ordinary isotropic four-dimensional SU(2) Wilson law and $\beta\ge2$. Let $\Gamma(r,R)$ be PX §1's supremum of absolute log cross ratios for two arbitrary outer pins on the cube of radius $R$ and two positive-measure inner events on all closed links of the cube of radius $r<R$. Radii are integers. Then
$$
             \boxed{\quad\Gamma(r,R)\le C R^3
                         \big(1+\beta/(R-r)^3\big).\quad}            \tag{1}
$$
In particular at comparable radii and clearance of order $m$, every joint density of the inside and exterior against the product of their true marginals lies between $\exp(\pm C(m^3+\beta))$ almost everywhere. Here and below exterior includes the tangential surface. This follows using the full inner space as second event and averaging over the other pin. The same applies on an embedded periodic box by the Gibbs rule.

For stationary infinite-volume laws with the axial reflection assumptions of [CA159i §3](curl159i.md), let $P$ be the joint law of the closed radius-$m$ cube and the exterior at radius $Dm$, $Q$ the product of the two marginals. For each fixed $p>1$ at sufficiently large fixed $D_p$, all $D\ge D_p$ and all large $m$, **uniformly** for $\beta\ge2$,
$$
                    \log\|dP/dQ\|_{L^p(Q)}\le C_p m^3 .              \tag{2}
$$
The separation for (2) may depend on the moment. It has no role in the pointwise assertion (1).

## 2. Pricing the annulus

Work at large $\beta$. Use the **sum of unit cell energies** of PA §1 for the cubical annulus, retaining also its fractions of the pure endpoint energies. Relative to the usual annular integral omitting the two pure surfaces, this adds functions of the individual pins only. Indeed any face with both included and excluded incident cells lies on one of the two boundaries. These extra factors cancel exactly between two ordinary and two crossed assignments. Call the new minimum $M$, the new integral $K_s$, and the number of cells $V$.

Fix a small constant $0<\lambda<1$ to be chosen. At $s=\beta,\lambda\beta$ use an integer scale $b\ge2$ with $2b\le c_*(\lambda\beta)^{1/3}$ and no larger than the width and the inner radius. Partition at the two inner faces in each coordinate, subdivide each interval into lengths in $[b,2b]$, and take the resulting products outside the central cube. This is a common rectangular grid. Put $J=\log(2\beta)$ and $E_b=(V/b)(1+J/b)$. For an integer $r_*$ depending only on this grid,
$$
 \begin{split}
       r_* &= 3V+O(V/b),\\
 -C sM-C E_b \ \le\
      \log K_s+\tfrac32 r_*\log s-g_0 V
                       &\ \le -c sM+C E_b .                         \tag{3}
 \end{split}
$$
The energy coefficients are absolute. To see this condition on the tangential tile walls. Each nonboundary tile face has weight one. The remaining fractional costs add exactly as in PA. Use PA (1),(4) on each tile, with $F$ the sum of tile minima. All free walls combined have $O(V/b)$ links. Each internal three-dimensional wall rectangle has the free-link count minus interior vertex count of PA (5), denoted $r_w$. Keep all intersections of these rectangles, including their edges on the two end surfaces, fixed for the moment. The number of still variable links on the intersections is $O(V/b^2)$, by counting the two-dimensional faces of tiles.

We have $F\ge M$, and $F$ controls the sum of face costs on these wall rectangles by bounded incidence. Reserve half the upper energy coefficient for that sum, integrate each rectangle by the exposure of PA (5) and then drop the remaining restrictions on intersection links. This gives the upper with $r_*$ equal to the sum of tile $r$'s of PA plus $\sum r_w$. The count follows from (4) there or direct counting. For the lower, gauge the minimizing trial on each wall by its forest fixing the intersections, and use the cap integration of PA §4. These gauges agree on all overlaps and extend to the tile interiors. Use caps also on the free intersection links, now paying the full $O(VJ/b^2)$ there. As before, the mean trial cost after perturbation is $\le M+CV/(bs)$ because the forest edges stay fixed and at most $C V/b$ links change. Jensen and the normalized cap masses give exactly the lower in (3). An error $O(VJ/b)$ from dropping all walls would be too large.

For finitely many such disjoint cell annuli sampled under one stationary law, write $V_i,b_i,M_i$ for their parameters. Then
$$
          \log E\exp(c'\beta\textstyle\sum_i M_i)
                                  \le C\sum_i E_{b_i}.               \tag{4}
$$
Take $\lambda$ smaller than $c/(2C)$ for the energy coefficients in (3). Condition off the annular interiors. The expectation of $\exp((1-\lambda)\beta\sum_i H_i)$ is the product of the ratios $K_{\lambda\beta}/K_\beta$ conditionally, including the fixed face costs. By (3) its logarithm is at least
$$
  \sum_i \big[\tfrac92 V_i\log(1/\lambda)+c'\beta M_i-C E_{b_i}\big].
$$
For the unconditional upper use the uncentered cell inequality [TL114i (3)](tilt114i.md) in the given law, giving $\sum_i V_i[p_\infty(\lambda\beta)-p_\infty(\beta)]$ in log. By [SQ160i (2)](pressure160i.md) the difference is $\tfrac92\log(1/\lambda)+O_\lambda(1/\beta)$. The error is absorbed by $E_b$. This proves (4). Only one ordinary stationary reference, for instance a limit of even periodic cubes, is needed for (1).

## 3. All outer pins

Use the strips of PX §2, of width $16L$ with radius comparable to $R$ and $1\le L\le R_{\rm inner}/200$ for the strip's inner radius. Choose
$$
          b=\min(L,\lfloor c_*(\lambda\beta)^{1/3}/2\rfloor)
$$
for $L\ge2$. Then $E_b\le CR^3(1+\beta/L^3)$ **when $L\le\beta^{1/3}$**. Indeed $L/b\le C$, and $J/L\le C\beta/L^3$ in this range by $J\le C\beta^{1/3}$. For $L=1$ the crude integral and cap bound of PX §2 and the cell tilt give the required estimates directly.

Exchange the two inner pins. For two ordinary minimizing fills choose common intermediate levels at distance $4L$ with total surface energy at most $C(M_1+M_2)/L$, by averaging as in PX §2. Keep the end pieces and taper each intermediate surface to identity. SG §2 and its fourth-power estimate, with
$L^{-2}|1-U|^2\le |1-U|^4+L^{-4}$
in that gauge, give crossed minima sum at most $C(M_1+M_2+R^3/L^3)$. The added pure face fractions of the two original ends remain unchanged in sum. Thus by (3) the log of the ordinary kernel product divided by the crossed product is at most
$$
             C\beta(M_1+M_2)+C R^3(1+\beta/L^3).                    \tag{5}
$$
The positive term in (4) estimates the same minima including the end fractions.

For clarity, write $d=R-r$, $h=\lfloor d/4\rfloor$ at large widths. In the pinned law conditioned on its inner event, the density of the entire middle band between $r+h$ and $R-h$ against its ordinary stationary marginal is bounded by
$$
       \exp(G),\qquad G=\Gamma(r,r+h)+\Gamma(R-h,R).
$$
The outer pin costs the second term before conditioning. The event costs the first by taking its conditional probability at the observed inner band surface divided by its average against that pinned law. This uses only the finite conditional densities, as in PX §3.

Take $L=\lfloor\min(d/K_0,\beta^{1/3})\rfloor$ with $K_0$ a large absolute constant. At $d\ge2K_0$ fit $k\ge c d/L$ disjoint strips in the middle band, with starting radii separated by $20L$, all at radii comparable to $R$. In the two independent conditioned laws the expectation of the crossed kernel product divided by the ordinary one is the reciprocal cross ratio by the swap of [SW58](swap58.md). Take log, use Jensen with (5), then average over strips. By (4) and the **single** middle density bound for each copy, each expectation of $\beta\sum_i M_i$ is at most $C[G+k R^3(1+\beta/L^3)]$. Interchange the two events for the reverse bound. This yields
$$
        \Gamma(r,R)\le C R^3(1+\beta/L^3)+C(L/d)G .
$$
Here the coefficient of $(L/d)G$ is independent of $K_0$. The two smaller widths are at least $d/5$, so induction gives (1) after taking $K_0$ large to absorb this term and then increasing the leading constant, since $1+\beta/L^3\le C_{K_0}(1+\beta/d^3)$. Bounded widths or bounded couplings use the crude change of at most $CR^3$ outer faces.

## 4. The true marginals and the crossing

At $\beta\le m^3$ compare at clearance $m$ by (1) then restrict the exterior. At $m^3<\beta\le m^{10}$ take the $k$ disjoint annuli of MF §4, radii $r_i=2m\,3^i$ and $2r_i$ for $0\le i<k$, with $D$ large enough to contain them before the exterior. In (3) use $b=\lfloor c_2 m\rfloor$ for sufficiently small fixed $c_2>0$. Then $\sum_i E_b\le C_k m^3$. Here the crossed minima sum costs just $C(M_1+M_2)$ by MF §4 with SG (1), since the taper length is comparable to the radius. Take an event of pairs of joint mass $u=P(A)>0$ and sample one field under that event and a second independent ordinary field. The expectation of the crossed-to-ordinary ratio equals $Q(A)/u$. The same Jensen and averaging now use (4) with the single density cost $\log(1/u)$, giving
$$
             \log(u/Q(A))\le C_k m^3+(C/k)\log(1/u).
$$
Absolute continuity and the likelihood tail follow by testing null sets and the sets $dP/dQ>z$. Take $k/C>p-1$ and integrate the tail under $P$ against $(p-1)z^{p-2}dz$ to prove (2). Beyond $m^{10}$ use CA159i (4) with a fixed power margin. That earlier estimate uses [LR114i](likelihood114i.md) for very small probabilities, independently of (1)–(2).

At a growing last crossing $m$ of [MA57](match57.md) at its specified levels, [LS160i §5](signal160i.md) gives $\beta=o(m^3)$ by taking any $0<\delta<1/6$. In particular, for the record transition $K$ in [CR60 §2](critic60.md), the kernel relative to the record marginal obeys
$$
             e^{-C_A m^3}\le K(x,y)\le e^{C_A m^3}
                \quad\text{almost everywhere}.                     \tag{6}
$$
Indeed enclose one record by a cube of its full width and enlarge by a clearance of order $m$ strictly less than the gap, so the other record is exterior. Round the center and enlarge the inner cube by two lattice steps if necessary. Apply (1), then conditional Jensen for restriction to the records. The same bounds hold at every positive integer artificial lag by integration. For every event of mass $p>0$,
$$
           \Pr(X_j\in E\mid X_0\in E)\le \min(1,e^{C_A m^3}p).
$$
For a raw unit supported there the absolute diagonal pairing is bounded by the same expression by the first-norm bound $\sqrt p$ and Markov contraction. In particular the range $-\log p-C_A m^3\to+\infty$ gives no contribution to $c_j$ for any fixed lag. At this crossing (6) has no inverse-event factor or exceptional exterior pin in the underlying comparison.

This is still insufficient for CR60 (2). For example a stationary redraw chain with probability $q$ of keeping its current bit and invariant rare mass $e^{-m}$ has densities between $1-q$ and $1+q e^m$, centered norm $q$, and rare conditional returns tending to $q^j$. It passes the numerical allowance (6) while missing the strict test, outside the Wilson specification. The estimate leaves potentially persistent events with $1\ll-\log p\le C_A m^3+O(1)$. Existence of the last crossing and the physical heat estimates are independent unresolved issues.
