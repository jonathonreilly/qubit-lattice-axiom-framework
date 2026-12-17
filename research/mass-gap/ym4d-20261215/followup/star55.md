# SC55. A weak Wilson field under arbitrary pinned rows

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lead55 with a radial comparison, a coloring and a sharper angular error from starcrit55. Same-family exploratory argument. [Prior work](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round55.md) · [ST55](staple55.md) · [RC55](rare55.md). No independent or formal check, empirical premise or framework axiom.

## 1. A conditional exponential estimate

Use pure Wilson SU(2) with probability Haar, half trace and $\beta\ge2$, spatial torus side $n\ge4$ and finite time slab with both bounding spatial rows fixed. Any further spatial rows may be pinned. Retain all temporal links in this argument. For each free link $e$ let $H_e$ be the sum of its six staples in the quaternion coordinates in which its conditional exponent is $\beta U_e\cdot H_e$. Put
$$
 l=9/10-3/(8\beta),\qquad p=l/48-3/250,\qquad d=l-p,\qquad
 I(q)=\frac{(d-q)^2}{2d}.
$$
For every $0\le q<d$,
$$
                   \Pr\{|H_e|\le q\}\le e^{-\beta I(q)} .                       \tag{1}
$$
This is **uniform over the pinned values**, and still holds after fixing all links except a particular seven-link set. As $\beta\to\infty$, $d\to3573/4000$. This concerns the actual field before its performance in any auxiliary observation. Compare [EX46](external46.md) on averaged observed drifts and [AG26](aligned26.md) on aligned spatial runs with additional marked-operator inputs. No near-flatness, generic boundary or small thermal trace is required in (1).

**Six free neighbors.** For a temporal link take its six parallel neighbors one spatial step away. For a spatial link take its four parallel shifts by perpendicular spatial unit steps and the two temporal links going forward and backward from its initial site. Each lies in a different one of the six faces. No two selected links share any plaquette. Parallel spatial shifts in this list differ by at least two nearest-neighbor steps. A temporal edge through the initial site can share a plaquette in the spatial direction of $e$ only with links based at that spatial site or one step behind in that direction. A temporal gauge would remove some of the required variables. With spatial rows pinned as above all six are free whenever $e$ is.

Leave just $e$ and these six links free and condition on all the others. In each face of $e$ change the one selected variable into its three-link staple $f_i$ by an isometry of $S^3$. The exponent depending on the seven remaining variables is exactly
$$
                \beta\sum_{i=1}^6 (b_i+u)\cdot f_i,
        \qquad u=U_e,\quad |b_i|\le5,\quad H_e=\sum_i f_i .
$$
Indeed the other five plaquettes of the selected link are linear in its quaternion, there is no plaquette shared by two selected links and the Haar reference is unchanged.

**Radial gain.** Set $F(z)=\log\int e^{\beta z\cdot v}\,dv$ on $\mathbb R^4$, with probability Haar on $S^3$. Write $m(t)$ for the axial mean under field length $t$. As in [OF55 §3](outside55.md), $m'=1-3m/t-m^2>0$ for $t>0$, with $m=t/4+O(t^3)$ at zero. Also $m'(t)\le m(t)/t$ by the decreasing transverse variance there. For detail, $v=m/t$ satisfies $tv'=1-4v-t^2v^2$. Its expansion $1/4-t^2/96+O(t^4)$ starts decreasing and any stationary point at positive $t$ has $v''=-2v^2<0$.

For $z=b_i+ru$, $0\le r\le1$, $|u|=1$, set $y=|z|$, $Y_0=y/m(\beta y)$ and $a_i=\beta^{-1}\partial_r F(b_i+ru)=z\cdot u/Y_0$. Use $Y_0=4/\beta$ at $y=0$. The two bounds on $m'$ give
$$
 \Delta F(z)=\beta^2(1-m(\beta y)^2)\ge 3\beta/Y_0,\qquad
                 Y_0^2-y^2\le4Y_0/\beta .
$$
Since $|b_i|\le5$, this gives
$$
 Y_0^2-2(ra_i+2/\beta)Y_0+r^2\le25 .
