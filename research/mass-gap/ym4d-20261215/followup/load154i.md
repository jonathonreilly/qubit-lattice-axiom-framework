# WL154i. A wider range for the squared endpoint estimate

22 December 2026 UTC. Working proof. This replaces the list event in [OE154i](oneend154i.md) by a sum of cube actions. It uses [BG107a (8)](bulk107extra.md) and the neighbor strips of [TU153i §2](uniform153i.md). No independent verification.

## 1. Range

Keep OE §1 but allow $w^4\le\beta$. Take $\alpha\in(0,1)$ from BG107a (8) and put
$$
 d=(w/\beta^{1/4})^\alpha,\qquad
 H=\left\lfloor\frac{w}{8\max(1,d\log(2w))}\right\rfloor,\qquad
 R=\lceil 8\beta^{1/4}\rceil,\qquad D=100R+10 .
$$
Use these values in all the hypotheses and conclusions of OE (1)–(3), including the margins for the retained links. In particular $r\to0$, $rH\to\infty$ and $\log(2N)=o(rH)$. Then **all three conclusions hold**. For $w\le\beta^{1/4-\epsilon}$ with any fixed $0<\epsilon<1/4$ this eventually uses $H=\lfloor w/8\rfloor$, independently of the unknown size of the positive exponent $\alpha$. At $w$ the dyadic floor of $\beta^{1/4}$ one may take $J=\lfloor\beta^{4/3}\rfloor$ and any fitting polynomial array. This includes [TA153i §1](array153i.md)'s example with every internal relative link kept in the Haar-centered estimate.

## 2. Charge the anchor congestion by distance

In each box $j$ use cubes in four dimensions, of maximum radius $4w$, centered at time zero on the two anchor lines at longitudinal positions $0,w,2w,\ldots,\lfloor J/w\rfloor w$. For the selected version keep only cubes assigned at least one moving section, assigning by rounding its position down to the previous multiple of $w$ on its own line. Let $T_j$ be the sum of the **unscaled** actions $h_f=|1-U_f|^2/2$ on these cubes, with multiplicities. All the faces used by the rotations of a moving section lie in its assigned cube. Use $q=\lfloor\rho H\rfloor$, the exterior $\mathcal F_q$ of OE §2, halo $\lceil\sqrt\rho H\rceil$ and time-dependent axes for a fixed small $\rho>0$.

Here a distinction is needed. The full cubes extend beyond the end rows. Let $T_j^0$ count only the faces in these cubes contained in $[-H,q]$. Use
$$
           B_j=\{\mathbb E[T_j^0\mid\mathcal F_q]>M d J/w\}.          \tag{1}
$$
Thus the events, including their actual conditional integrals, are measurable on the stopped slab. Whole cubes will be used only for an upper on the exponential moment.

Write $b_f=|1-U_f|$. At each time on a transverse plane, the sum of the squared discrepancies of adjacent rotation axes, after transport across their bond, is at most
$$
          C w^2\log(2w)\sum_{f\ \mathrm{used}} b_f^2 .               \tag{2}
$$
This is a deterministic estimate before multiplying by the common time profile or the spatial cutoff. It also holds for the sum of squared discrepancies from one time to the next, using the temporal ribbons instead. In each sum on the right count each face only once within the plane or ribbon layer.

Indeed a monotone path from the anchor uses at most one edge starting at each outward distance $l$ in the one-norm. At most $C w^2/(1+l)$ destination paths use a given edge. To see this, on a run at stage $k$ the other coordinate is the signed floor at stage $k$ or $k-1$, giving at most $Cw/2^k$ choices for that destination coordinate. The first has at most $Cw$ choices, and $2^k\ge c(1+l)$ for contributing stages. Sum the geometric series, with the initial bounded runs counted separately. This proof allows the signed extension in the halo.

For a pair of neighboring destinations use the unit strips from TU. In each stage the differing coordinate changes by at most one between the two paths. The run along it cancels with the joining bonds by collinearity. The other run sweeps a strip one face wide, with every face incident to a run edge of a path. Empty strips contribute zero. Consequently each listed face can be charged to one edge of one of the two paths, at most a bounded number of times per edge for this pair. For a temporal ribbon charge its faces to the original path in the same way. The chord discrepancy is at most $C\sum b_f$ along each such list, since transports are isometries and adjoint action costs at most twice the chord. Cauchy bounds the square by
$$
        C\log(2w)\sum_{\rm list}(1+l)b_f^2 ,