$$
For $v=ra_i+2/\beta$ the positive root bound implies
$$
 \frac{1}{Y_0}\ge
 \frac{\sqrt{25-r^2+v^2}-v}{25-r^2}
 \ge \frac{1}{5}+\frac{r^2}{250}-\frac{v}{25-r^2}.                 \tag{2}
$$
The last estimate is the tangent lower for $(25-r^2)^{-1/2}$ in $r^2$.

Write $P(y)=\sum_i F(b_i+y)$ and $A(r)=\log\int e^{P(ru)}du$. Under the normalized angular tilt $e^{P(ru)}$, with $\nabla_S$ the unit-sphere gradient acting on $u$,
$$
 A''+3A'/r
     = E\Delta P(ru)+\operatorname{Var}(\partial_r P(ru))
                   +r^{-2}E|\nabla_S P(ru)|^2 .
$$
In fact polar decomposition of the Laplacian gives the angular term with a minus sign before the spherical Laplacian. Integration by parts against the exponential makes it nonnegative. Since $w(r)=A'(r)/\beta=\sum_i E a_i$ is nonnegative by evenness and convexity of the log moment generating function of $u\cdot H_e$ before the central tilt, (2) gives
$$
       w'+3w/r\ge18(1/5+r^2/250)-(3rw+36/\beta)/(25-r^2)
                    \ge 4l+18r^2/250-rw/8 .
$$
Take $g(r)=lr-pr^3$. Here $p>0$ at $\beta\ge2$ and
$g'+(3/r+r/8)g=4l+18r^2/250-pr^4/8$. Both $g$ and $w$ vanish at zero. The integrating factor $r^3e^{r^2/16}$ gives $A'(r)\ge\beta g(r)\ge\beta dr$.

Finally $e^{A(s)-A(1)}$ is the conditional expectation of $\exp[-\beta(1-s)u\cdot H_e]$, by integrating the seven-link law at coupling $s\beta$ **in the six central faces only**. On $|H_e|\le q$ the integrand is at least $e^{-\beta(1-s)q}$. Thus for $0\le s\le1$ the probability is at most $\exp\{\beta(1-s)q-\beta d(1-s^2)/2\}$. Take $s=q/d$. This proves (1). The upper bound fails if all six other links are fixed. The exact cancelling configuration of ST55 §5 is then possible.

## 2. Uniform operator cost, including the cuts

In the four-arc bridge at stride $j$, pin the two exterior rows arbitrarily. Let $X$ denote its middle row, $Y$ its two neighboring stride rows as in [OF55 §1](outside55.md). Use the graph of the free links in the whole bridge, joining links in a common plaquette. Its size is $N=(16j-3)n^3$ and its maximal degree is at most 18. Distance includes all free temporal links, even when conditioning on a reading of spatial rows.

Fix $0<\rho\le1$ and call a connected set of free links **bad** if at least fraction $\rho$ of its links have $|H_e|\le q$. Let $K$ be the event of no bad connected set of size at least $k$, where $k\ge1$ is an integer. Define
$$
 b=\frac{\rho\beta I(q)}{2D_n}-\log 2-2\log18,\qquad
 \delta=\frac{Ne^{-bk}}{1-e^{-b}} \quad(b>0).
$$
Take $D_n=32$ when $8\mid n$ and $D_n=\min(109,32/(1-2/n)^3)$ otherwise. For $2\delta<1$ the true four-arc angle $c$ is bounded in terms of the angle $c_K$ of the conditioned law given $K$ by
$$
                     \boxed{\displaystyle
          c\le c_K+2\sqrt\delta+\frac{2\delta}{1-2\delta}.}                    \tag{3}
$$
The latter is simply maximal correlation of $X,Y$ for that law, with value zero for a trivial centered space. It need not be given by the old Markov redraw kernels. No independence of the two neighbors after the deletion is asserted.

Indeed, with $X$ pinned in addition to the exterior rows, (1) applies to every link except those on $X$. With $Y$ pinned instead it applies in particular to every link of $X$. For a bad set of size $s$ there are either at least $\rho s/2$ weak links off $X$ or at least $\rho s/2$ on $X$. These alternatives, unioned over the connected sets, define events $B_X,B_Y$ respectively. The first is small conditional on $X$, the second conditional on $Y$. The events may overlap. For each specified witness subset choose a first center and its six free neighbors as above. Discard every center whose field might read any of those seven links, as well as the chosen center. At most $1+18+6\cdot15=109$ are discarded. Indeed each selected neighbor shares one plaquette with the center, so three of its at most 18 co-plaquette neighbors have already been counted. Use the full incidence before removing any pinned links for this upper bound. Apply the same rule repeatedly. The later selected events are measurable off the seven-link set of each earlier choice. Thus condition away the groups in order of selection using (1), obtaining the upper $e^{-\beta I(q)\rho s/218}$ for a specified witness. Here the selected fraction is at least $1/109$. This step does not assume that the groups have conditionally independent laws.

There is a better packing. Color by orientation $\mu$ and the dot product of the base coordinate with weights $4$ on $\mu$ and $1,2,3$ in any fixed order on the others, modulo eight. Parallel links at co-plaquette distance at most two have distinct colors in the unwrapped grid. For a parallel intermediate link the possible nonzero displacements are one or two transverse unit moves. For a transverse intermediate link they involve at most one step along $\mu$ and at most one along the axis of the intermediate link, by taking either endpoint at each shared face. No nonzero such displacement has dot product zero modulo eight. On $8\mid n$ the argument survives wrapping. Otherwise choose a seam in each spatial coordinate and omit two consecutive base layers there. On average over independent seam positions a fraction $(1-2/n)^3$ of the witnesses survives. With a choice achieving at least this and unwrapping at each seam, displacements of length at most two between survivors are the ordinary unwrapped ones. The largest color class works, since its links are pairwise more than two steps apart. This yields the probability upper $e^{-\beta I(q)\rho s/(2D_n)}$ taking the better packing.

There are at most $N18^{2(s-1)}$ connected sets by a spanning-tree walk and at most $2^s$ choices of witness subset per set. Therefore
$$
          \Pr(B_X\mid X)\le\delta,\qquad \Pr(B_Y\mid Y)\le\delta .
$$

For centered normalized $f(X),g(Y)$, Cauchy bounds $E|fg|\mathbf1_{B_X}$ by $\sqrt\delta$ using $E|f|^2\mathbf1_{B_X}\le\delta$, and likewise on $B_Y$ with $g$. On $K$ the conditional covariance multiplied by $\Pr(K)$ is at most $c_K$ in modulus. The conditional product of the means costs at most $\Pr(K^c)/\Pr(K)$ after multiplication, by centering and Cauchy on $K^c$. This proves (3). The split is important. Ordinary small probability on its own cannot protect this estimate against a normalized test direction supported on the rare set.

**A linear error when testing a fixed margin.** For any $2\delta<r<1$ with $c_K\le r$ set $a=(r-2\delta)/(1-2\delta)$. Then
$$
                       c\le r+(a^{-1}-a)\delta .                         \tag{4}
$$
Indeed disjointify the two events by subtracting the first from the second. Put $B=K^c$, $z=\Pr(B)$, $F=E[|f|^2\mathbf1_B]$, $U=E[f\mathbf1_B]$ and $G,V$ similarly for $g$. After multiplication by $1-z$ the good covariance and product of means give
$$
 |E[f\bar g\mathbf1_K]|
 \le r\sqrt{(1-F-|U|^2/(1-z))(1-G-|V|^2/(1-z))}+|UV|/(1-z)
 \le r-a(F+G)/2 .
$$
Use arithmetic-geometric mean and $|U|^2\le z F$, $|V|^2\le z G$. On $B_X$ bound $2|fg|$ by $|f|^2/a+a|g|^2$, and reverse the roles on the remaining event. The discarded cost is at most $a(F+G)/2+(1/a-a)\delta$, proving (4).

The comparison is one-way. For independent Bernoulli variables of parameter $\delta$, use $B_X=\{X=0,Y=1\}$ and $B_Y=\{X=1,Y=0\}$. The two conditional costs are at most $\delta$. The original angle is zero, but conditioning on the remaining diagonal makes it one.

## 3. Scales and falsification

For fixed $q<3573/4000$ and fixed $\rho>0$ at diverging coupling, eventually $b>0$. To achieve any prescribed $0<\delta_0<1/2$ take
$$
            k=\max\{1,\lceil\log(N/((1-e^{-b})\delta_0))/b\rceil\}.