$$
using the distance of the charged edge. Each path occurs for boundedly many neighbors, and a face has boundedly many incident edges with distances differing by a bounded amount. The edge count proves (2). This avoids charging all the paths through the anchor at the diameter of the square.

The transverse cutoff gradients, end ramps and temporal cross term are estimated as in TR §1 of [round 153i](relative153i.md), with temporal inequality parameter $\delta=\sqrt\rho$. A mixed face in the Hessian itself adds at most $C\delta^{-1} b_f^2$ in the error divided by $\beta$. Each plane serves at most two longitudinal sections per tube, also for the target-side choice. Thus on $B_j^c$, with $\overline F$ the mean of the largest score eigenvalues over the moving sections in $j$,
$$
 \frac{\overline F}{\beta K(1/H+1/q)}
 \le 1+C\sqrt\rho+
   \frac{C w^2\log(2w)}{\sqrt\rho\,\sigma J K(1/H+1/q)}
                   \mathbb E[T_j^0\mid\mathcal F_q]
 \le 1+C'\sqrt\rho/\sigma.                                          \tag{3}
$$
For the deterministic costs use $h/w+Hq/(wh)=O(\sqrt\rho)$ for $h=\lceil\sqrt\rho H\rceil$. For the last bound use $d H\log(2w)/w\le1/8$. The factor $1/(1/H+1/q)$ is at most $q$, since (2) has already been summed over times by the cube action.

## 3. A joint tail with the pin in place

Take any nonempty subset $I$ of the boxes. Condition on $X_{q+D}$, or on the record $S$ allowed in OE (3) with the new $D$. The radius-$12R$ neighborhoods at every selected cube center are free of pins and embedded since $s\ge4(J+4w)$, $J\gg\beta w$ and every center is within $w$ of a selected section. By BG107a (8) with $m=4w$ and the present $R$, each such cube action $T$ satisfies
$$
                      \mathbb E[e^{c\beta T}\mid\text{pins}]
                                     \le e^{C\beta d}.
$$
Integrate the exponential tail at a smaller absolute exponent. The same estimate holds if everything outside the radius-$12R$ neighborhood is pinned. Color the centers by at most $L\le C(R/w)^3$ colors so that radius-$12R$ neighborhoods in each color are separated by at least two. Indeed their time coordinate is zero and every spatial ball of radius $O(w)$ meets a bounded number of centers by box separation and spacing along the lines. Greedy coloring gives the count also across periodic seams. Within each color the exponential estimates multiply by conditioning on the common exterior. Use Hölder over the colors and conditional Jensen for $T_j^0$. Both pin choices are contained in $\mathcal F_q$. This yields
$$
 \mathbb E\left[\exp\left(\frac{c\beta}L
       \sum_{j\in I}\mathbb E[T_j^0\mid\mathcal F_q]\right)
                         \,\middle|\,\text{pins}\right]
                   \le \exp\left(\frac{C\beta d J|I|}{Lw}\right).
$$
There are at most $C J/w$ centers per box. For $M$ large, the joint failure probability given the pins is at most
$$
                e^{-c'\beta d J|I|/(Lw)}\le e^{-c''w^3 J|I|}.         \tag{4}
$$
Indeed $d\ge w/\beta^{1/4}$. No conditional product over the overlapping cubes was used.

As in OE (4), shift the squared band amplitude at $q$ to $q+D$ by conditional Jensen. The price $e^{2(q+D)y}$ with $y\le3r$ is absorbed in (4). Thus OE (4) holds for the events (1) with exponent $-c w^3 J|I|$. Use (3) in place of the good score bound there. The reciprocal loss $e^{C/(\sigma r)}$ is still absorbed in (4), so OE §§3–4 give the assertions.

The improvement is specific to the aggregate error needed in the rotation. It does not bound every individual face at its vacuum scale under arbitrary pins. It also leaves open changing the Haar centering in OE (1) to true conditional centering with **all** the internal relative links present.