$$
Then $k=O_{q,\rho}(1+(\log N+\log(1/\delta_0))/\beta)$. If $\log N=O(\beta)$ even a **fixed** cluster cutoff, possibly very large, suffices for a fixed small error. This is a size condition on the chosen boxes. It is not a derivation of a physical coupling law.

Seek $c_K\le1/\sqrt2-\epsilon$ for every exterior pair in the PB55 test, at one $n=4mj$ for each cutoff, $aj\le D$, $m/\log(2+\beta j)\to\infty$. Choose $\delta_0$ so the explicit error in (3) is less than $\epsilon/2$. Then PB55 applies to the actual Wilson law with no deletion in that law and with a common margin. Under its enlargement, Gibbs comparison, matching and totality premises this gives the fixed positive loss on the entire complement, also after arbitrary waits. One may also insert (3) inside the reciprocal criterion there. This step uses no product of errors growing like $m$. The four-arc test is made before applying the projection estimate.

The conditioned angle remains open. Removing weak fields in clusters gives no smallness of the sum of the other influences. Even for a central field very close to six, the differential of its normalized direction at a flat configuration has 18 separate transverse terms of norm $1/6$ before cancellations. In [RC55 §1](rare55.md) a very fast hidden factor defeats uniformity over exterior endpoints. That control shows why retaining a separate thermal approach is prudent. For an unmodified endpoint law and no row cuts, weighting the four arcs by $\xi\le W_i\le1$ as in RC55 inflates the two conditional bounds by at most $\xi^{-4}$, by comparing densities after conditioning. There is no such automatic transfer to hard cuts or the interpolated boundary factors of RC55. For a massless oscillator with frequency tending to zero at bounded physical stride, [PB55 §6](pinned55.md)'s angle tends to $1/\sqrt2$. Any deletion satisfying the two conditional price bounds must still fail the proposed strictly improved margin when its error is less than half that margin. No inference from either control to a Wilson phase is made.

### Combining the two prices without interpolating a kernel logarithm

An alternative to (1) of [RC55](rare55.md) keeps a genuine Wilson path in every angle test. In each four-arc test leave the inside factors alone and at **one** outside end permit two options additional to its ordinary weight.

* With that endpoint fixed in $G$, replace the weight of that one arc by $W^t$ for $0\le t\le1$.
* With that arc unweighted, allow an arbitrary endpoint in the full spatial row space.

Ask for the same margin on these tests. Keep all free stride rows restricted to $G$ in each case. In RC55 (2) this allows a coefficient
$$
                  C'=\tfrac12\left(2\sqrt{\log(1/\xi)}
                              +\sqrt{(\pi^2/3-1/2)\beta N_s}\right)^2 ,
                    \qquad N_s=3n^3 .
$$
Indeed connect the two boundary values first by removing $W$ with $t$ descending, then moving along the PB55 geodesic with $W$ absent, finally restoring it by increasing $t$. On the two weight segments the score is $\pm\log W$ up to orientation and the integrated variance is bounded by $\log(1/\xi)$ by the range of the first derivative. On the middle segment PB55 §4 gives $(\pi^2/3-1/2)\beta N_s$ after gauge averaging. This requires gauge-invariant weights and row restrictions, and arbitrary exterior values along the geodesic. Each integrated variance bound holds for each fixed opposite path parameter, after averaging the gauge at its own end. Conditional on the stride rows, the two endpoint scores from disjoint arcs have independent interior samples. Their covariance costs the endpoint correlation times the two standard deviations. Sum the nine mixed rectangles after Cauchy on parameters and gauges, then halve the result as in RC55. This proves the coefficient above. A common hard strict-interior cut is also allowed as in RC55 §3.

In particular with $G$ unrestricted and no hard cuts, all the modified four-arc tests in this variant admit the conditional bounds preceding (3) with $\delta$ replaced by $\xi^{-4}\delta$. The loss can be large for small $\xi$. In $b>0$ above, increasing $k$ by $\lceil4\log(1/\xi)/b\rceil$ absorbs this factor. Such a price does not control a hard deletion or the new conditioned angle itself.

[Reproducible checks](star55.py) · [output](STAR55.txt). The numerical checks are on actual slab adjacency, conditional star integrals and planted low-overlap failures. They do not prove the retained-angle estimate or identify a continuum construction.
